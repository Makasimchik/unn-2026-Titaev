import unittest
from unittest.mock import create_autospec, patch

from bot.dispatcher import dispatch
from bot.messenger import Messenger


class TestDispatcher(unittest.TestCase):
    def test_passes_update_to_echo_handler(self) -> None:
        messenger = create_autospec(Messenger, instance=True)
        update = {"message": {"chat": {"id": 123}, "text": "Привет"}}

        with patch("bot.dispatcher.handle_echo") as handler:
            dispatch(update, messenger)

        handler.assert_called_once_with(update, messenger)
