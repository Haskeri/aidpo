# Лабораторная работа №1: Продажа ПК (Django + DRF)

## 1. Установка зависимостей
```bash
python3 -m pip install --user -r requirements.txt
```

## 2. Миграции
```bash
python3 manage.py makemigrations
python3 manage.py migrate
```

## 3. Создание администратора
Интерактивно:
```bash
python3 manage.py createsuperuser
```

Или неинтерактивно:
```bash
DJANGO_SUPERUSER_USERNAME=admin \
DJANGO_SUPERUSER_PASSWORD=admin12345 \
DJANGO_SUPERUSER_EMAIL=admin@example.com \
python3 manage.py createsuperuser --noinput
```

## 4. Наполнение БД тестовыми данными
```bash
python3 manage.py seed_pc_sales --count 30
```

## 5. Запуск сервера
```bash
python3 manage.py runserver
```

## 6. API (CRUD + List)
- `GET /api/pc-sales/`
- `POST /api/pc-sales/`
- `GET /api/pc-sales/{id}/`
- `PUT /api/pc-sales/{id}/`
- `PATCH /api/pc-sales/{id}/`
- `DELETE /api/pc-sales/{id}/`

## 7. Пример запроса
```bash
curl -X GET http://127.0.0.1:8000/api/pc-sales/
```

## 8. PostgreSQL
По умолчанию используется SQLite.  
Чтобы переключиться на PostgreSQL, задайте переменные окружения из `.env.example`, например:
```bash
export DB_ENGINE=postgres
export POSTGRES_DB=lab1_db
export POSTGRES_USER=lab1_user
export POSTGRES_PASSWORD=lab1_password
export POSTGRES_HOST=127.0.0.1
export POSTGRES_PORT=5432
```
