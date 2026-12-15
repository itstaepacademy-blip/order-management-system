"""SQLite-хранилище заказов."""

import json
import sqlite3

from models.order import Order, OrderItem


class OrderRepository:
    def __init__(self, database_path: str = "orders.db") -> None:
        self.database_path = database_path
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.database_path)
        connection.row_factory = sqlite3.Row
        return connection

    def _initialize(self) -> None:
        with self._connect() as connection:
            connection.execute(
                """CREATE TABLE IF NOT EXISTS orders (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    customer TEXT NOT NULL,
                    items TEXT NOT NULL,
                    shipping_type TEXT NOT NULL,
                    discount_code TEXT,
                    status TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )"""
            )

    @staticmethod
    def _row_to_order(row: sqlite3.Row) -> Order:
        items = [OrderItem(**item) for item in json.loads(row["items"])]
        return Order(
            customer=row["customer"],
            items=items,
            shipping_type=row["shipping_type"],
            discount_code=row["discount_code"],
            status=row["status"],
            order_id=row["id"],
            created_at=row["created_at"],
        )

    def add(self, order: Order) -> Order:
        payload = [
            {"name": item.name, "price": item.price, "quantity": item.quantity}
            for item in order.items
        ]
        with self._connect() as connection:
            cursor = connection.execute(
                """INSERT INTO orders
                (customer, items, shipping_type, discount_code, status, created_at)
                VALUES (?, ?, ?, ?, ?, ?)""",
                (
                    order.customer,
                    json.dumps(payload, ensure_ascii=False),
                    order.shipping_type,
                    order.discount_code,
                    order.status,
                    order.created_at,
                ),
            )
            order.order_id = int(cursor.lastrowid)
        return order

    def get(self, order_id: int) -> Order | None:
        with self._connect() as connection:
            row = connection.execute(
                "SELECT * FROM orders WHERE id = ?", (order_id,)
            ).fetchone()
        if row is None:
            return None
        return self._row_to_order(row)

    def list_all(self) -> list[Order]:
        with self._connect() as connection:
            rows = connection.execute(
                "SELECT * FROM orders ORDER BY id"
            ).fetchall()
        return [self._row_to_order(row) for row in rows]

    def update(self, order: Order) -> None:
        if order.order_id is None:
            raise ValueError("Сначала сохраните заказ")
        with self._connect() as connection:
            connection.execute(
                "UPDATE orders SET status = ? WHERE id = ?",
                (order.status, order.order_id),
            )
