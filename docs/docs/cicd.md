---
sidebar_position: 3
title: CI/CD пайплайн
---

# CI/CD пайплайн

Автоматизация построена на **GitHub Actions** и разделена на несколько workflow-файлов в `.github/workflows/`.

## Файлы пайплайна

- `ci.yml` — основной пайплайн (проверки, сборка, тесты, деплой, уведомления).
- `reusable-deploy.yml` — переиспользуемый шаблон деплоя-заглушки (`workflow_call`).
- `reusable-notify.yml` — переиспользуемый шаблон Telegram-уведомлений и сводки.
- `release.yml` — создание релизов и Release Notes по тегам `v*`.
- `docs.yml` — сборка Docusaurus и публикация на GitHub Pages.

## Этапы `ci.yml`

1. **changes** — определение изменённых файлов (`dorny/paths-filter@v3`).
2. **lint** — проверка кода `ruff` с аннотациями в Pull Request.
3. **sast** — статический анализ безопасности CodeQL (Python и JavaScript).
4. **secrets** — поиск утёкших секретов в истории Git через Gitleaks.
5. **build** — сборка Docker-образа и сохранение артефакта `carlog-image.tar`.
6. **verify** — загрузка артефакта и smoke-проверка импорта приложения.
7. **test** — unit-тесты `pytest` (на всех ветках, кроме `main`/`master`, и на PR).
8. **deploy-stub** — матричный деплой-заглушка на контуры `dev`, `test`, `prod`.
9. **deploy-vm** — реальный деплой на Ubuntu ВМ через self-hosted runner (только на `main`, не по расписанию и при `vars.ENABLE_DEPLOY != 'false'`).
10. **notify** — отправка Markdown-уведомления в Telegram (`appleboy/telegram-action@v1`) и вывод Summary.

## Релизы и документация

- При пуше тега вида `v1.0.0` workflow `release.yml` автоматически генерирует Release Notes по коммитам и создаёт релиз во вкладке **Releases**.
- При изменениях в `docs/` на ветке `main` workflow `docs.yml` собирает сайт на **Docusaurus** и публикует его на GitHub Pages.
