from bot.dispatcher import dispatch
from bot.messenger import Messenger
from bot.storage import Storage


def poll_once(
    messenger: Messenger,
    storage: Storage,
    offset: int,
    timeout: int = 30,
) -> int:
    updates = messenger.get_updates(offset=offset, timeout=timeout)

    for update in updates:
        dispatch(update, messenger, storage)
        offset = max(offset, update["update_id"] + 1)

    return offset


def run_long_polling(messenger: Messenger, storage: Storage) -> None:
    offset = 0

    while True:
        offset = poll_once(messenger, storage, offset)
