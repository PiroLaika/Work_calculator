FROM python:3.12.6-slim AS builder

WORKDIR /app
COPY requirements.txt .
RUN pip install --target=/app/dependencies -r requirements.txt


FROM python:3.12.6-slim

WORKDIR /app
COPY --from=builder /app/dependencies /app/dependencies
COPY . .

ENV PYTHONPATH=/app:/app/dependencies

CMD ["python", "src/main.py"]