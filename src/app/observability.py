"""Структуровані логи та метрики HTTP-запитів."""

import json
import logging
import math
import sys
from collections import Counter
from datetime import datetime, timezone
from threading import Lock


class JsonFormatter(logging.Formatter):
    """Перетворює подію журналу на один рядок JSON."""

    def format(self, record: logging.LogRecord) -> str:
        data = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname.lower(),
            "event": record.getMessage(),
        }

        data.update(getattr(record, "fields", {}))

        return json.dumps(data, ensure_ascii=False)


def create_logger() -> logging.Logger:
    """Створює журнал із виведенням JSON у stdout."""
    logger = logging.getLogger("app.observability")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(JsonFormatter())
        logger.addHandler(handler)

    return logger


logger = create_logger()


class RequestMetrics:
    """Лічильники запитів у пам'яті процесу."""

    def __init__(self) -> None:
        self._lock = Lock()
        self._statuses: Counter[int] = Counter()
        self._durations: list[float] = []

    def record(self, status: int, duration_ms: float) -> None:
        """Зберігає статус і тривалість одного запиту."""
        with self._lock:
            self._statuses[status] += 1
            self._durations.append(duration_ms)

    def snapshot(self) -> dict:
        """Повертає поточні значення метрик."""
        with self._lock:
            statuses = dict(self._statuses)
            durations = sorted(self._durations)

        total = sum(statuses.values())
        errors = sum(count for status, count in statuses.items() if status >= 500)

        if durations:
            index = math.ceil(len(durations) * 0.95) - 1
            p95 = round(durations[index], 2)
        else:
            p95 = 0.0

        return {
            "requests_total": total,
            "errors_total": errors,
            "status_codes": {str(status): count for status, count in sorted(statuses.items())},
            "duration_ms_p95": p95,
        }


metrics = RequestMetrics()
