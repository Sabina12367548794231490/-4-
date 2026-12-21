"""Оформление заказа."""
from datetime import datetime

from src import cart, storage, users


def create_order(telegram_id, address):
    """Создаёт заказ из корзины, при ошибке поднимает ValueError."""
    if not users.get_user(telegram_id):
        raise ValueError("Сначала зарегистрируйтесь: /register")
    content = cart.get_cart(telegram_id)
    if not content["items"]:
        raise ValueError("Корзина пуста")
    if not address.strip():
        raise ValueError("Укажите адрес доставки")
    order = {"user_id": telegram_id, "address": address.strip(),
             "date": datetime.now().isoformat(timespec="seconds"), **content}
    order["order_id"] = storage.save_order(order)
    cart.clear_cart(telegram_id)
    return order
