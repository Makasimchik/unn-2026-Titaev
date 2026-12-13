from bot.handlers.handler import Handler
from bot.handlers.pizza_drink import PizzaDrinkHandler
from bot.handlers.pizza_size import PizzaSizeHandler
from bot.handlers.pizza_type import PizzaTypeHandler
from bot.handlers.start import StartHandler
from bot.handlers.unknown_callback import UnknownCallbackHandler

HANDLERS: tuple[Handler, ...] = (
    StartHandler(),
    PizzaTypeHandler(),
    PizzaSizeHandler(),
    PizzaDrinkHandler(),
    UnknownCallbackHandler(),
)
