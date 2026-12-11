# Пайплайн

## Дефект 1. Job lint не завантажував код репозиторію

Що було не так: у job `lint` не було кроку `actions/checkout`, хоча його кроки мають виконуватися з файлами репозиторію.

Як побачив: порівняв кроки job `lint` із jobs `test` і `build`: у них checkout був, а в `lint` — ні.

Як полагодив: додав у job `lint` крок `actions/checkout@v7`.

## Дефект 2. У jobs lint і test не встановлювалися залежності

Що було не так: jobs `lint` і `test` запускали `make lint` та `make test`, але перед цим не створювали середовище `.venv` і не встановлювали залежності.

Як побачив: у конфігурації тільки job `build` запускав `make install`, тоді як команди Makefile використовують Python із `.venv`.

Як полагодив: додав `make install` перед перевірками в jobs `lint` і `test`.

## Дефект 3. Помилки тестів не робили job test невдалим

Що було не так: крок `Тести` в job `test` мав параметр `continue-on-error: true`, який дозволяв job завершитися успішно після помилки тестів.

Як побачив: у конфігурації кроку тестів був `continue-on-error: true`; під час навмисно зламаного тесту ця опція дозволяла помилці не провалити job.

Як полагодив: прибрав `continue-on-error`, щоб невдалі тести робили job `test` червоним.

Посилання на commit: https://github.com/DmytroDolzhenko/engineering-culture-2026-template/pull/19/changes/62af19f20e1b6d335b34c4bcd80fbb76fb627720