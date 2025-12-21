# Быстрый деплой на Render

## За 5 минут:

1. **Подготовьте репозиторий:**
   ```bash
   git add .
   git commit -m "Ready for deploy"
   git push
   ```

2. **Зарегистрируйтесь на Render:**
   - https://render.com
   - Войдите через GitHub

3. **Создайте Blueprint:**
   - Нажмите "New +" → "Blueprint"
   - Подключите ваш репозиторий
   - Render автоматически создаст все сервисы

4. **Готово!**
   - URL будет: `https://your-app-name.onrender.com`
   - Swagger: `https://your-app-name.onrender.com/docs`

## Альтернатива: Ручной деплой

1. **Создайте PostgreSQL:**
   - "New +" → "PostgreSQL" → Free план
   - Скопируйте Internal Database URL

2. **Создайте Web Service:**
   - "New +" → "Web Service"
   - Подключите репозиторий
   - Environment: Docker
   - Dockerfile Path: `backend/Dockerfile`

3. **Переменные окружения:**
   - `DATABASE_URL` = Internal Database URL (с `postgresql+psycopg2://`)
   - `FRONTEND_ORIGIN` = `*`
   - `LOG_LEVEL` = `INFO`

4. **Деплой:**
   - Render автоматически задеплоит
   - Проверьте: `https://your-app-name.onrender.com/docs`
