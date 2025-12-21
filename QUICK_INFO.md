# Быстрая информация для подключения к API

## URL API

```
https://hackathon-api.onrender.com
```

## Основные эндпоинты

### 1. Проверка работы
```
GET https://hackathon-api.onrender.com/
```

### 2. Создать заявку
```
POST https://hackathon-api.onrender.com/api/v1/requests
Content-Type: application/json

{
  "full_name": "Иванов Иван Иванович",
  "email": "ivanov@example.com",
  "phone": "+7 (999) 111-22-33"
}
```

### 3. Swagger документация
```
https://hackathon-api.onrender.com/docs
```

## Пример JavaScript

```javascript
fetch('https://hackathon-api.onrender.com/api/v1/requests', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    full_name: 'Иванов Иван Иванович',
    email: 'ivanov@example.com',
    phone: '+7 (999) 111-22-33'
  })
})
  .then(r => r.json())
  .then(console.log);
```

## Важно

⚠️ **Первый запрос может занимать 30-60 секунд** (сервис "просыпается")

Полная документация: см. `FOR_DEVELOPER.md` или `API.md`

