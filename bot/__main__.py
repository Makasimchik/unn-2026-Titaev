import os

from bot.long_polling import run_long_polling
from bot.sqlite_storage import SQLiteStorage
from bot.telegram_messenger import TelegramMessenger

BASE_URL = os.environ.get("TELEGRAM_BASE_URL", "https://api.telegram.org")
TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]

messenger = TelegramMessenger(
    token=TELEGRAM_TOKEN,
    base_url=BASE_URL,
)
storage = SQLiteStorage("orders.sqlite3")

run_long_polling(messenger, storage)
