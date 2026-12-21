"""Telegram-бот магазина сладостей."""
import os

import telebot
from telebot.types import InlineKeyboardButton as Button
from telebot.types import InlineKeyboardMarkup as Markup

from src import cart, catalog, orders, storage, users

bot = telebot.TeleBot(os.environ["BOT_TOKEN"])


def show(chat_id, products, empty):
    if not products:
        bot.send_message(chat_id, empty)
    for p in products:
        text = f"{p['name']} ({p['country']}) — {p['price']} руб."
        keys = Markup()
        keys.add(Button("В корзину", callback_data=f"add:{p['id']}"))
        image = storage.DATA_DIR.parent / p.get("image", "нет")
        if image.is_file():
            with open(image, "rb") as photo:
                bot.send_photo(chat_id, photo, text, reply_markup=keys)
        else:
            bot.send_message(chat_id, text, reply_markup=keys)


@bot.message_handler(commands=["start"])
def on_start(message):
    user = users.get_user(message.from_user.id)
    name = user["name"] if user else "гость"
    bot.send_message(
        message.chat.id,
        f"Здравствуйте, {name}!\n/catalog — каталог\n/search — поиск\n"
        "/cart — корзина\n/register — регистрация\n"
        "/profile — профиль\n/order — оформить заказ")


@bot.message_handler(commands=["catalog"])
def on_catalog(message):
    show(message.chat.id, catalog.get_catalog(), "Товары не найдены")


@bot.message_handler(commands=["search"])
def on_search(message):
    bot.send_message(message.chat.id, "Введите название:")
    bot.register_next_step_handler(
        message, lambda m: show(m.chat.id,
                                catalog.search_products(m.text or ""),
                                "Ничего не найдено"))


def send_cart(chat_id, user_id):
    content = cart.get_cart(user_id)
    if not content["items"]:
        bot.send_message(chat_id, "Корзина пуста")
        return
    lines, keys = [], Markup()
    for i in content["items"]:
        lines.append(f"{i['name']}: {i['price']} × {i['quantity']}")
        keys.row(
            Button(f"+ {i['name']}", callback_data=f"plus:{i['id']}"),
            Button("−", callback_data=f"minus:{i['id']}"),
            Button("Удалить", callback_data=f"del:{i['id']}"))
    lines.append(f"Итого: {content['total']} руб.")
    bot.send_message(chat_id, "\n".join(lines), reply_markup=keys)


@bot.message_handler(commands=["cart"])
def on_cart(message):
    send_cart(message.chat.id, message.from_user.id)


@bot.callback_query_handler(func=lambda call: True)
def on_button(call):
    action, product_id = call.data.split(":")
    user_id, product_id = call.from_user.id, int(product_id)
    try:
        if action == "add":
            cart.add_to_cart(user_id, product_id)
            bot.answer_callback_query(call.id, "Добавлено")
            return
        delta = {"plus": 1, "minus": -1, "del": -10**6}[action]
        cart.change_quantity(user_id, product_id, delta)
        bot.answer_callback_query(call.id)
        send_cart(call.message.chat.id, user_id)
    except ValueError as error:
        bot.answer_callback_query(call.id, str(error))


@bot.message_handler(commands=["register"])
def on_register(message):
    bot.send_message(message.chat.id, "Введите имя и почту через пробел:")
    bot.register_next_step_handler(message, finish_register)


def finish_register(message):
    name, _, email = (message.text or "").rpartition(" ")
    try:
        users.register_user(message.from_user.id, name, email)
        bot.send_message(message.chat.id, "Готово! /start")
    except ValueError as error:
        bot.send_message(message.chat.id, f"{error}. Повторите: /register")


@bot.message_handler(commands=["profile"])
def on_profile(message):
    user = users.get_user(message.from_user.id)
    text = f"{user['name']}, {user['email']}" if user else "/register"
    bot.send_message(message.chat.id, text)


@bot.message_handler(commands=["order"])
def on_checkout(message):
    bot.send_message(message.chat.id, "Введите адрес доставки:")
    bot.register_next_step_handler(message, finish_order)


def finish_order(message):
    try:
        order = orders.create_order(message.from_user.id, message.text or "")
        text = f"Заказ №{order['order_id']} на {order['total']} руб. принят"
    except ValueError as error:
        text = str(error)
    bot.send_message(message.chat.id, text)


if __name__ == "__main__":
    bot.infinity_polling()
