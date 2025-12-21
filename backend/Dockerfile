FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y build-essential libpq-dev && rm -rf /var/lib/apt/lists/*

# Копируем requirements и устанавливаем зависимости
COPY backend/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Копируем содержимое backend в рабочую директорию /app
COPY backend/ .

ENV PYTHONPATH=/app
ENV PORT=8000

# Запускаем приложение через Python скрипт с ожиданием готовности БД
CMD ["python3", "startup.py"]

