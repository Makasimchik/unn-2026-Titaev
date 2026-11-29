import unittest
from unittest.mock import Mock, patch

from bot.dispatcher import dispatch
from bot.messenger import Messenger
from bot.storage import Storage


class TestDispatcher(unittest.TestCase):
    def test_passes_update_to_start_handler(self) -> None:
        messenger = Mock(spec=Messenger)
        storage = Mock(spec=Storage)
        update = {
            "message": {
                "text": "/start",
                "from": {"id": 123},
                "chat": {"id": 456},
            }
        }

        with patch("bot.dispatcher.handle_start") as handler:
            dispatch(update, messenger, storage)

        handler.assert_called_once_with(update, messenger, storage)
