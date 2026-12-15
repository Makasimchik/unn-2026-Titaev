from abc import ABC, abstractmethod
from enum import Enum, auto
from typing import Any

from bot.async_messenger import AsyncMessenger
from bot.order import Order
from bot.storage import Storage


class HandlerStatus(Enum):
    CONTINUE = auto()
    STOP = auto()


class Handler(ABC):
    @abstractmethod
    def can_handle(self, update: dict[str, Any], state: Order | None) -> bool:
        pass

    @abstractmethod
    async def handle(
        self,
        update: dict[str, Any],
        state: Order | None,
        messenger: AsyncMessenger,
        storage: Storage,
    ) -> HandlerStatus:
        pass
