# Layered Monolith

REST API для збереження товарів у PostgreSQL. Presentation відповідає за HTTP, application — за сценарії використання, domain — за сутність і правила валідації, infrastructure — за SQL та міграції. Залежності збираються в app/main.py.

## Запуск і перевірка

```bash
docker compose up --build --wait
docker compose ps
docker compose exec api python -m pytest -q
python tests/smoke.py
docker compose down
```

| Метод | Маршрут | Результат |
|---|---|---|
| GET | /health | 200 |
| POST | /products | 201 або 400 |
| GET | /products | 200 |

POST приймає JSON з name і price. Ціна має бути більшою за нуль, довжина імені — від 1 до 100 символів. Міграція виконується при старті API. Дані зберігаються у volume db-data. Локальні тести: `python -m pytest -q` (залежності у requirements.txt).
