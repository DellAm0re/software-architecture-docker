import json
import os
from datetime import datetime, timezone
from confluent_kafka import Producer

TOPIC = "orders.events"
BROKER = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "kafka:29092")
producer = Producer({"bootstrap.servers": BROKER, "enable.idempotence": True, "message.timeout.ms": 15000})


def timestamp():
    return datetime.now(timezone.utc).isoformat()


def publish(event_type, payload):
    errors = []
    def delivered(error, message):
        if error is not None:
            errors.append(str(error))
    producer.produce(TOPIC, key=str(payload["orderId"]), value=json.dumps({"type": event_type, **payload}), on_delivery=delivered)
    if producer.flush(20) or errors:
        raise RuntimeError("Kafka delivery failed: " + "; ".join(errors))
    print(event_type, json.dumps(payload), flush=True)
