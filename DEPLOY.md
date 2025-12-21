# Инструкция по деплою

## Render (Рекомендуется)

### Быстрый деплой через Blueprint

1. Зайдите на https://render.com
2. Нажмите "New +" → "Blueprint"
3. Подключите ваш GitHub репозиторий
4. Render автоматически создаст все сервисы по `render.yaml`

### Ручной деплой

1. **Создайте PostgreSQL базу данных:**
   - "New +" → "PostgreSQL"
   - Выберите Free план
   - Скопируйте Internal Database URL

2. **Создайте Web Service:**
   - "New +" → "Web Service"
   - Подключите репозиторий
   - Настройки:
     - Environment: Docker
     - Dockerfile Path: `backend/Dockerfile`
   - Переменные окружения:
     - `DATABASE_URL` = Internal Database URL (замените `postgresql://` на `postgresql+psycopg2://`)
     - `FRONTEND_ORIGIN` = `*`
     - `LOG_LEVEL` = `INFO`

3. **Деплой:**
   - Render автоматически соберет и задеплоит
   - URL будет: `https://your-app-name.onrender.com`

Подробнее: см. `QUICK_DEPLOY.md`

## Fly.io

1. **Установите Fly CLI:**
   ```bash
   powershell -Command "iwr https://fly.io/install.ps1 -useb | iex"
   ```

2. **Войдите:**
   ```bash
   fly auth login
   ```

3. **Создайте PostgreSQL:**
   ```bash
   fly postgres create --name hackathon-db --region ams
   ```

4. **Создайте приложение:**
   ```bash
   fly launch --name hackathon-api --region ams
   ```

5. **Настройте переменные:**
   ```bash
   fly secrets set DATABASE_URL="<ваш DATABASE_URL>"
   fly secrets set FRONTEND_ORIGIN="*"
   fly secrets set LOG_LEVEL="INFO"
   ```

6. **Деплой:**
   ```bash
   fly deploy
   ```

## После деплоя

1. Проверьте работу API: `https://your-app-url/docs`
2. Обновите URL в Postman коллекции
3. Настройте CORS для production (замените `*` на конкретный домен)
