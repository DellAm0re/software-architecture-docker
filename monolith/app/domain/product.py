from dataclasses import dataclass
from decimal import Decimal, InvalidOperation


class ValidationError(ValueError):
    pass


@dataclass(frozen=True)
class Product:
    name: str
    price: Decimal
    id: int | None = None

    def __post_init__(self):
        if not isinstance(self.name, str) or not 1 <= len(self.name.strip()) <= 100:
            raise ValidationError("Name must contain 1 to 100 characters")
        if isinstance(self.price, bool) or not isinstance(self.price, (int, float, Decimal)):
            raise ValidationError("Price must be a positive number")
        try:
            price = Decimal(str(self.price))
        except (InvalidOperation, ValueError):
            raise ValidationError("Price must be a positive number") from None
        if not price.is_finite() or price <= 0:
            raise ValidationError("Price must be a positive number")
        object.__setattr__(self, "name", self.name.strip())
        object.__setattr__(self, "price", price)
