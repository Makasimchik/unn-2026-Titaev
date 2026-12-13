from typing import Any

from bot.handlers import HANDLERS
from bot.messenger import Messenger


def dispatch(update: dict[str, Any], messenger: Messenger) -> None:
    for handler in HANDLERS:
        if handler.can_handle(update):
            handler.handle(update, messenger)
            return
