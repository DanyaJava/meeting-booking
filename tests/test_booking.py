import pytest

import app


@pytest.fixture(autouse=True)
def storage(tmp_path, monkeypatch):
    monkeypatch.setattr(app, "FILE", str(tmp_path / "bookings.json"))


def payload(**changes):
    return dict(name="Alex", room="Small", day="2027-01-01", start=9,
                hours=1, guests=2) | changes


@pytest.mark.parametrize("room,price", [("Small", 2000), ("Medium", 3500),
                                         ("Large", 5000), ("Board", 8000)])
def test_rates(room, price):
    assert app.create(payload(room=room))["price"] == price


@pytest.mark.parametrize("hours,price", [(3, 6000), (4, 7200), (9, 16200)])
def test_discount(hours, price):
    assert app.create(payload(hours=hours))["price"] == price


@pytest.mark.parametrize("changes", [{"hours": 0}, {"start": 8}, {"start": 18},
                                     {"guests": 5}, {"guests": 0}, {"name": " "},
                                     {"room": "X"}, {"day": "bad"}, {"hours": True}])
def test_invalid(changes):
    with pytest.raises(ValueError):
        app.create(payload(**changes))


def test_overlap():
    app.create(payload(hours=2))
    with pytest.raises(ValueError, match="занята"):
        app.create(payload(start=10))
    assert app.create(payload(start=11))["start"] == 11


def test_cancel():
    row = app.create(payload())
    assert app.cancel(row["id"])["status"] == "cancelled"
    assert app.create(payload())["status"] == "active"


def test_storage():
    row = app.create(payload())
    assert app.load() == [row]


def test_unknown_cancel():
    with pytest.raises(ValueError):
        app.cancel("missing")
