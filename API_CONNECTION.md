# Инструкция по подключению к API

## Базовый URL

```
https://your-app-name.onrender.com
```

Замените `your-app-name` на реальное имя вашего сервиса в Render.

## Основные эндпоинты

### 1. Проверка работы API
```
GET https://your-app-name.onrender.com/
```

### 2. Health Check
```
GET https://your-app-name.onrender.com/health
```

### 3. Создать заявку
```
POST https://your-app-name.onrender.com/api/v1/requests
Content-Type: application/json

{
  "full_name": "Иванов Иван Иванович",
  "email": "ivanov@example.com",
  "phone": "+7 (999) 111-22-33",
  "company": "ООО Ромашка",
  "comment": "Описание проекта"
}
```

## Swagger Документация

Интерактивная документация с возможностью тестирования:
```
https://your-app-name.onrender.com/docs
```

## Использование Postman

1. Импортируйте файл `postman_collection.json` в Postman
2. Обновите переменную `base_url` на ваш URL
3. Запустите запрос "Создать заявку"

## Использование в коде

### JavaScript/TypeScript

```javascript
const API_URL = 'https://your-app-name.onrender.com';

async function createRequest(data) {
  const response = await fetch(`${API_URL}/api/v1/requests`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(data)
  });
  
  if (!response.ok) {
    throw new Error(`HTTP error! status: ${response.status}`);
  }
  
  return await response.json();
}

// Использование
createRequest({
  full_name: 'Иванов Иван Иванович',
  email: 'ivanov@example.com',
  phone: '+7 (999) 111-22-33'
})
  .then(result => console.log('Success:', result))
  .catch(error => console.error('Error:', error));
```

### Python

```python
import requests

API_URL = 'https://your-app-name.onrender.com'

def create_request(data):
    response = requests.post(
        f'{API_URL}/api/v1/requests',
        json=data
    )
    response.raise_for_status()
    return response.json()

# Использование
result = create_request({
    'full_name': 'Иванов Иван Иванович',
    'email': 'ivanov@example.com',
    'phone': '+7 (999) 111-22-33'
})
print(result)
```

## Формат данных

### Обязательные поля:
- `full_name` - ФИО (3-100 символов)
- `email` - Email адрес
- `phone` - Телефон (7-32 символа, формат: +0-9 ()-)

### Необязательные поля:
- `company` - Компания (до 150 символов)
- `comment` - Комментарий (до 1000 символов)

## Ответы API

### Успешное создание (201)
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

### Ошибка валидации (422)
```json
{
  "detail": [
    {
      "loc": ["body", "email"],
      "msg": "value is not a valid email address",
      "type": "value_error.email"
    }
  ]
}
```

## CORS

API настроен для работы с любыми источниками. Если нужно ограничить доступ, установите переменную окружения `FRONTEND_ORIGIN` с конкретным доменом.
