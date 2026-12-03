"""Проверка объявления и вычисления констант."""

import pytest
import yaml

from src.errors import ConfigError
from src.translator import translate


def load(text):
    """Транслирует текст и разбирает полученный YAML."""
    return yaml.safe_load(translate(text))


def test_constant_number():
    """Константа-число подставляется по @(имя)."""
    text = "global port= 8e3; ([server: ([p: @(port)])])"
    assert load(text) == {"server": {"p": 8e3}}


def test_constant_chain():
    """Константа может ссылаться на другую константу."""
    text = "global a= 2e0; global b= @(a); ([x: @(b)])"
    assert load(text) == {"x": 2e0}


def test_constant_dict():
    """Константой может быть словарь."""
    text = "global cfg= ([k: 1e0]); ([a: @(cfg), b: @(cfg)])"
    assert load(text) == {"a": {"k": 1e0}, "b": {"k": 1e0}}


def test_unknown_constant():
    """Ссылка на необъявленную константу — ошибка."""
    with pytest.raises(ConfigError):
        translate("([x: @(missing)])")


def test_duplicate_constant():
    """Повторное объявление константы — ошибка."""
    with pytest.raises(ConfigError):
        translate("global a= 1e0; global a= 2e0; ([x: @(a)])")


def test_forward_reference():
    """Ссылка до объявления константы — ошибка."""
    with pytest.raises(ConfigError):
        translate("([x: @(a)]) global a= 1e0;")
