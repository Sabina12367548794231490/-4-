"""Регистрация покупателей по Telegram ID."""
import re

from src import storage

EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def get_user(telegram_id):
    """Пользователь или None."""
    return storage.load_user(telegram_id)


def register_user(telegram_id, name, email):
    """Регистрирует покупателя; при ошибке поднимает ValueError."""
    name = name.strip()
    email = email.strip().lower()
    if get_user(telegram_id):
        raise ValueError("Вы уже зарегистрированы")
    if not name:
        raise ValueError("Имя не может быть пустым")
    if not EMAIL.match(email):
        raise ValueError("Неверный формат почты")
    if any(user["email"] == email for user in storage.load_users()):
        raise ValueError("Эта почта уже занята")
    user = {"telegram_id": telegram_id, "name": name, "email": email}
    storage.save_user(user)
    return user
