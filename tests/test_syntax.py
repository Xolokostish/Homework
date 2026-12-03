"""Проверка синтаксических конструкций языка."""

import pytest
import yaml

from src.errors import ConfigError
from src.translator import translate


def load(text):
    """Транслирует текст и разбирает полученный YAML."""
    return yaml.safe_load(translate(text))


def test_numbers():
    """Числа в научной нотации распознаются."""
    text = "([a: 1e3, b: +2.5e-3, c: -4e0, d: 3.e2])"
    assert load(text) == {
        "a": 1e3, "b": 2.5e-3, "c": -4e0, "d": 3.e2
    }


def test_nested_dicts():
    """Словари вкладываются друг в друга."""
    text = "([outer: ([inner: ([deep: 1e0])])])"
    assert load(text) == {"outer": {"inner": {"deep": 1e0}}}


def test_empty_dict():
    """Пустой словарь допустим."""
    assert load("([a: ([])])") == {"a": {}}


def test_comment():
    """Многострочный комментарий игнорируется."""
    text = "{# это\nкомментарий #} ([a: 1e0]) {# ещё #}"
    assert load(text) == {"a": 1e0}


def test_trailing_comma():
    """Завершающая запятая в словаре допускается."""
    assert load("([a: 1e0, b: 2e0,])") == {"a": 1e0, "b": 2e0}


def test_merge_top_level():
    """Словари верхнего уровня объединяются."""
    assert load("([a: 1e0]) ([b: 2e0])") == {"a": 1e0, "b": 2e0}


@pytest.mark.parametrize(
    "text",
    [
        "([A: 1e0])",
        "([a: 123])",
        "([a: 1e])",
        "([a: 1e0",
        "([a: 1e0;])",
        "global x= 1e0",
        '([a: "строка"])',
        "globalx= 1e0;",
    ],
    ids=["upper_name", "no_exponent", "bad_exponent", "unclosed",
         "semi", "no_semicolon", "string_value", "keyword_glued"],
)
def test_syntax_errors(text):
    """Некорректный текст вызывает ошибку трансляции."""
    with pytest.raises(ConfigError):
        translate(text)
