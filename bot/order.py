from dataclasses import dataclass
from typing import Literal


@dataclass
class Order:
    step: Literal["pizza", "size", "drink"] = "pizza"
    pizza: str | None = None
    size: str | None = None
    drink: str | None = None
