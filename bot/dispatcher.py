from typing import Any

from bot.handlers.echo import handle_echo
from bot.messenger import Messenger


def dispatch(update: dict[str, Any], messenger: Messenger) -> None:
    handle_echo(update, messenger)
