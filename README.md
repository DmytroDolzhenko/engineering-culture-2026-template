[![CI](https://github.com/DmytroDolzhenko/engineering-culture-2026-template/actions/workflows/ci.yml/badge.svg)](https://github.com/DmytroDolzhenko/engineering-culture-2026-template/actions/workflows/ci.yml)

# Бюро знахідок

## Призначення

«Бюро знахідок» — вебсервіс для обліку знайдених речей. Через API можна створити оголошення з назвою, описом і статусом. Сервіс підтримує перегляд записів, пошук за назвою, фільтрацію за статусом і сортування за датою створення. Стан сервісу можна перевірити через ендпойнт `/health`.

## Вимоги

- Python 3.12.
- Git.
- Make.
- Docker для збирання та запуску контейнера.

## Запуск

Клонуйте репозиторій.

```bash
git clone https://github.com/DmytroDolzhenko/engineering-culture-2026-template.git
cd engineering-culture-2026-template
```

Підготуйте конфігурацію та встановіть залежності.

```bash
cp .env.example .env
make install
```

Запустіть сервіс.

```bash
APP_ENV=local make run
```

В іншому терміналі перевірте стан сервісу.

```bash
curl http://127.0.0.1:8000/health
```

Очікувана відповідь містить `"status":"ok"` та версію сервісу.

Інтерактивна документація API доступна за адресою `http://127.0.0.1:8000/docs`.

### Запуск контейнера

Опублікований образ можна запустити командою.

```bash
docker run --rm -p 8000:8000 ghcr.io/dmytrodolzhenko/engineering-culture-2026-template:v0.1.0
```

## Конфігурація

Локальна конфігурація зберігається у `.env`. Приклад змінних міститься в `.env.example`.

| Змінна | Призначення | Типове значення |
| --- | --- | --- |
| `APP_NAME` | Назва сервісу | `Starter Service` |
| `APP_ENV` | Назва оточення | Потрібно задати |
| `APP_HOST` | Адреса сервера | `127.0.0.1` |
| `APP_PORT` | Порт сервера | `8000` |
| `APP_LOG_LEVEL` | Рівень журналювання | `info` |
| `APP_RELOAD` | Перезавантаження сервісу | `0` |

## Тести

Запустіть тести та перевірку форматування.

```bash
make test
make lint
```

Успішний запуск pytest завершується повідомленням `passed`. Перевірка форматування завершується без повідомлень про помилки.

## Документація

- [Документи проєкту](docs/)
- [Сайт документації](https://dmytrodolzhenko.github.io/engineering-culture-2026-template/)
- [Порядок відкату](docs/rollback.md)
- [Робоча угода](CONTRIBUTING.md)