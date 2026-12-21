"""Регистрация и вход по Telegram ID."""
import re

from src import storage


def get_user(telegram_id):
    """Пользователь или None."""
    return storage.load_user(telegram_id)


def register_user(telegram_id, name, email):
    """Регистрирует пользователя, при ошибке поднимает ValueError."""
    name, email = name.strip(), email.strip().lower()
    if get_user(telegram_id):
        raise ValueError("Вы уже зарегистрированы")
    if not name:
        raise ValueError("Имя не может быть пустым")
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        raise ValueError("Неверный формат почты")
    if any(u["email"] == email for u in storage.load_users()):
        raise ValueError("Эта почта уже занята")
    user = {"telegram_id": telegram_id, "name": name, "email": email}
    storage.save_user(user)
    return user
