from typing import Any

from bot.catalog import PIZZAS
from bot.keyboards import make_keyboard
from bot.messenger import Messenger
from bot.order import Order
from bot.storage import Storage


def handle_start(
    update: dict[str, Any],
    messenger: Messenger,
    storage: Storage,
) -> None:
    message = update.get("message")
    if not message or message.get("text") != "/start":
        return

    user_id = message["from"]["id"]
    chat_id = message["chat"]["id"]

    storage.save_order(user_id, Order())

    messenger.send_message(
        chat_id=chat_id,
        text="Выберите пиццу:",
        reply_markup=make_keyboard(PIZZAS),
    )
