"""Командный интерфейс транслятора (вариант 4)."""

import sys

from .errors import ConfigError
from .translator import translate


def main():
    """Читает stdin, транслирует и пишет YAML в stdout."""
    try:
        text = sys.stdin.read()
        result = translate(text)
    except ConfigError as exc:
        print(f"Ошибка: {exc}", file=sys.stderr)
        return 1
    sys.stdout.write(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
