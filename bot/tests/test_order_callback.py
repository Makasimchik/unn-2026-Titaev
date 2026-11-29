import unittest
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any
from unittest.mock import Mock

from bot.catalog import DRINKS, PIZZAS, SIZES
from bot.handlers.order_callback import handle_order_callback
from bot.messenger import Messenger
from bot.order import Order
from bot.sqlite_storage import SQLiteStorage


def make_update(data: str) -> dict[str, Any]:
    return {
        "callback_query": {
            "id": "callback-123",
            "from": {"id": 123},
            "data": data,
            "message": {
                "message_id": 789,
                "chat": {"id": 456},
            },
        }
    }


class TestOrderCallback(unittest.TestCase):
    def test_all_75_combinations_survive_reopening(self) -> None:
        with TemporaryDirectory() as directory:
            path = str(Path(directory) / "orders.sqlite3")

            for pizza, size, drink in product(PIZZAS, SIZES, DRINKS):
                with self.subTest(pizza=pizza, size=size, drink=drink):
                    storage = SQLiteStorage(path)
                    storage.save_order(123, Order())
                    messenger = Mock(spec=Messenger)

                    steps = (
                        (pizza, SIZES),
                        (size, DRINKS),
                        (drink, None),
                    )

                    for data, next_menu in steps:
                        storage = SQLiteStorage(path)
                        messenger.reset_mock()

                        handle_order_callback(
                            make_update(data),
                            messenger,
                            storage,
                        )

                        messenger.answer_callback_query.assert_called_once_with(
                            callback_query_id="callback-123"
                        )
                        messenger.delete_message.assert_called_once_with(
                            chat_id=456,
                            message_id=789,
                        )
                        messenger.send_message.assert_called_once()
                        self.assertEqual(len(messenger.method_calls), 3)

                        params = messenger.send_message.call_args.kwargs
                        self.assertEqual(params["chat_id"], 456)
                        self.assertTrue(params["text"].strip())

                        if next_menu is not None:
                            buttons = [
                                button
                                for row in params["reply_markup"]["inline_keyboard"]
                                for button in row
                            ]
                            self.assertCountEqual(
                                buttons,
                                [
                                    {"text": title, "callback_data": code}
                                    for code, title in next_menu.items()
                                ],
                            )
                        else:
                            self.assertIn(PIZZAS[pizza], params["text"])
                            self.assertIn(SIZES[size], params["text"])
                            self.assertIn(DRINKS[drink], params["text"])

                    self.assertIsNone(storage.get_order(123))

    def test_unknown_button_does_not_change_order(self) -> None:
        messenger = Mock(spec=Messenger)

        with TemporaryDirectory() as directory:
            path = str(Path(directory) / "orders.sqlite3")
            storage = SQLiteStorage(path)
            order = Order(step="size", pizza="pepperoni")
            storage.save_order(123, order)

            handle_order_callback(
                make_update("unknown"),
                messenger,
                storage,
            )

            self.assertEqual(storage.get_order(123), order)

        messenger.answer_callback_query.assert_called_once_with(
            callback_query_id="callback-123"
        )
        messenger.delete_message.assert_not_called()
        messenger.send_message.assert_not_called()
