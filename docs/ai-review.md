# AI-рев'ю патча звітів (`src/app/reports.py`, `tests/test_reports.py`)

## Знахідка 1. Неіснуючий метод `csv.writer.write_row`

Що не так. `src/app/reports.py:31` викликає `writer.write_row(_as_row(item))`, але в об'єкті `csv.writer` зі стандартної бібліотеки Python цього методу немає — правильна назва `writerow`.

Чим загрожує. Щойно у сховищі є хоча б один запис, запит `GET /reports/export.csv` падає з `AttributeError: '_csv.writer' object has no attribute 'write_row'` і віддає HTTP 500 замість CSV.

Як перевірено. Після створення запису через `POST /items` і виклику `GET /reports/export.csv` сервіс повертає `500` з `AttributeError` у лозі; також це відтворює оновлений тест `test_export_csv_returns_created_item`.

## Знахідка 2. Path traversal через параметр `filename`

Що не так. `src/app/reports.py:65` підставляє необроблений query-параметр `filename` напряму в `os.path.join(EXPORT_DIR, filename)` без перевірки на `..`, роздільники шляхів чи абсолютний шлях.

Чим загрожує. Користувач може передати `?filename=../escape.csv` або абсолютний шлях (у Python `os.path.join("exports", "/tmp/x.csv")` повертає `"/tmp/x.csv"`) і створити або перезаписати файл за межами теки `exports/`.

Як перевірено. Виклик `GET /reports/export.csv?filename=../escape.csv` намагається записати файл на рівень вище `exports/`; оновлений тест `test_export_csv_blocks_path_traversal` ловить цю поведінку.

## Знахідка 3. Порожній (завжди зелений) тест експорту

Що не так. `tests/test_reports.py:18`–`23` викликає `storage.clear()`, не створює жодного запису і проходить циклом `for item in storage.list_all(): assert item.title in output`.

Чим загрожує. Цикл виконується нуль разів, тому тест лишається зеленим за будь-якої реалізації `build_csv` — навіть якщо експорт повністю зламаний, як у знахідці 1.

Як перевірено. Початковий `make test` був зеленим, хоча `build_csv` із хоча б одним записом падав із `AttributeError`.

## Знахідка 4. Зайва абстракція для одного формату

Що не так. `src/app/reports.py:35`–`52` вводить абстрактний клас `ReportFormatter`, клас `CsvReportFormatter` і фабрику `ReportFormatterFactory` з реєстром для єдиного формату `"csv"`.

Чим загрожує. 18 зайвих рядків шаблону ускладнюють читання та підтримку модуля й додають непотрібні шари непрямих викликів там, де достатньо прямого виклику функції `build_csv`.

Як перевірено. Переглядом `src/app/reports.py`: єдиний споживач усіх трьох класів — рядок 63 у `export_csv()`, який завжди передає константу `"csv"`.