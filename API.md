# API Документация

## Базовый URL

```
https://your-app-name.onrender.com
```

## Эндпоинты

### 1. Проверка работы API

**GET** `/`

**Ответ:**
```json
{
  "message": "Hackathon API is running",
  "docs": "/docs",
  "openapi": "/openapi.json",
  "api": "/api/v1"
}
```

---

### 2. Health Check

**GET** `/health`

**Ответ:**
```json
{
  "status": "ok",
  "service": "hackathon-api"
}
```

---

### 3. Информация об API

**GET** `/api/v1`

**Ответ:**
```json
{
  "version": "v1",
  "endpoints": {
    "create_request": "POST /api/v1/requests"
  }
}
```

---

### 4. Создать заявку

**POST** `/api/v1/requests`

**Headers:**
```
Content-Type: application/json
```

**Тело запроса:**
```json
{
  "full_name": "Иванов Иван Иванович",
  "email": "ivanov@example.com",
  "phone": "+7 (999) 111-22-33",
  "company": "ООО Ромашка",
  "comment": "Описание проекта"
}
```

**Поля:**
- `full_name` (обязательное) - ФИО, 3-100 символов
- `email` (обязательное) - Email адрес
- `phone` (обязательное) - Телефон, 7-32 символа, формат: +0-9 ()-
- `company` (необязательное) - Компания, до 150 символов
- `comment` (необязательное) - Комментарий, до 1000 символов

**Ответ (201 Created):**
```json
{
  "id": 1,
  "full_name": "Иванов Иван Иванович",
  "email": "ivanov@example.com",
  "phone": "+7 (999) 111-22-33",
  "company": "ООО Ромашка",
  "comment": "Описание проекта",
  "created_at": "2025-12-21T19:00:00Z"
}
```

**Ошибки:**
- `400 Bad Request` - Неверный формат данных
- `422 Unprocessable Entity` - Ошибка валидации
- `500 Internal Server Error` - Ошибка сервера

---

## Swagger Документация

Интерактивная документация доступна по адресу:
```
https://your-app-name.onrender.com/docs
```

OpenAPI схема:
```
https://your-app-name.onrender.com/openapi.json
```

## Примеры использования

### cURL

```bash
curl -X POST https://your-app-name.onrender.com/api/v1/requests \
  -H "Content-Type: application/json" \
  -d '{
    "full_name": "Иванов Иван Иванович",
    "email": "ivanov@example.com",
    "phone": "+7 (999) 111-22-33"
  }'
```

### JavaScript (fetch)

```javascript
fetch('https://your-app-name.onrender.com/api/v1/requests', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    full_name: 'Иванов Иван Иванович',
    email: 'ivanov@example.com',
    phone: '+7 (999) 111-22-33',
    company: 'ООО Ромашка',
    comment: 'Описание проекта'
  })
})
  .then(response => response.json())
  .then(data => console.log(data))
  .catch(error => console.error('Error:', error));
```

### Python (requests)

```python
import requests

url = 'https://your-app-name.onrender.com/api/v1/requests'
data = {
    'full_name': 'Иванов Иван Иванович',
    'email': 'ivanov@example.com',
    'phone': '+7 (999) 111-22-33',
    'company': 'ООО Ромашка',
    'comment': 'Описание проекта'
}

response = requests.post(url, json=data)
print(response.json())
```

