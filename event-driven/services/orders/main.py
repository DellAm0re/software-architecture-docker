from uuid import uuid4
from threading import Lock
from flask import Flask, jsonify, request
from events import publish, timestamp

app = Flask(__name__)
orders = {}
lock = Lock()


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.post("/orders")
def create_order():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or any(type(data.get(k)) is not int or data[k] <= 0
                                         for k in ("userId", "itemId", "qty")):
        return jsonify(error="Positive integers required"), 400
    order_id = str(uuid4())
    event = {"orderId": order_id, **{k: data[k] for k in ("userId", "itemId", "qty")}, "ts": timestamp()}
    try:
        with lock:
            publish("OrderCreated", event)
            orders[order_id] = event
    except RuntimeError as error:
        return jsonify(error=str(error)), 503
    return jsonify(id=order_id), 201


@app.post("/orders/<order_id>/replay")
def replay(order_id):
    with lock:
        if order_id not in orders:
            return jsonify(error="Order not found"), 404
        try:
            publish("OrderCreated", orders[order_id])
        except RuntimeError as error:
            return jsonify(error=str(error)), 503
    return jsonify(id=order_id), 202


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
