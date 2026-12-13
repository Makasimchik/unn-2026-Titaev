import unittest
from unittest.mock import Mock, patch

from bot.dispatcher import dispatch
from bot.handlers.handler import Handler
from bot.messenger import Messenger


class TestDispatcher(unittest.TestCase):
    def test_calls_only_the_first_matching_handler(self) -> None:
        messenger = Mock(spec=Messenger)
        skipped = Mock(spec=Handler)
        matched = Mock(spec=Handler)
        remaining = Mock(spec=Handler)

        skipped.can_handle.return_value = False
        matched.can_handle.return_value = True
        update = {"update_id": 1}

        with patch("bot.dispatcher.HANDLERS", (skipped, matched, remaining)):
            dispatch(update, messenger)

        skipped.handle.assert_not_called()
        matched.handle.assert_called_once_with(update, messenger)
        remaining.can_handle.assert_not_called()
