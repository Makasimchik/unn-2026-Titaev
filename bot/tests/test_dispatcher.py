import unittest
from unittest.mock import Mock, patch

from bot.async_messenger import AsyncMessenger
from bot.dispatcher import dispatch
from bot.handlers.handler import Handler, HandlerStatus
from bot.storage import Storage


class TestDispatcher(unittest.IsolatedAsyncioTestCase):
    async def test_skips_unmatched_handler_and_stops_after_stop(self) -> None:
        messenger = Mock(spec=AsyncMessenger)
        storage = Mock(spec=Storage)
        skipped = Mock(spec=Handler)
        matched = Mock(spec=Handler)
        remaining = Mock(spec=Handler)

        skipped.can_handle.return_value = False
        matched.can_handle.return_value = True
        matched.handle.return_value = HandlerStatus.STOP
        update = {"update_id": 1}

        with patch("bot.dispatcher.HANDLERS", (skipped, matched, remaining)):
            await dispatch(update, messenger, storage)

        skipped.handle.assert_not_called()
        matched.handle.assert_awaited_once_with(update, None, messenger, storage)
        remaining.can_handle.assert_not_called()
