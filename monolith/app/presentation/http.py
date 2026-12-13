from flask import Flask, jsonify, request
from app.application.use_cases import CreateProduct, CreateProductDTO, ListProducts
from app.domain.product import ValidationError


def create_app(create_product: CreateProduct, list_products: ListProducts):
    app = Flask(__name__)

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    @app.get("/products")
    def products():
        return jsonify([dict(id=p.id, name=p.name, price=float(p.price))
                        for p in list_products.execute()])

    @app.post("/products")
    def create():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify(error="JSON object required"), 400
        try:
            product_id = create_product.execute(CreateProductDTO(data.get("name"), data.get("price")))
        except ValidationError as error:
            return jsonify(error=str(error)), 400
        return jsonify(id=product_id), 201

    return app
