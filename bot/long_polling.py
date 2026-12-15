import asyncio
import logging
from collections import deque
from typing import Any

from bot.async_messenger import AsyncMessenger
from bot.dispatcher import dispatch, get_user_id
from bot.storage import Storage

logger = logging.getLogger(__name__)


async def run_long_polling(
    messenger: AsyncMessenger,
    storage: Storage,
) -> None:
    offset = 0
    queues: dict[int | None, deque[dict[str, Any]]] = {}
    workers: set[asyncio.Task[None]] = set()

    async def process_queue(
        user_id: int | None,
        queue: deque[dict[str, Any]],
    ) -> None:
        try:
            while queue:
                update = queue.popleft()
                try:
                    await dispatch(update, messenger, storage)
                except Exception as error:
                    logger.error(
                        "Ошибка обработки обновления %s: %s",
                        update.get("update_id"),
                        type(error).__name__,
                    )
        finally:
            del queues[user_id]

    try:
        while True:
            updates = await messenger.get_updates(offset=offset, timeout=30)

            for update in updates:
                offset = max(offset, update["update_id"] + 1)
                user_id = get_user_id(update)

                queue = queues.get(user_id)
                if queue is None:
                    queue = deque([update])
                    queues[user_id] = queue
                    worker = asyncio.create_task(process_queue(user_id, queue))
                    workers.add(worker)
                    worker.add_done_callback(workers.discard)
                else:
                    queue.append(update)
    finally:
        for worker in workers:
            worker.cancel()
        await asyncio.gather(*workers, return_exceptions=True)
