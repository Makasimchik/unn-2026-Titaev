from typing import Any

from bot.async_messenger import AsyncMessenger
from bot.catalog import DRINKS, SIZES
from bot.handlers.callback_response import respond_to_callback
from bot.handlers.handler import Handler, HandlerStatus
from bot.keyboards import make_keyboard
from bot.order import Order
from bot.storage import Storage


class PizzaSizeHandler(Handler):
    def can_handle(self, update: dict[str, Any], state: Order | None) -> bool:
        if state is None or state.step != "size":
            return False

        query = update.get("callback_query")
        if not isinstance(query, dict) or not query.get("message"):
            return False

        data = query.get("data")
        return isinstance(data, str) and data in SIZES

    async def handle(
        self,
        update: dict[str, Any],
        state: Order | None,
        messenger: AsyncMessenger,
        storage: Storage,
    ) -> HandlerStatus:
        assert state is not None

        query = update["callback_query"]
        message = query["message"]
        chat_id = message["chat"]["id"]

        state.size = query["data"]
        state.step = "drink"
        storage.save_order(query["from"]["id"], state)

        await respond_to_callback(
            messenger,
            chat_id=chat_id,
            message_id=message["message_id"],
            callback_query_id=query["id"],
            text="Выберите напиток:",
            reply_markup=make_keyboard(DRINKS),
        )
        return HandlerStatus.STOP
