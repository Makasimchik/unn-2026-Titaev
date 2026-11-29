import sqlite3
from contextlib import closing

from bot.order import Order
from bot.storage import Storage


class SQLiteStorage(Storage):
    def __init__(self, path: str) -> None:
        self._path = path

        with closing(sqlite3.connect(self._path)) as connection:
            with connection:
                connection.execute(
                    """
                    CREATE TABLE IF NOT EXISTS orders (
                        user_id INTEGER PRIMARY KEY,
                        step TEXT NOT NULL,
                        pizza TEXT,
                        size TEXT,
                        drink TEXT
                    )
                    """
                )

    def save_order(self, user_id: int, order: Order) -> None:
        with closing(sqlite3.connect(self._path)) as connection:
            with connection:
                connection.execute(
                    """
                    INSERT INTO orders (user_id, step, pizza, size, drink)
                    VALUES (?, ?, ?, ?, ?)
                    ON CONFLICT(user_id) DO UPDATE SET
                        step = excluded.step,
                        pizza = excluded.pizza,
                        size = excluded.size,
                        drink = excluded.drink
                    """,
                    (
                        user_id,
                        order.step,
                        order.pizza,
                        order.size,
                        order.drink,
                    ),
                )

    def get_order(self, user_id: int) -> Order | None:
        with closing(sqlite3.connect(self._path)) as connection:
            row = connection.execute(
                """
                SELECT step, pizza, size, drink
                FROM orders
                WHERE user_id = ?
                """,
                (user_id,),
            ).fetchone()

        if row is None:
            return None

        return Order(
            step=row[0],
            pizza=row[1],
            size=row[2],
            drink=row[3],
        )

    def delete_order(self, user_id: int) -> None:
        with closing(sqlite3.connect(self._path)) as connection:
            with connection:
                connection.execute(
                    "DELETE FROM orders WHERE user_id = ?",
                    (user_id,),
                )
