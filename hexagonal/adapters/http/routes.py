from dataclasses import asdict
from flask import Flask, jsonify, request
from core.order import ValidationError


def create_app(create_order, get_order):
    app = Flask(__name__)

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    @app.post("/orders")
    def create():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify(error="JSON object required"), 400
        try:
            order_id = create_order.execute(data.get("sku"), data.get("qty"))
        except ValidationError as error:
            return jsonify(error=str(error)), 400
        return jsonify(id=order_id), 201

    @app.get("/orders/<order_id>")
    def get(order_id):
        order = get_order.execute(order_id)
        if order is None:
            return jsonify(error="Order not found"), 404
        return jsonify(asdict(order))

    return app
