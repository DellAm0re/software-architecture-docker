from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify(status="ok")


from itertools import count
from threading import Lock

orders = {}
ids = count(1)
lock = Lock()


@app.post("/orders")
def create_order():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or any(type(data.get(k)) is not int or data[k] <= 0
                                         for k in ("userId", "itemId", "qty")):
        return jsonify(error="Positive integers required"), 400
    with lock:
        order_id = next(ids)
        orders[order_id] = {"id": order_id, **{k: data[k] for k in ("userId", "itemId", "qty")}}
    return jsonify(id=order_id), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
