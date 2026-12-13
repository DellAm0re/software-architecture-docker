# Hexagonal Architecture (Ports & Adapters)

Ядро містить сутність Order, порт OrderRepository і сценарії CreateOrder та GetOrder. HTTP, PostgreSQL і CSV розташовані в адаптерах. Фабрика config/main.py вибирає реалізацію порту за REPO_ADAPTER. Дані PostgreSQL та CSV зберігаються в окремих volumes.

## Запуск і перевірка (PowerShell)

```powershell
$env:REPO_ADAPTER = "db"
docker compose up --build --wait
docker compose ps
docker compose exec api python -m pytest -q
python tests/smoke.py
$env:REPO_ADAPTER = "file"
docker compose up --wait --force-recreate api
docker compose ps
python tests/smoke.py
docker compose exec api cat /data/orders.csv
docker compose down
Remove-Item Env:REPO_ADAPTER
```

| Метод | Маршрут | Результат |
|---|---|---|
| POST | /orders | 201 або 400 |
| GET | /orders/{id} | 200 або 404 |

POST приймає sku та qty. Кількість — додатне ціле число. Формат CSV: id,sku,qty. Перемикання не переносить дані між сховищами, оскільки це незалежні реалізації порту.
