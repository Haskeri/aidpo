# Краткий конспект по Lab1 (Django + DRF)

## Трехуровневая архитектура
- Клиент: браузер, Postman, мобильное приложение. Отправляет HTTP-запросы к API.
- Сервер приложений: Django/DRF. Принимает запросы, выполняет бизнес-логику, возвращает JSON.
- База данных: PostgreSQL (или SQLite для локальной разработки). Хранит данные.

## Структура Django-проекта
- `manage.py`: точка запуска команд управления (`runserver`, `migrate`, `createsuperuser`).
- `lab1/settings.py`: конфигурация проекта (приложения, БД, timezone, middleware).
- `lab1/urls.py`: корневой роутинг.
- `mainapp/models.py`: описание таблиц/сущностей через классы `Model`.
- `mainapp/serializers.py`: преобразование Model <-> JSON.
- `mainapp/views.py`: обработчики запросов (`ModelViewSet` для CRUD+List).
- `mainapp/urls.py`: роуты API через `DefaultRouter`.
- `mainapp/admin.py`: настройка админ-панели.
- `mainapp/management/commands/seed_pc_sales.py`: генерация тестовых данных.

## CRUD + List в DRF
- `GET /api/pc-sales/` — List (список продаж).
- `POST /api/pc-sales/` — Create (создание продажи).
- `GET /api/pc-sales/{id}/` — Read (детальная запись).
- `PUT/PATCH /api/pc-sales/{id}/` — Update (обновление).
- `DELETE /api/pc-sales/{id}/` — Delete (удаление).
