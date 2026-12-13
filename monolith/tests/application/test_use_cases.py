from unittest.mock import Mock
import pytest
from app.application.use_cases import CreateProduct, CreateProductDTO, ListProducts
from app.domain.product import Product, ValidationError


def test_create():
    repo = Mock()
    repo.create.return_value = 1
    assert CreateProduct(repo).execute(CreateProductDTO("Desk", 199.9)) == 1
    repo.create.assert_called_once_with(Product("Desk", 199.9))


def test_invalid_input():
    repo = Mock()
    with pytest.raises(ValidationError):
        CreateProduct(repo).execute(CreateProductDTO("", 5))
    repo.create.assert_not_called()


def test_list():
    repo = Mock()
    repo.list.return_value = [Product("Desk", 10, 1)]
    assert ListProducts(repo).execute() == repo.list.return_value
