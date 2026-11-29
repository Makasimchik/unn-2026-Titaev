from abc import ABC, abstractmethod

from bot.order import Order


class Storage(ABC):
    @abstractmethod
    def get_order(self, user_id: int) -> Order | None:
        pass

    @abstractmethod
    def save_order(self, user_id: int, order: Order) -> None:
        pass

    @abstractmethod
    def delete_order(self, user_id: int) -> None:
        pass
