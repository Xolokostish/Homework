"""Проверка семантических ошибок и сообщений."""

import pytest

from src.errors import ConfigError
from src.translator import translate


def test_duplicate_key():
    """Повторный ключ внутри словаря запрещён."""
    with pytest.raises(ConfigError, match="Повторный ключ"):
        translate("([a: 1e0, a: 2e0])")


def test_duplicate_top_key():
    """Повторный ключ при слиянии словарей запрещён."""
    with pytest.raises(ConfigError, match="верхнего уровня"):
        translate("([a: 1e0]) ([a: 2e0])")


def test_error_message_has_line():
    """Сообщение об неизвестной константе содержит строку."""
    with pytest.raises(ConfigError, match="строка"):
        translate("\n([x: @(no)])")
