import unittest
from unittest.mock import create_autospec, patch

from bot.long_polling import poll_once
from bot.messenger import Messenger


class TestLongPolling(unittest.TestCase):
    def test_processes_updates_and_returns_next_offset(self) -> None:
        messenger = create_autospec(Messenger, instance=True)
        messenger.get_updates.return_value = [
            {"update_id": 7, "message": {"text": "Первое"}},
            {"update_id": 9, "message": {"text": "Второе"}},
        ]

        with patch("bot.long_polling.dispatch") as dispatcher:
            next_offset = poll_once(messenger, offset=5, timeout=30)

        messenger.get_updates.assert_called_once_with(offset=5, timeout=30)
        self.assertEqual(next_offset, 10)
        self.assertEqual(dispatcher.call_count, 2)

    def test_keeps_offset_when_no_updates(self) -> None:
        messenger = create_autospec(Messenger, instance=True)
        messenger.get_updates.return_value = []

        next_offset = poll_once(messenger, offset=5, timeout=30)

        self.assertEqual(next_offset, 5)
