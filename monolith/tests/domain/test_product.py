import pytest
from app.domain.product import Product, ValidationError


@pytest.mark.parametrize("name,price", [("", 10), ("Desk", -1), ("Desk", 0), ("x"*101, 1), ("Desk", "NaN")])
def test_invalid_product(name, price):
    with pytest.raises(ValidationError):
        Product(name, price)


def test_valid_product():
    assert Product(" Desk ", 10).name == "Desk"
