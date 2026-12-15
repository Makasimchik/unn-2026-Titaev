from typing import Any

from bot.async_messenger import AsyncMessenger
from bot.handlers import HANDLERS
from bot.handlers.handler import HandlerStatus
from bot.storage import Storage


def get_user_id(update: dict[str, Any]) -> int | None:
    event = update.get("callback_query") or update.get("message")
    if not isinstance(event, dict):
        return None

    sender = event.get("from")
    if not isinstance(sender, dict):
        return None

    user_id = sender.get("id")
    return user_id if isinstance(user_id, int) else None


async def dispatch(
    update: dict[str, Any],
    messenger: AsyncMessenger,
    storage: Storage,
) -> None:
    user_id = get_user_id(update)
    state = storage.get_order(user_id) if user_id is not None else None

    for handler in HANDLERS:
        if not handler.can_handle(update, state):
            continue

        status = await handler.handle(update, state, messenger, storage)
        if status is HandlerStatus.STOP:
            break
