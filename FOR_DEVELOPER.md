# Инструкция для разработчика

## URL API

```
https://hackathon-api.onrender.com
```

## Быстрый старт

### 1. Проверка работы API

```bash
curl https://hackathon-api.onrender.com/
```

### 2. Swagger документация (интерактивное тестирование)

Откройте в браузере:
```
https://hackathon-api.onrender.com/docs
```

### 3. Создать заявку

```bash
curl -X POST https://hackathon-api.onrender.com/api/v1/requests \
  -H "Content-Type: application/json" \
  -d '{
    "full_name": "Иванов Иван Иванович",
    "email": "ivanov@example.com",
    "phone": "+7 (999) 111-22-33"
  }'
```

## API Эндпоинты

### POST /api/v1/requests - Создать заявку

**Обязательные поля:**
- `full_name` (string, 3-100 символов)
- `email` (string, валидный email)
- `phone` (string, 7-32 символа, формат: +0-9 ()-)

**Необязательные поля:**
- `company` (string, до 150 символов)
- `comment` (string, до 1000 символов)

**Пример запроса:**
```json
{
  "full_name": "Иванов Иван Иванович",
  "email": "ivanov@example.com",
  "phone": "+7 (999) 111-22-33",
  "company": "ООО Ромашка",
  "comment": "Описание проекта"
}
```

**Пример ответа (201 Created):**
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

## Примеры кода

### JavaScript/TypeScript

```javascript
const API_URL = 'https://hackathon-api.onrender.com';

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

API_URL = 'https://hackathon-api.onrender.com'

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

## Дополнительная информация

- **Полная документация**: см. файл `API.md`
- **Подробная инструкция**: см. файл `API_CONNECTION.md`
- **Swagger UI**: `https://hackathon-api.onrender.com/docs`
- **OpenAPI схема**: `https://hackathon-api.onrender.com/openapi.json`

## Важно

- API не требует авторизации
- CORS настроен для всех источников (`*`)
- Все данные валидируются на сервере
- Ошибки валидации возвращают код 422 с описанием

