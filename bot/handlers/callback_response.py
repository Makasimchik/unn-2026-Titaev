import asyncio

from bot.async_messenger import AsyncMessenger
from bot.keyboards import Keyboard


async def respond_to_callback(
    messenger: AsyncMessenger,
    *,
    chat_id: int,
    message_id: int,
    callback_query_id: str,
    text: str,
    reply_markup: Keyboard | None = None,
) -> None:
    results = await asyncio.gather(
        messenger.delete_message(chat_id=chat_id, message_id=message_id),
        messenger.send_message(
            chat_id=chat_id,
            text=text,
            reply_markup=reply_markup,
        ),
        messenger.answer_callback_query(callback_query_id=callback_query_id),
        return_exceptions=True,
    )

    for result in results:
        if isinstance(result, BaseException):
            raise result
