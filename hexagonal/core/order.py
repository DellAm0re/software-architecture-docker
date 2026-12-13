from dataclasses import dataclass


class ValidationError(ValueError):
    pass


@dataclass(frozen=True)
class Order:
    id: str
    sku: str
    qty: int

    def __post_init__(self):
        if not isinstance(self.sku, str) or not self.sku.strip():
            raise ValidationError("SKU is required")
        if type(self.qty) is not int or self.qty <= 0:
            raise ValidationError("Quantity must be a positive integer")
        object.__setattr__(self, "sku", self.sku.strip())
