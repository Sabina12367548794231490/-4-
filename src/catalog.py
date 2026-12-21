"""Каталог и поиск."""
from src import storage


def get_catalog():
    """Все товары."""
    return storage.load_products()


def get_product(product_id):
    """Товар по id или None."""
    return next((p for p in get_catalog() if p["id"] == product_id), None)


def search_products(query):
    """Поиск по названию без учёта регистра."""
    query = query.strip().lower()
    return [p for p in get_catalog() if query in p["name"].lower()]
