import json
from confluent_kafka import Consumer
from events import BROKER, TOPIC, publish, timestamp


def consume(group, handle):
    consumer = Consumer({"bootstrap.servers": BROKER, "group.id": group,
                         "auto.offset.reset": "earliest", "enable.auto.commit": False})
    consumer.subscribe([TOPIC])
    try:
        while True:
            msg = consumer.poll(1.0)
            if msg is None:
                continue
            if msg.error():
                print(msg.error(), flush=True)
                continue
            handle(json.loads(msg.value()))
            consumer.commit(message=msg, asynchronous=False)
    finally:
        consumer.close()
