"""Единственный модуль, который читает и пишет данные."""
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def _read(filename, default):
    path = DATA_DIR / filename
    if not path.exists():
        return default
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def _write(filename, data):
    DATA_DIR.mkdir(exist_ok=True)
    with open(DATA_DIR / filename, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def load_products():
    """Список всех товаров."""
    return _read("products.json", [])


def load_cart(user_id):
    """Корзина пользователя в виде {id товара: количество}."""
    return _read("carts.json", {}).get(str(user_id), {})


def save_cart(user_id, cart):
    """Сохраняет корзину пользователя."""
    carts = _read("carts.json", {})
    carts[str(user_id)] = cart
    _write("carts.json", carts)


def load_user(telegram_id):
    """Пользователь по Telegram ID или None."""
    return _read("users.json", {}).get(str(telegram_id))


def load_users():
    """Все пользователи."""
    return list(_read("users.json", {}).values())


def save_user(user):
    """Сохраняет пользователя."""
    users = _read("users.json", {})
    users[str(user["telegram_id"])] = user
    _write("users.json", users)


def save_order(order):
    """Сохраняет заказ и возвращает его номер."""
    orders = _read("orders.json", [])
    number = len(orders) + 1
    orders.append({**order, "order_id": number})
    _write("orders.json", orders)
    return number
