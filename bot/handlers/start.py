from typing import Any

from bot.async_messenger import AsyncMessenger
from bot.catalog import PIZZAS
from bot.handlers.handler import Handler, HandlerStatus
from bot.keyboards import make_keyboard
from bot.order import Order
from bot.storage import Storage


class StartHandler(Handler):
    def can_handle(self, update: dict[str, Any], state: Order | None) -> bool:
        message = update.get("message")
        return isinstance(message, dict) and message.get("text") == "/start"

    async def handle(
        self,
        update: dict[str, Any],
        state: Order | None,
        messenger: AsyncMessenger,
        storage: Storage,
    ) -> HandlerStatus:
        message = update["message"]
        storage.save_order(message["from"]["id"], Order())
        await messenger.send_message(
            chat_id=message["chat"]["id"],
            text="Выберите пиццу:",
            reply_markup=make_keyboard(PIZZAS),
        )
        return HandlerStatus.STOP
