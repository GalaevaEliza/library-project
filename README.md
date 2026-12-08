# Библиотека книг — DevSecOps Final Project

## Описание
Веб-приложение для управления каталогом книг. Состоит из двух сервисов:
- **books-service**: FastAPI-приложение на Python, предоставляет REST API для работы с книгами.
- **postgres**: База данных PostgreSQL 16, хранит информацию о книгах.

## Инструменты
- Docker Desktop
- Docker Compose v2
- Python 3.10 + FastAPI + Uvicorn
- PostgreSQL 16
- Git

## Запуск проекта
```bash
git clone https://github.com/GalaevaEliza/library-project.git
cd library-project
docker compose up -d