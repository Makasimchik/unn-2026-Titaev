from bot.handlers.echo import EchoHandler
from bot.handlers.handler import Handler

HANDLERS: tuple[Handler, ...] = (EchoHandler(),)
