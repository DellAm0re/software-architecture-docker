class Billing:
    def __init__(self, publish, timestamp):
        self.processed = set()
        self.publish = publish
        self.timestamp = timestamp

    def handle(self, event):
        if event.get("type") != "OrderCreated":
            return
        order_id = event["orderId"]
        if order_id in self.processed:
            print("Duplicate ignored:", order_id, flush=True)
            return
        self.publish("PaymentCaptured", {"orderId": order_id, "amount": event["qty"] * 100, "ts": self.timestamp()})
        self.processed.add(order_id)
