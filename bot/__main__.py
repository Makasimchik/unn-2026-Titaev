import asyncio
import os

from aiohttp import ClientSession

from bot.async_telegram_messenger import AsyncTelegramMessenger
from bot.long_polling import run_long_polling
from bot.sqlite_storage import SQLiteStorage


async def main() -> None:
    token = os.environ["TELEGRAM_TOKEN"]
    base_url = os.environ.get("TELEGRAM_BASE_URL", "https://api.telegram.org")
    storage = SQLiteStorage("orders.sqlite3")

    async with ClientSession() as session:
        messenger = AsyncTelegramMessenger(token, base_url, session)
        await run_long_polling(messenger, storage)


if __name__ == "__main__":
    asyncio.run(main())
