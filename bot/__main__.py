import os

from bot.long_polling import run_long_polling
from bot.telegram_messenger import TelegramMessenger

BASE_URL = os.environ["TELEGRAM_BASE_URL"]
TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
messenger = TelegramMessenger(token=TELEGRAM_TOKEN, base_url=BASE_URL)

run_long_polling(messenger)
