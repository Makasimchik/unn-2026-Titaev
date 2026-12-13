from typing import Any

from bot.catalog import DRINKS, PIZZAS, SIZES
from bot.handlers.handler import Handler, HandlerStatus
from bot.messenger import Messenger
from bot.order import Order
from bot.storage import Storage


class PizzaDrinkHandler(Handler):
    def can_handle(self, update: dict[str, Any], state: Order | None) -> bool:
        if state is None or state.step != "drink":
            return False

        query = update.get("callback_query")
        if not isinstance(query, dict) or not query.get("message"):
            return False

        data = query.get("data")
        return (
            isinstance(data, str)
            and data in DRINKS
            and state.pizza in PIZZAS
            and state.size in SIZES
        )

    def handle(
        self,
        update: dict[str, Any],
        state: Order | None,
        messenger: Messenger,
        storage: Storage,
    ) -> HandlerStatus:
        assert state is not None
        assert state.pizza is not None and state.size is not None

        query = update["callback_query"]
        message = query["message"]
        chat_id = message["chat"]["id"]

        messenger.answer_callback_query(callback_query_id=query["id"])

        text = (
            "Ваш заказ:\n"
            f"Пицца: {PIZZAS[state.pizza]}\n"
            f"Размер: {SIZES[state.size]}\n"
            f"Напиток: {DRINKS[query['data']]}"
        )
        storage.delete_order(query["from"]["id"])

        messenger.delete_message(chat_id=chat_id, message_id=message["message_id"])
        messenger.send_message(chat_id=chat_id, text=text)
        return HandlerStatus.STOP
