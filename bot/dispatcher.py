from typing import Any

from bot.handlers import HANDLERS
from bot.handlers.handler import HandlerStatus
from bot.messenger import Messenger
from bot.order import Order
from bot.storage import Storage


def get_order_state(update: dict[str, Any], storage: Storage) -> Order | None:
    event = update.get("callback_query") or update.get("message")
    if not isinstance(event, dict):
        return None

    sender = event.get("from")
    if not isinstance(sender, dict):
        return None

    user_id = sender.get("id")
    if not isinstance(user_id, int):
        return None

    return storage.get_order(user_id)


def dispatch(
    update: dict[str, Any],
    messenger: Messenger,
    storage: Storage,
) -> None:
    state = get_order_state(update, storage)

    for handler in HANDLERS:
        if not handler.can_handle(update, state):
            continue

        if handler.handle(update, state, messenger, storage) is HandlerStatus.STOP:
            break
