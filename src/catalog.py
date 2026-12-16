"""Каталог и поиск."""
from src import storage


def get_catalog():
    """Все товары."""
    return storage.load_products()


def get_product(product_id):
    """Товар по id или None."""
    for product in get_catalog():
        if product["id"] == product_id:
            return product
    return None


def search_products(query):
    """Поиск по названию без учёта регистра; пустой запрос - весь каталог."""
    text = query.strip().lower()
    return [p for p in get_catalog() if text in p["name"].lower()]
