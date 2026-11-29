from typing import Any

from bot.handlers.order_callback import handle_order_callback
from bot.handlers.start import handle_start
from bot.messenger import Messenger
from bot.storage import Storage


def dispatch(
    update: dict[str, Any],
    messenger: Messenger,
    storage: Storage,
) -> None:
    handle_start(update, messenger, storage)
    handle_order_callback(update, messenger, storage)
