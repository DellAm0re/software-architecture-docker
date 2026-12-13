import os
from pathlib import Path
import psycopg
from app.domain.product import Product


class PostgresProductRepository:
    def connect(self):
        return psycopg.connect(
            host=os.getenv("DB_HOST", "db"), port=os.getenv("DB_PORT", "5432"),
            dbname=os.getenv("DB_NAME", "shop"), user=os.getenv("DB_USER", "shop"),
            password=os.getenv("DB_PASS", "shop"), connect_timeout=5,
        )

    def migrate(self):
        directory = Path(__file__).parent / "migrations"
        with self.connect() as conn:
            for migration in sorted(directory.glob("*.sql")):
                conn.execute(migration.read_text(encoding="utf-8"))

    def create(self, product: Product) -> int:
        with self.connect() as conn:
            row = conn.execute(
                "INSERT INTO products (name, price) VALUES (%s, %s) RETURNING id",
                (product.name, product.price),
            ).fetchone()
            return row[0]

    def list(self) -> list[Product]:
        with self.connect() as conn:
            rows = conn.execute("SELECT id, name, price FROM products ORDER BY id").fetchall()
        return [Product(id=i, name=n, price=p) for i, n, p in rows]
