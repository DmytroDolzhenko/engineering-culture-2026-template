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

## Де логи

Під час локального запуску JSON-логи виводяться в термінал,
у якому працює `make run`.

Для запису логів у файл:

```bash
make run > service.log 2>&1
```

Для перегляду останніх рядків:

```bash
tail -n 50 service.log
```

Метрики поточного процесу доступні через:

```bash
curl http://127.0.0.1:8000/metrics
```

Для перегляду логів контейнера:

```bash
docker ps
```

```bash
docker logs --tail 100 CONTAINER_ID
```

Лічильники метрик зберігаються в пам’яті та обнуляються після
перезапуску процесу.

## Як відкотити реліз

Порядок відкату описано в [rollback.md](rollback.md).

Завантажте попередній образ:

```bash
docker pull ghcr.io/dmytrodolzhenko/engineering-culture-2026-template:v0.1.0
```