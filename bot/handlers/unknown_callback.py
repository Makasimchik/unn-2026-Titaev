from typing import Any

from bot.handlers.handler import Handler, HandlerStatus
from bot.messenger import Messenger
from bot.order import Order
from bot.storage import Storage


class UnknownCallbackHandler(Handler):
    def can_handle(self, update: dict[str, Any], state: Order | None) -> bool:
        query = update.get("callback_query")
        return isinstance(query, dict) and isinstance(query.get("id"), str)

    def handle(
        self,
        update: dict[str, Any],
        state: Order | None,
        messenger: Messenger,
        storage: Storage,
    ) -> HandlerStatus:
        messenger.answer_callback_query(
            callback_query_id=update["callback_query"]["id"]
        )
        return HandlerStatus.STOP
