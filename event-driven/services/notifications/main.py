from consumer import consume
from events import publish, timestamp

processed = set()


def notify(event):
    if event.get("type") != "PaymentCaptured" or event["orderId"] in processed:
        return
    order_id = event["orderId"]
    recipient = "customer@example.com"
    print(f"Email notification for {order_id} to {recipient}", flush=True)
    publish("EmailSent", {"orderId": order_id, "to": recipient, "ts": timestamp()})
    processed.add(order_id)


if __name__ == "__main__":
    consume("notifications", notify)
