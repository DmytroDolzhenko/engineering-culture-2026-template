# Runbook

## Як запустити

```bash
make install
APP_ENV=local make run
```

## Як перевірити, що сервіс живий

```bash
curl -i http://127.0.0.1:8000/health
```

Очікувана відповідь — HTTP 200 і JSON зі статусом `ok`.

```bash
curl -i http://127.0.0.1:8000/items
```

Очікувана відповідь — HTTP 200 і JSON зі списком записів.

## Де логи

Для локального запуску перегляньте вивід термінала, у якому працює `make run`.

Для перегляду контейнерів:

```bash
docker ps
```

Для перегляду останніх записів журналу підставте ID потрібного контейнера:

```bash
docker logs --tail 100 CONTAINER_ID
```

## Як відкотити реліз

Порядок відкату описано в [rollback.md](rollback.md).

Завантажте попередній образ:

```bash
docker pull ghcr.io/dmytrodolzhenko/engineering-culture-2026-template:v0.1.0
```