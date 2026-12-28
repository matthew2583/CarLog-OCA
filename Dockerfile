FROM python:3.14-alpine AS builder

WORKDIR /srv

ENV POETRY_VIRTUALENVS_IN_PROJECT=1 \
    POETRY_NO_INTERACTION=1

RUN pip install --no-cache-dir poetry==2.4.3

COPY pyproject.toml poetry.lock ./

RUN poetry install --only main --no-root \
    && pip --python /srv/.venv/bin/python install --no-cache-dir psycopg-binary==3.3.6

FROM python:3.14-alpine

LABEL maintainer="Орлов Матвей <matthew123return@gmail.com>"

ENV ENVIRONMENT=stage \
    PATH="/srv/.venv/bin:$PATH" \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /srv

RUN addgroup -S -g 10001 appgroup \
    && adduser -S -u 10001 -G appgroup appuser

COPY --from=builder /srv/.venv /srv/.venv
COPY --chown=10001:10001 . .

USER 10001

CMD ["sh", "-c", "alembic upgrade head && exec uvicorn main:app --host 0.0.0.0 --port 8000"]
