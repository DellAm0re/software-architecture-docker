# Архітектура та проєктування програмного забезпечення

Практичні реалізації чотирьох архітектурних підходів на Python і Docker.

| Проєкт | Архітектура | Порт |
|---|---|---|
| [monolith](monolith/) | Layered Monolith | 8080 |
| [hexagonal](hexagonal/) | Ports & Adapters | 8081 |
| [microservices](microservices/) | Microservices + API Gateway | 8080 |
| [event-driven](event-driven/) | Event-Driven (Kafka) | 5002 |

Кожен проєкт має власну конфігурацію Docker Compose. Monolith і Microservices використовують однаковий зовнішній порт, тому запускаються окремо. Команди запуску та перевірки наведено в README відповідних проєктів.
