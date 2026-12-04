# syntax=docker/dockerfile:1
FROM python:3.12-slim

LABEL maintainer="Rubchenya Arina Sergeevna"
LABEL description="Car Catalog Backend API"
LABEL version="1.0.0"

WORKDIR /app

# Увеличиваем таймаут pip и количество попыток
ENV PIP_DEFAULT_TIMEOUT=1000 \
    PIP_RETRIES=5

COPY requirements.txt .

# Используем официальный PyPI вместо зеркала Tsinghua
RUN pip install --no-cache-dir -i https://pypi.org/simple -r requirements.txt

COPY . .

RUN mkdir -p app/logs

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
