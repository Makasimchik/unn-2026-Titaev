from typing import Any

from bot.catalog import DRINKS, PIZZAS, SIZES
from bot.keyboards import Keyboard, make_keyboard
from bot.messenger import Messenger
from bot.storage import Storage


def handle_order_callback(
    update: dict[str, Any],
    messenger: Messenger,
    storage: Storage,
) -> None:
    query = update.get("callback_query")
    if not query:
        return

    messenger.answer_callback_query(callback_query_id=query["id"])

    message = query.get("message")
    data = query.get("data")
    if not message or not isinstance(data, str):
        return

    user_id = query["from"]["id"]
    chat_id = message["chat"]["id"]
    message_id = message["message_id"]

    order = storage.get_order(user_id)
    if order is None:
        return

    keyboard: Keyboard | None = None

    if order.step == "pizza":
        if data not in PIZZAS:
            return

        order.pizza = data
        order.step = "size"
        storage.save_order(user_id, order)

        text = "Выберите размер:"
        keyboard = make_keyboard(SIZES)

    elif order.step == "size":
        if data not in SIZES:
            return

        order.size = data
        order.step = "drink"
        storage.save_order(user_id, order)

        text = "Выберите напиток:"
        keyboard = make_keyboard(DRINKS)

    elif order.step == "drink":
        if data not in DRINKS:
            return

        pizza = order.pizza
        size = order.size
        if pizza not in PIZZAS or size not in SIZES:
            return

        text = (
            "Ваш заказ:\n"
            f"Пицца: {PIZZAS[pizza]}\n"
            f"Размер: {SIZES[size]}\n"
            f"Напиток: {DRINKS[data]}"
        )
        storage.delete_order(user_id)

    else:
        return

    messenger.delete_message(
        chat_id=chat_id,
        message_id=message_id,
    )
    messenger.send_message(
        chat_id=chat_id,
        text=text,
        reply_markup=keyboard,
    )
