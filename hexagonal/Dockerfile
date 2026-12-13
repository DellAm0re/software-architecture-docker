 FROM python:3.12-slim AS builder
 WORKDIR /build
 COPY requirements.txt .
 RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

 FROM python:3.12-slim
 ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
 COPY --from=builder /install /usr/local
 RUN groupadd -r app && useradd -r -g app app && mkdir -p /data && chown app:app /data
 WORKDIR /app
 COPY --chown=app:app . .
 USER app
 EXPOSE 8081
CMD ["python", "-m", "config.main"]
