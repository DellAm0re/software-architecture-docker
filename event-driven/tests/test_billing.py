import sys
from pathlib import Path
from unittest.mock import Mock
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "services" / "billing"))
from billing import Billing


def test_duplicate_payment():
    publish = Mock()
    billing = Billing(publish, lambda: "2026-01-01T00:00:00+00:00")
    event = {"type":"OrderCreated", "orderId":"1", "qty":2}
    billing.handle(event)
    billing.handle(event)
    publish.assert_called_once_with("PaymentCaptured", {"orderId":"1", "amount":200, "ts":"2026-01-01T00:00:00+00:00"})


def test_other_event_ignored():
    publish = Mock()
    Billing(publish, lambda: "").handle({"type":"EmailSent", "orderId":"1"})
    publish.assert_not_called()
