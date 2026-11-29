import json
import urllib.parse
import urllib.request
from typing import Any

from bot.keyboards import Keyboard
from bot.messenger import Messenger


class TelegramMessenger(Messenger):
    def __init__(self, token: str, base_url: str) -> None:
        self._token = token
        self._base_url = base_url.rstrip("/")

    def _request(self, method: str, **params: object) -> Any:
        url = f"{self._base_url}/bot{self._token}/{method}"
        encoded = urllib.parse.urlencode(params)
        body = encoded.encode("utf-8")
        request = urllib.request.Request(url, data=body, method="POST")

        with urllib.request.urlopen(request, timeout=40) as response:
            raw_data = response.read()

        payload = json.loads(raw_data)
        if not payload["ok"]:
            raise RuntimeError(payload["description"])
        return payload["result"]

    def get_updates(self, *, offset: int, timeout: int) -> list[dict[str, Any]]:
        return self._request(
            "getUpdates",
            offset=offset,
            timeout=timeout,
            limit=100,
            allowed_updates=json.dumps(["message", "callback_query"]),
        )

    def send_message(
        self,
        *,
        chat_id: int,
        text: str,
        reply_markup: Keyboard | None = None,
    ) -> None:
        params: dict[str, object] = {
            "chat_id": chat_id,
            "text": text,
        }

        if reply_markup is not None:
            params["reply_markup"] = json.dumps(
                reply_markup,
                ensure_ascii=False,
            )

        self._request("sendMessage", **params)

    def delete_message(self, *, chat_id: int, message_id: int) -> None:
        self._request(
            "deleteMessage",
            chat_id=chat_id,
            message_id=message_id,
        )

    def answer_callback_query(self, *, callback_query_id: str) -> None:
        self._request(
            "answerCallbackQuery",
            callback_query_id=callback_query_id,
        )
