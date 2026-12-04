# Car Catalog — Каталог Автомобильного Салона

> **Автоматически сгенерировано:** 04.12.2026 10:54
> **Строк кода:** 2372 | **Тестовых файлов:** 6 | **Docker-файлов:** 0

## Описание

Десктопное приложение для управления каталогом автомобилей автосалона. Реализовано на Python с использованием **FastAPI** (backend) и **CustomTkinter** (frontend).

### Ключевые возможности

- Полный CRUD для автомобилей (создание, чтение, обновление, удаление)
- Валидация VIN-кода (регулярные выражения)
- Калькулятор скидок (паттерн Strategy)
- Экспорт каталога в JSON, XML, Binary
- Двухъязычный интерфейс (RU/EN)
- Смена статуса автомобиля (В наличии / Продано)
- Docker-контейнеризация backend
- Логирование действий
- Unit-тестирование (pytest)

## Технологии

| Компонент | Технологии |
|-----------|------------|
| **Backend** | Python 3.14, FastAPI, SQLAlchemy, SQLite, Uvicorn |
| **Frontend** | Python 3.12, CustomTkinter, Tkinter, Requests, Pillow |
| **Тестирование** | pytest, FastAPI TestClient |
| **Контейнеризация** | Docker, Docker Compose |
| **Сериализация** | JSON, XML, Pickle |
| **Локализация** | Собственная i18n-система (RU/EN) |

## Структура проекта

```
├── backend
│   ├── app
│   │   ├── logs
│   │   │   └── app.log
│   │   ├── models
│   │   │   ├── __init__.py
│   │   │   ├── client.py
│   │   │   ├── sale.py
│   │   │   └── vehicle.py
│   │   ├── routers
│   │   │   ├── __init__.py
│   │   │   ├── clients.py
│   │   │   ├── sales.py
│   │   │   └── vehicles.py
│   │   ├── schemas
│   │   │   ├── __init__.py
│   │   │   ├── client.py
│   │   │   ├── sale.py
│   │   │   └── vehicle.py
│   │   ├── services
│   │   │   └── serializer.py
│   │   ├── utils
│   │   │   ├── __init__.py
│   │   │   ├── i18n.py
│   │   │   └── validator.py
│   │   ├── database.py
│   │   ├── main.py
│   │   └── test_data.py
│   ├── logs
│   ├── tests
│   │   ├── __init__.py
│   │   ├── test_api.py
│   │   ├── test_i18n.py
│   │   ├── test_models.py
│   │   ├── test_serializer.py
│   │   └── test_validator.py
│   ├── Dockerfile
│   ├── Dockerfile.dev
│   ├── cars.db
│   ├── generate_readme.py
│   └── requirements.txt
├── frontend
│   ├── assets
│   │   └── logo.png
│   ├── api_client.py
│   └── main.py
├── README.md
├── docker-compose.yml
└── requirements.txt
```

## Установка и запуск

### Локальный запуск

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

**Frontend:**
```bash
cd frontend
python -m venv venv
source venv/bin/activate
pip install customtkinter requests Pillow
python main.py
```

### Docker

```bash
docker-compose up -d
```

Swagger API: http://localhost:8000/docs

## Тестирование

```bash
cd backend
pytest tests/ -v
```

### Покрытие тестами

- **Валидация VIN** (регулярные выражения)
- **Модели автомобилей** (наследование, паттерн Strategy)
- **API эндпоинты** (CRUD операции)
- **Сериализация** (JSON, XML, Binary)
- **Локализация** (RU/EN)

## API Endpoints

| Метод | Endpoint | Описание |
|-------|----------|----------|
| GET | `/api/vehicles/` | Получить список автомобилей |
| POST | `/api/vehicles/` | Создать автомобиль |
| GET | `/api/vehicles/{id}` | Получить автомобиль по ID |
| PUT | `/api/vehicles/{id}` | Обновить автомобиль |
| DELETE | `/api/vehicles/{id}` | Удалить автомобиль |
| PATCH | `/api/vehicles/{id}/status` | Сменить статус |
| POST | `/api/vehicles/{id}/calculate-discount` | Рассчитать скидку |
| GET | `/api/vehicles/export/json` | Экспорт в JSON |
| GET | `/api/vehicles/export/xml` | Экспорт в XML |
| GET | `/api/vehicles/export/binary` | Экспорт в Binary |

## Реализованные требования задания

1. **Git** — репозиторий с ветками main/develop
2. **ООП и паттерны** — наследование Vehicle→Sedan/SUV/Truck, паттерн Strategy для скидок
3. **Документация** — Swagger/OpenAPI
4. **Ресурсы** — логотип, иконки
5. **Пользовательская библиотека** — `utils/validator.py`
6. **Журналирование** — `app/logs/app.log`
7. **Сериализация** — JSON, XML, Binary
8. **Локализация** — RU/EN
9. **Регулярные выражения** — валидация VIN, телефона, email
10. **Docker** — контейнеризация backend

## Автор

**Рубченя Арина Сергеевна**
Группа: 10701124
Университет: БНТУ, ФИТР, ПИИТ
Год: 2025

## Лицензия

MIT License
