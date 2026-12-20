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

## Сервіс віддає 500

Як перевірити, скільки відповідей `500` і коли вони почалися:

```bash
grep -c '"status": 500' incident.log
grep '"status": 500' incident.log | head -1
```

Що зробити першим (перевірити живість і відкотити проблемний коміт окремою гілкою та PR):

```bash
python3 tools/healthcheck.py [http://127.0.0.1:8000](http://127.0.0.1:8000)
git log --oneline -5 main
git revert --no-edit <хеш_коміту>
```

Після злиття відновлення оновіть `main`, перезапустіть `make run` (без перенаправлення в `incident.log`, щоб зберегти лог для постмортему) і переконайтесь, що `python3 tools/load.py --seconds 120` не повертає `500`.