from bot.dispatcher import dispatch
from bot.messenger import Messenger


def poll_once(messenger: Messenger, offset: int, timeout: int = 30) -> int:
    updates = messenger.get_updates(offset=offset, timeout=timeout)

    for update in updates:
        offset = max(offset, update["update_id"] + 1)
        dispatch(update, messenger)

    return offset


def run_long_polling(messenger: Messenger) -> None:
    offset = 0

    while True:
        offset = poll_once(messenger, offset)
