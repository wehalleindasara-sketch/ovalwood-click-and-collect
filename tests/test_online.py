import pytest

from ovalwood import create_app


@pytest.fixture
def client(tmp_path):
    return create_app(str(tmp_path / "test.db")).test_client()


def test_health(client):
    assert client.get("/health").json == {"status": "ok"}


def test_public_pages_never_show_an_email(client):
    client.post("/order", data={"shop": "mill", "email": "a@example.org", "time": "17:00", "milk": "1"})
    assert "a@example.org" not in client.get("/ready/1").text
    assert "a@example.org" not in client.get("/pack/mill").text


def test_unknown_order_is_not_a_crash(client):
    assert client.get("/ready/999").status_code == 404
