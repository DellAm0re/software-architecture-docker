from typing import Protocol
from app.domain.product import Product


class ProductRepository(Protocol):
    def create(self, product: Product) -> int: ...
    def list(self) -> list[Product]: ...
