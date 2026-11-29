from typing import Any

from bot.messenger import Messenger


def handle_echo(update: dict[str, Any], messenger: Messenger) -> None:
    message = update.get("message")
    if message is None:
        return

    text = message.get("text")
    if not text:
        return

    chat_id = message["chat"]["id"]
    messenger.send_message(chat_id=chat_id, text=text)
    print("Ответ отправлен")
