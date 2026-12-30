---
slug: /
sidebar_position: 1
title: О проекте
---

# CarLog

**CarLog** — веб-приложение для учёта расходов на автомобиль. Пользователь регистрируется, добавляет свои машины и ведёт журнал обслуживания: ТО, ремонты, заправки, страховки, мойки и прочие расходы.

## Стек

| Компонент | Технология |
|---|---|
| Backend API | Python 3.14, FastAPI, Uvicorn |
| Auth-сервис | Python, FastAPI, PyJWT, PBKDF2-HMAC-SHA256 |
| Frontend | HTML, CSS, JavaScript |
| База данных | PostgreSQL, psycopg |
| Миграции | Alembic |
| Конфигурация | pydantic-settings |
| Зависимости | Poetry |
| Контейнеризация | Docker, Docker Compose |
| CI/CD | GitHub Actions |
| Документация | Docusaurus, GitHub Pages |

## Быстрый старт

```bash
docker compose up -d --build
```

После запуска приложение доступно на `http://127.0.0.1/` (порт `80` проброшен на `8000` внутри контейнера).
