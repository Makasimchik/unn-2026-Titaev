from typing import Any

from bot.handlers.handler import Handler
from bot.messenger import Messenger


class EchoHandler(Handler):
    def can_handle(self, update: dict[str, Any]) -> bool:
        message = update.get("message")
        if not isinstance(message, dict):
            return False

        text = message.get("text")
        return isinstance(text, str) and bool(text)

    def handle(self, update: dict[str, Any], messenger: Messenger) -> None:
        message = update["message"]
        messenger.send_message(
            chat_id=message["chat"]["id"],
            text=message["text"],
        )
