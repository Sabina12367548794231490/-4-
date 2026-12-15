"""Корзина покупателя. Регистрация для неё не нужна."""
from src import storage


def _find_products():
    return {product["id"]: product for product in storage.load_products()}


def add_to_cart(user_id, product_id):
    """Добавляет одну штуку товара и возвращает корзину.

    Если такого товара нет, поднимает ValueError.
    """
    if product_id not in _find_products():
        raise ValueError("Такого товара нет в каталоге")
    cart = storage.load_cart(user_id)
    key = str(product_id)
    cart[key] = cart.get(key, 0) + 1
    storage.save_cart(user_id, cart)
    return get_cart(user_id)


def change_quantity(user_id, product_id, delta):
    """Меняет количество товара на delta и возвращает корзину.

    Если количество становится 0 или меньше, позиция удаляется.
    Если товара нет в корзине, поднимает ValueError.
    """
    cart = storage.load_cart(user_id)
    key = str(product_id)
    if key not in cart:
        raise ValueError("Этого товара нет в корзине")
    cart[key] += delta
    if cart[key] <= 0:
        del cart[key]
    storage.save_cart(user_id, cart)
    return get_cart(user_id)


def get_cart(user_id):
    """Возвращает {"items": [...], "total": сумма}."""
    products = _find_products()
    items = []
    for key, quantity in storage.load_cart(user_id).items():
        product = products.get(int(key))
        if product is None:
            continue
        items.append({"id": product["id"],
                      "name": product["name"],
                      "price": product["price"],
                      "quantity": quantity})
    total = sum(item["price"] * item["quantity"] for item in items)
    return {"items": items, "total": round(total, 2)}


def clear_cart(user_id):
    """Очищает корзину пользователя."""
    storage.save_cart(user_id, {})
