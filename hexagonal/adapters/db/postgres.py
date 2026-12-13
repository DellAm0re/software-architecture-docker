import os
import psycopg
from core.order import Order


class PostgresOrderRepository:
    def connect(self):
        return psycopg.connect(host=os.getenv("DB_HOST", "db"), port=os.getenv("DB_PORT", "5432"),
                               dbname=os.getenv("DB_NAME", "shop"), user=os.getenv("DB_USER", "shop"),
                               password=os.getenv("DB_PASS", "shop"), connect_timeout=5)

    def migrate(self):
        with self.connect() as conn:
            conn.execute("CREATE TABLE IF NOT EXISTS orders (id TEXT PRIMARY KEY, sku TEXT NOT NULL, qty INTEGER NOT NULL CHECK (qty > 0))")

    def create(self, order: Order) -> str:
        with self.connect() as conn:
            conn.execute("INSERT INTO orders (id, sku, qty) VALUES (%s, %s, %s)", (order.id, order.sku, order.qty))
        return order.id

    def get_by_id(self, order_id: str) -> Order | None:
        with self.connect() as conn:
            row = conn.execute("SELECT id, sku, qty FROM orders WHERE id = %s", (order_id,)).fetchone()
        return Order(*row) if row else None
