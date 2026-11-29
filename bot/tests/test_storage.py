import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from bot.order import Order
from bot.sqlite_storage import SQLiteStorage


class TestSQLiteStorage(unittest.TestCase):
    def test_order_survives_reopening(self) -> None:
        with TemporaryDirectory() as directory:
            path = str(Path(directory) / "orders.sqlite3")
            storage = SQLiteStorage(path)
            order = Order(step="size", pizza="pepperoni")

            storage.save_order(123, order)

            reopened_storage = SQLiteStorage(path)

            self.assertEqual(reopened_storage.get_order(123), order)

    def test_reset_does_not_change_another_users_order(self) -> None:
        with TemporaryDirectory() as directory:
            path = str(Path(directory) / "orders.sqlite3")
            storage = SQLiteStorage(path)
            order = Order(step="drink", pizza="margherita", size="large")
            storage.save_order(123, order)
            storage.save_order(456, order)

            storage.save_order(123, Order())

            self.assertEqual(storage.get_order(123), Order())
            self.assertEqual(storage.get_order(456), order)

    def test_deletes_order(self) -> None:
        with TemporaryDirectory() as directory:
            path = str(Path(directory) / "orders.sqlite3")
            storage = SQLiteStorage(path)
            storage.save_order(123, Order())

            storage.delete_order(123)

            self.assertIsNone(storage.get_order(123))
