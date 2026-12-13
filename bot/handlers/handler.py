from abc import ABC, abstractmethod
from typing import Any

from bot.messenger import Messenger


class Handler(ABC):
    @abstractmethod
    def can_handle(self, update: dict[str, Any]) -> bool:
        pass

    @abstractmethod
    def handle(self, update: dict[str, Any], messenger: Messenger) -> None:
        pass
