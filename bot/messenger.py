from abc import ABC, abstractmethod
from typing import Any

from bot.keyboards import Keyboard


class Messenger(ABC):
    @abstractmethod
    def get_updates(self, *, offset: int, timeout: int) -> list[dict[str, Any]]:
        pass

    @abstractmethod
    def send_message(
        self,
        *,
        chat_id: int,
        text: str,
        reply_markup: Keyboard | None = None,
    ) -> None:
        pass

    @abstractmethod
    def delete_message(self, *, chat_id: int, message_id: int) -> None:
        pass

    @abstractmethod
    def answer_callback_query(self, *, callback_query_id: str) -> None:
        pass
