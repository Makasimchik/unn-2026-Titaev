import json
import urllib.parse
import urllib.request
from typing import Any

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
            allowed_updates=json.dumps(["message"]),
        )

    def send_message(self, *, chat_id: int, text: str) -> None:
        self._request("sendMessage", chat_id=chat_id, text=text)
