import csv
from pathlib import Path
from threading import Lock
from core.order import Order


class CsvOrderRepository:
    def __init__(self, path: str):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.lock = Lock()
        if not self.path.exists() or self.path.stat().st_size == 0:
            with self.path.open("w", newline="", encoding="utf-8") as file:
                csv.writer(file).writerow(["id", "sku", "qty"])

    def create(self, order: Order) -> str:
        with self.lock, self.path.open("a", newline="", encoding="utf-8") as file:
            csv.writer(file).writerow([order.id, order.sku, order.qty])
        return order.id

    def get_by_id(self, order_id: str) -> Order | None:
        with self.lock, self.path.open(newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                if row["id"] == order_id:
                    return Order(row["id"], row["sku"], int(row["qty"]))
        return None
