import unittest
from unittest.mock import create_autospec

from bot.dispatcher import dispatch
from bot.messenger import Messenger


class TestEchoHandler(unittest.TestCase):
    def test_replies_with_same_text(self) -> None:
        messenger = create_autospec(Messenger, instance=True)
        update = {
            "message": {
                "chat": {"id": 123},
                "text": "Привет!",
            }
        }

        dispatch(update, messenger)

        messenger.send_message.assert_called_once_with(
            chat_id=123,
            text="Привет!",
        )

    def test_ignores_message_without_text(self) -> None:
        messenger = create_autospec(Messenger, instance=True)
        update = {
            "message": {
                "chat": {"id": 123},
                "sticker": {"file_id": "example"},
            }
        }

        dispatch(update, messenger)

        messenger.send_message.assert_not_called()
