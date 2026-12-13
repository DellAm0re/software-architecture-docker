import os
from app.application.use_cases import CreateProduct, ListProducts
from app.infrastructure.postgres import PostgresProductRepository
from app.presentation.http import create_app


if __name__ == "__main__":
    repository = PostgresProductRepository()
    repository.migrate()
    app = create_app(CreateProduct(repository), ListProducts(repository))
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
