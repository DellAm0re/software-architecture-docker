from dataclasses import dataclass
from app.domain.product import Product
from app.domain.repository import ProductRepository


@dataclass(frozen=True)
class CreateProductDTO:
    name: str
    price: object


class CreateProduct:
    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def execute(self, dto: CreateProductDTO) -> int:
        return self.repository.create(Product(name=dto.name, price=dto.price))


class ListProducts:
    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def execute(self) -> list[Product]:
        return self.repository.list()
