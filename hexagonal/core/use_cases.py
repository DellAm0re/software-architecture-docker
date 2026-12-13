from uuid import uuid4
from core.order import Order
from core.ports import OrderRepository


class CreateOrder:
    def __init__(self, repository: OrderRepository):
        self.repository = repository

    def execute(self, sku: str, qty: int) -> str:
        return self.repository.create(Order(str(uuid4()), sku, qty))


class GetOrder:
    def __init__(self, repository: OrderRepository):
        self.repository = repository

    def execute(self, order_id: str) -> Order | None:
        return self.repository.get_by_id(order_id)
