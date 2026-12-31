import pytest

from ovalwood import create_app, orders


@pytest.fixture
def client(tmp_path):
    return create_app(str(tmp_path / "test.db")).test_client()


def test_total():
    assert orders.total({"apples": 2, "bread": 1}) == 7.90


def test_order_and_pack(client):
    reply = client.post("/order", data={"shop": "mill", "email": "a@example.org", "time": "17:00", "milk": "2"})
    assert reply.status_code == 200
    assert len(client.get("/pack/mill").json["orders"]) == 1
    client.post("/pack/1/ready")
    assert client.get("/ready/1").json["status"] == "ready"



def test_seventh_order_is_refused(client):
    booking = {"shop": "mill", "email": "a@example.org", "time": "17:00", "milk": "1"}
    for _ in range(6):
        assert client.post("/order", data=booking).status_code == 200
    reply = client.post("/order", data=booking)
    assert reply.status_code == 409
    assert len(client.get("/pack/mill").json["orders"]) == 6
