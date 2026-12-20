"""Перевірка доступності HTTP-сервісу."""

import argparse
import sys
from urllib.error import URLError
from urllib.request import urlopen


def is_healthy(base_url: str) -> bool:
    """Перевіряє, чи відповідає /health кодом 200."""
    url = f"{base_url.rstrip('/')}/health"

    try:
        with urlopen(url, timeout=5) as response:
            return response.status == 200
    except (URLError, OSError, ValueError):
        return False


def main() -> int:
    """Повертає код виходу для перевірки живості."""
    parser = argparse.ArgumentParser(description="Перевірити доступність сервісу.")
    parser.add_argument("base_url", help="Базова адреса сервісу")
    args = parser.parse_args()

    if is_healthy(args.base_url):
        print("Сервіс працює")
        return 0

    print("Сервіс недоступний", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
