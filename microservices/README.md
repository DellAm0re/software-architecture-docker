# Microservices + API Gateway

Catalog, Users і Orders працюють окремими контейнерами в мережі ms-net. NGINX є єдиною зовнішньою точкою входу. Сервіси не викликають один одного. Дані зберігаються в пам'яті; перезапуск очищає замовлення.

| Зовнішній маршрут | Внутрішній маршрут |
|---|---|
| GET /catalog/items | catalog:5000/items |
| GET /users/1 | users:5000/users/1 |
| POST /orders | orders:5000/orders |

OpenAPI-специфікації розташовані в services/*/openapi.yaml. Compose очікує готовності сервісів, а NGINX задає тайм-аути й політику повторних спроб для помилок upstream. Оскільки кожний сервіс має один екземпляр, резервного upstream немає; повтори клієнтського GET реалізовані в E2E-тесті. POST не повторюється автоматично після відправлення запиту.

## Запуск і перевірка

```bash
docker compose up --build --wait
docker compose ps
python tests/e2e.py
docker compose down
```
