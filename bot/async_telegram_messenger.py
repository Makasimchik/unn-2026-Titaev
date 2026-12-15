import json
from typing import Any

from aiohttp import ClientSession, ClientTimeout

from bot.keyboards import Keyboard


class AsyncTelegramMessenger:
    def __init__(
        self,
        token: str,
        base_url: str,
        session: ClientSession,
    ) -> None:
        self._token = token
        self._base_url = base_url.rstrip("/")
        self._session = session

    async def _request(self, method: str, **params: object) -> Any:
        url = f"{self._base_url}/bot{self._token}/{method}"
        form = {name: str(value) for name, value in params.items()}

        async with self._session.post(
            url,
            data=form,
            timeout=ClientTimeout(total=75),
        ) as response:
            payload = await response.json(content_type=None)

        if not payload["ok"]:
            raise RuntimeError(payload["description"])

        return payload["result"]

    async def get_updates(self, *, offset: int, timeout: int) -> list[dict[str, Any]]:
        return await self._request(
            "getUpdates",
            offset=offset,
            timeout=timeout,
            limit=100,
            allowed_updates=json.dumps(["message", "callback_query"]),
        )

    async def send_message(
        self,
        *,
        chat_id: int,
        text: str,
        reply_markup: Keyboard | None = None,
    ) -> None:
        params: dict[str, object] = {"chat_id": chat_id, "text": text}

        if reply_markup is not None:
            params["reply_markup"] = json.dumps(reply_markup, ensure_ascii=False)

        await self._request("sendMessage", **params)

    async def delete_message(self, *, chat_id: int, message_id: int) -> None:
        await self._request(
            "deleteMessage",
            chat_id=chat_id,
            message_id=message_id,
        )

    async def answer_callback_query(self, *, callback_query_id: str) -> None:
        await self._request(
            "answerCallbackQuery",
            callback_query_id=callback_query_id,
        )
