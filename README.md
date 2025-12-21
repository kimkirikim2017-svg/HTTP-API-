# Hackathon API

Backend-сервис на FastAPI для приема и сохранения заявок пользователей.

## Возможности

- Прием заявок через REST API
- Валидация данных
- Сохранение в PostgreSQL
- Swagger документация
- Готов к деплою на Render/Fly.io

## Быстрый старт

### Локальный запуск с Docker

```bash
docker-compose up --build
```

API будет доступно по адресу: `http://localhost:8000`

### Документация API

- **Swagger UI**: `http://localhost:8000/docs`
- **Полная документация**: см. `API.md`
- **Инструкция по подключению**: см. `API_CONNECTION.md`

## API Эндпоинты

### Основные эндпоинты:

1. **GET** `/` - Проверка работы API
2. **GET** `/health` - Health check
3. **GET** `/api/v1` - Информация об API
4. **POST** `/api/v1/requests` - Создать заявку

### Создание заявки

**POST** `/api/v1/requests`

```json
{
  "full_name": "Иванов Иван Иванович",
  "email": "ivanov@example.com",
  "phone": "+7 (999) 111-22-33",
  "company": "ООО Ромашка",
  "comment": "Описание проекта"
}
```

Подробнее: см. `API.md`

## Переменные окружения

- `DATABASE_URL` - строка подключения к PostgreSQL
- `FRONTEND_ORIGIN` - origin для CORS (по умолчанию `*`)
- `LOG_LEVEL` - уровень логирования (по умолчанию `INFO`)
- `PORT` - порт приложения (по умолчанию `8000`)

## Деплой

### Render (рекомендуется)

1. Подключите репозиторий к Render
2. Используйте Blueprint (`render.yaml`) для автоматического создания сервисов
3. Подробнее: см. `QUICK_DEPLOY.md` и `DEPLOY.md`

### Fly.io

См. `DEPLOY.md` для инструкций по деплою на Fly.io

## Тестирование

### Postman

Импортируйте `postman_collection.json` в Postman и обновите URL на ваш сервис.

### Swagger

Откройте `http://localhost:8000/docs` для интерактивного тестирования API.

## Документация

- `API.md` - Полная документация API
- `API_CONNECTION.md` - Инструкция по подключению для разработчиков
- `DEPLOY.md` - Инструкции по деплою
- `QUICK_DEPLOY.md` - Быстрый деплой на Render
