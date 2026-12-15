import asyncio
import unittest
from typing import Any
from unittest.mock import Mock, call, patch

from bot.async_messenger import AsyncMessenger
from bot.long_polling import run_long_polling
from bot.storage import Storage


class TestLongPolling(unittest.IsolatedAsyncioTestCase):
    async def test_polls_again_while_users_are_processed_in_order(self) -> None:
        messenger = Mock(spec=AsyncMessenger)
        storage = Mock(spec=Storage)

        next_poll_started = asyncio.Event()
        allow_empty_poll = asyncio.Event()
        repeat_poll_started = asyncio.Event()
        first_started = asyncio.Event()
        release_first = asyncio.Event()
        second_started = asyncio.Event()
        other_user_started = asyncio.Event()
        keep_poll_open = asyncio.Event()

        async def get_updates(*, offset: int, timeout: int) -> list[dict[str, Any]]:
            if offset == 0:
                return [
                    {"update_id": 41, "message": {"from": {"id": 1}}},
                    {"update_id": 42, "message": {"from": {"id": 1}}},
                    {"update_id": 43, "message": {"from": {"id": 2}}},
                ]

            if not next_poll_started.is_set():
                next_poll_started.set()
                await allow_empty_poll.wait()
                return []

            repeat_poll_started.set()
            await keep_poll_open.wait()
            return []

        async def handle_update(
            update: dict[str, Any],
            messenger: AsyncMessenger,
            storage: Storage,
        ) -> None:
            if update["update_id"] == 41:
                first_started.set()
                await release_first.wait()
            elif update["update_id"] == 42:
                second_started.set()
            else:
                other_user_started.set()

        messenger.get_updates.side_effect = get_updates

        with patch("bot.long_polling.dispatch", side_effect=handle_update):
            polling = asyncio.create_task(run_long_polling(messenger, storage))

            try:
                await asyncio.wait_for(first_started.wait(), timeout=5)
                await asyncio.wait_for(next_poll_started.wait(), timeout=5)
                await asyncio.wait_for(other_user_started.wait(), timeout=5)

                self.assertFalse(second_started.is_set())
                self.assertEqual(
                    messenger.get_updates.await_args_list,
                    [call(offset=0, timeout=30), call(offset=44, timeout=30)],
                )

                allow_empty_poll.set()
                await asyncio.wait_for(repeat_poll_started.wait(), timeout=5)
                self.assertEqual(
                    messenger.get_updates.await_args_list,
                    [
                        call(offset=0, timeout=30),
                        call(offset=44, timeout=30),
                        call(offset=44, timeout=30),
                    ],
                )
                self.assertFalse(second_started.is_set())

                release_first.set()
                await asyncio.wait_for(second_started.wait(), timeout=5)
            finally:
                polling.cancel()
                await asyncio.gather(polling, return_exceptions=True)
