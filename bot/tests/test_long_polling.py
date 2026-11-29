import unittest
from unittest.mock import Mock, call, patch

from bot.long_polling import poll_once
from bot.messenger import Messenger
from bot.storage import Storage


class TestLongPolling(unittest.TestCase):
    def test_processes_updates_and_returns_next_offset(self) -> None:
        messenger = Mock(spec=Messenger)
        storage = Mock(spec=Storage)
        updates = [{"update_id": 7}, {"update_id": 9}]
        messenger.get_updates.return_value = updates

        with patch("bot.long_polling.dispatch") as handler:
            next_offset = poll_once(messenger, storage, offset=0)

        messenger.get_updates.assert_called_once_with(offset=0, timeout=30)
        self.assertEqual(
            handler.call_args_list,
            [
                call(updates[0], messenger, storage),
                call(updates[1], messenger, storage),
            ],
        )
        self.assertEqual(next_offset, 10)

    def test_keeps_offset_when_no_updates(self) -> None:
        messenger = Mock(spec=Messenger)
        storage = Mock(spec=Storage)
        messenger.get_updates.return_value = []

        with patch("bot.long_polling.dispatch") as handler:
            next_offset = poll_once(messenger, storage, offset=5)

        self.assertEqual(next_offset, 5)
        handler.assert_not_called()
