from typing import Any

from bot.catalog import PIZZAS, SIZES
from bot.handlers.handler import Handler, HandlerStatus
from bot.keyboards import make_keyboard
from bot.messenger import Messenger
from bot.order import Order
from bot.storage import Storage


class PizzaTypeHandler(Handler):
    def can_handle(self, update: dict[str, Any], state: Order | None) -> bool:
        if state is None or state.step != "pizza":
            return False

        query = update.get("callback_query")
        if not isinstance(query, dict) or not query.get("message"):
            return False

        data = query.get("data")
        return isinstance(data, str) and data in PIZZAS

    def handle(
        self,
        update: dict[str, Any],
        state: Order | None,
        messenger: Messenger,
        storage: Storage,
    ) -> HandlerStatus:
        assert state is not None

        query = update["callback_query"]
        message = query["message"]
        user_id = query["from"]["id"]
        chat_id = message["chat"]["id"]

        messenger.answer_callback_query(callback_query_id=query["id"])

        state.pizza = query["data"]
        state.step = "size"
        storage.save_order(user_id, state)

        messenger.delete_message(chat_id=chat_id, message_id=message["message_id"])
        messenger.send_message(
            chat_id=chat_id,
            text="Выберите размер:",
            reply_markup=make_keyboard(SIZES),
        )
        return HandlerStatus.STOP
