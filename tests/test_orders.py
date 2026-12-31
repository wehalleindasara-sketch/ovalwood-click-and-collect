import sqlite3
import threading
from concurrent.futures import ThreadPoolExecutor

import pytest

from ovalwood import create_app, orders


@pytest.fixture
def client(tmp_path):
    return create_app(str(tmp_path / "test.db")).test_client()


def test_total():
    assert orders.total({"apples": 2, "bread": 1}) == 7.90


def test_order_and_pack(client):
    reply = client.post(
        "/order",
        data={"shop": "mill", "email": "a@example.org", "time": "17:00", "milk": "2"}
    )
    assert reply.status_code == 200
    assert len(client.get("/pack/mill").json["orders"]) == 1
    client.post("/pack/1/ready")
    assert client.get("/ready/1").json["status"] == "ready"


def test_seventh_order_is_refused(client):
    booking = {
        "shop": "mill",
        "email": "a@example.org",
        "time": "17:00",
        "milk": "1"
    }
    for _ in range(6):
        assert client.post("/order", data=booking).status_code == 200

    reply = client.post("/order", data=booking)
    assert reply.status_code == 409
    assert len(client.get("/pack/mill").json["orders"]) == 6


def test_full_time_is_free_on_another_day(client):
    booking = {
        "shop": "mill",
        "email": "a@example.org",
        "date": "2027-01-04",
        "time": "17:00",
        "milk": "1"
    }
    for _ in range(6):
        client.post("/order", data=booking)

    assert client.post("/order", data=booking).status_code == 409

    booking["date"] = "2027-01-05"
    assert client.post("/order", data=booking).status_code == 200


def test_old_database_gets_the_date_column(tmp_path):
    path = str(tmp_path / "old.db")
    old = sqlite3.connect(path)
    old.execute(
        "CREATE TABLE orders (number INTEGER PRIMARY KEY, shop TEXT, email TEXT, time TEXT, status TEXT DEFAULT 'open')"
    )
    old.execute(
        "INSERT INTO orders (shop, email, time) VALUES ('mill', 'a@example.org', '17:00')"
    )
    old.commit()
    old.close()

    client = create_app(path).test_client()
    reply = client.post(
        "/order",
        data={
            "shop": "mill",
            "email": "a@example.org",
            "date": "2027-01-04",
            "time": "17:00",
            "milk": "1"
        }
    )
    assert reply.status_code == 200
    assert len(client.get("/pack/mill").json["orders"]) == 2


def test_pages_are_readable_on_a_small_screen(client):
    page = client.get("/").text
    style = client.get("/static/style.css").text
    assert 'name="viewport"' in page
    assert "#b5b5b5" not in page + style


def test_station_last_collection_is_six_oclock(client):
    booking = {
        "shop": "station",
        "email": "a@example.org",
        "date": "2027-01-04",
        "time": "18:00",
        "milk": "1"
    }
    assert client.post("/order", data=booking).status_code == 200

    booking["time"] = "18:01"
    assert client.post("/order", data=booking).status_code == 409

    booking["shop"] = "mill"
    assert client.post("/order", data=booking).status_code == 200

def test_orders_at_the_same_moment_stay_inside_the_limit(tmp_path):
    path = str(tmp_path / "busy.db")
    create_app(path)
    start = threading.Barrier(20)

    def book(number):
        db = sqlite3.connect(path)
        start.wait()
        try:
            orders.place(db, "mill", "a@example.org", "2027-01-04", "17:00", {"milk": 1})
            return "accepted"
        except orders.SlotFull:
            return "refused"
        finally:
            db.close()

    with ThreadPoolExecutor(20) as customers:
        answers = list(customers.map(book, range(20)))
    assert answers.count("accepted") == 6
    assert answers.count("refused") == 14
