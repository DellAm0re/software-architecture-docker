from unittest.mock import Mock
import pytest
from core.order import Order, ValidationError
from core.use_cases import CreateOrder, GetOrder
from adapters.file.csv_repo import CsvOrderRepository


@pytest.mark.parametrize("sku,qty", [("", 2), ("ABC", 0), ("ABC", -1), ("ABC", True)])
def test_invalid(sku, qty):
    repo = Mock()
    with pytest.raises(ValidationError):
        CreateOrder(repo).execute(sku, qty)
    repo.create.assert_not_called()


def test_create():
    repo = Mock()
    repo.create.side_effect = lambda order: order.id
    order_id = CreateOrder(repo).execute("ABC", 2)
    assert repo.create.call_args.args[0] == Order(order_id, "ABC", 2)


def test_get():
    repo = Mock()
    repo.get_by_id.return_value = Order("1", "ABC", 2)
    assert GetOrder(repo).execute("1").qty == 2
    repo.get_by_id.assert_called_once_with("1")


def test_csv(tmp_path):
    path = tmp_path / "orders.csv"
    repo = CsvOrderRepository(str(path))
    order_id = CreateOrder(repo).execute("ABC", 2)
    reopened = CsvOrderRepository(str(path))
    assert GetOrder(reopened).execute(order_id) == Order(order_id, "ABC", 2)
    assert GetOrder(reopened).execute("missing") is None
