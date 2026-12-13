import os
from core.use_cases import CreateOrder, GetOrder
from adapters.http.routes import create_app


def build_repository():
    adapter = os.getenv("REPO_ADAPTER", "db")
    if adapter == "db":
        from adapters.db.postgres import PostgresOrderRepository
        repository = PostgresOrderRepository()
        repository.migrate()
        return repository
    if adapter == "file":
        from adapters.file.csv_repo import CsvOrderRepository
        return CsvOrderRepository(os.getenv("CSV_PATH", "/data/orders.csv"))
    raise ValueError("Unknown repository adapter")


if __name__ == "__main__":
    repo = build_repository()
    app = create_app(CreateOrder(repo), GetOrder(repo))
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8081")))
