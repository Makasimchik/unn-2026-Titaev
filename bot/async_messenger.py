from typing import Any, Protocol

from bot.keyboards import Keyboard


class AsyncMessenger(Protocol):
    async def get_updates(
        self, *, offset: int, timeout: int
    ) -> list[dict[str, Any]]: ...

    async def send_message(
        self,
        *,
        chat_id: int,
        text: str,
        reply_markup: Keyboard | None = None,
    ) -> None: ...

    async def delete_message(self, *, chat_id: int, message_id: int) -> None: ...

    async def answer_callback_query(self, *, callback_query_id: str) -> None: ...
