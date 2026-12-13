# Event-Driven Architecture

Orders приймає HTTP-запити й публікує OrderCreated. Billing споживає цю подію і публікує PaymentCaptured. Notifications реєструє надсилання повідомлення в журналі та публікує EmailSent. Усі події передаються через Kafka topic orders.events. Окремі consumer groups забезпечують незалежне споживання подій. Kafka працює з ZooKeeper; topic-init створює топік перед запуском сервісів.

JSON Schema подій розташовані в schemas/. Поле type визначає тип події. Для навчального прикладу вартість одиниці товару становить 100 умовних одиниць, email є тестовим. Реальна оплата й надсилання листів не виконуються.

Billing зберігає оброблені orderId в множині й ігнорує повторний OrderCreated. Ідемпотентність діє протягом роботи процесу; після перезапуску множина очищається. POST /orders/{id}/replay повторно публікує початкову подію для перевірки дублювання.

## Запуск і перевірка

```bash
docker compose up --build --wait
docker compose ps -a
python tests/smoke.py
docker compose logs billing notifications
python -m pytest -q
docker compose down
```
