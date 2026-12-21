import json

import pytest

from src import cart, catalog, orders, storage, users


@pytest.fixture(autouse=True)
def test_data(tmp_path, monkeypatch):
    products = [{"id": 1, "name": "Моти", "country": "Япония", "price": 250}]
    path = tmp_path / "products.json"
    path.write_text(json.dumps(products), encoding="utf-8")
    monkeypatch.setattr(storage, "DATA_DIR", tmp_path)


def test_search():
    assert len(catalog.search_products("моТи")) == 1
    assert len(catalog.search_products("")) == 1
    assert catalog.search_products("торт") == []


def test_register_checks():
    with pytest.raises(ValueError):
        users.register_user(1, "Аня", "плохая почта")
    users.register_user(1, "Аня", "a@mail.ru")
    with pytest.raises(ValueError):
        users.register_user(2, "Оля", "a@mail.ru")


def test_order_clears_cart():
    users.register_user(1, "Аня", "a@mail.ru")
    with pytest.raises(ValueError):
        orders.create_order(1, "Москва")
    cart.add_to_cart(1, 1)
    with pytest.raises(ValueError):
        orders.create_order(1, " ")
    assert orders.create_order(1, "Москва")["order_id"] == 1
    assert cart.get_cart(1)["items"] == []
