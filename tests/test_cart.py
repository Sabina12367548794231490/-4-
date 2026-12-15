import json

import pytest

from src import cart, storage

USER = 1


@pytest.fixture(autouse=True)
def test_data(tmp_path, monkeypatch):
    """Каждый тест работает со своей временной папкой данных."""
    products = [
        {"id": 1, "name": "Моти", "country": "Япония", "price": 250},
        {"id": 2, "name": "Пахлава", "country": "Турция", "price": 400},
    ]
    path = tmp_path / "products.json"
    path.write_text(json.dumps(products), encoding="utf-8")
    monkeypatch.setattr(storage, "DATA_DIR", tmp_path)


def test_add_to_cart_counts_total():
    cart.add_to_cart(USER, 1)
    cart.add_to_cart(USER, 1)
    result = cart.add_to_cart(USER, 2)
    assert result["items"][0]["quantity"] == 2
    assert result["total"] == 900


def test_empty_cart():
    assert cart.get_cart(USER) == {"items": [], "total": 0}


def test_add_unknown_product():
    with pytest.raises(ValueError):
        cart.add_to_cart(USER, 999)


def test_change_quantity_to_zero_removes_item():
    cart.add_to_cart(USER, 1)
    result = cart.change_quantity(USER, 1, -1)
    assert result["items"] == []
    assert result["total"] == 0


def test_change_quantity_of_missing_item():
    with pytest.raises(ValueError):
        cart.change_quantity(USER, 1, 1)


def test_clear_cart():
    cart.add_to_cart(USER, 1)
    cart.clear_cart(USER)
    assert cart.get_cart(USER)["items"] == []
