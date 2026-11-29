import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock

from bot.catalog import PIZZAS
from bot.handlers.start import handle_start
from bot.messenger import Messenger
from bot.order import Order
from bot.sqlite_storage import SQLiteStorage


class TestStartHandler(unittest.TestCase):
    def test_starts_order_and_sends_pizza_menu(self) -> None:
        messenger = Mock(spec=Messenger)

        with TemporaryDirectory() as directory:
            storage = SQLiteStorage(str(Path(directory) / "orders.sqlite3"))
            update = {
                "message": {
                    "text": "/start",
                    "from": {"id": 123},
                    "chat": {"id": 456},
                }
            }

            handle_start(update, messenger, storage)

            self.assertEqual(storage.get_order(123), Order())
            self.assertIsNone(storage.get_order(456))

        messenger.send_message.assert_called_once()
        params = messenger.send_message.call_args.kwargs

        self.assertEqual(params["chat_id"], 456)
        self.assertTrue(params["text"].strip())

        buttons = [
            button
            for row in params["reply_markup"]["inline_keyboard"]
            for button in row
        ]
        self.assertCountEqual(
            buttons,
            [{"text": title, "callback_data": code} for code, title in PIZZAS.items()],
        )

    def test_repeated_start_resets_previous_order(self) -> None:
        messenger = Mock(spec=Messenger)

        with TemporaryDirectory() as directory:
            storage = SQLiteStorage(str(Path(directory) / "orders.sqlite3"))
            storage.save_order(
                123,
                Order(step="drink", pizza="pepperoni", size="large"),
            )
            update = {
                "message": {
                    "text": "/start",
                    "from": {"id": 123},
                    "chat": {"id": 456},
                }
            }

            handle_start(update, messenger, storage)

            self.assertEqual(storage.get_order(123), Order())

        messenger.send_message.assert_called_once()

    def test_ignores_other_input(self) -> None:
        messenger = Mock(spec=Messenger)

        with TemporaryDirectory() as directory:
            storage = SQLiteStorage(str(Path(directory) / "orders.sqlite3"))

            for text in ("привет", "/start extra", " /start"):
                with self.subTest(text=text):
                    update = {
                        "message": {
                            "text": text,
                            "from": {"id": 123},
                            "chat": {"id": 456},
                        }
                    }

                    handle_start(update, messenger, storage)

                    self.assertIsNone(storage.get_order(123))

        messenger.send_message.assert_not_called()
