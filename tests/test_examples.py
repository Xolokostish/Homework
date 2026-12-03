"""Проверка примеров конфигураций из предметных областей."""

from pathlib import Path

import yaml

from src.translator import translate

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"
EXPECTED_PORT = 5.432e3
EXPECTED_GRAVITY = 9.81e0
EXPECTED_TAX = 1.3e-1


def test_database():
    """Пример базы данных транслируется в корректный YAML."""
    text = (EXAMPLES / "database.conf").read_text(encoding="utf-8")
    data = yaml.safe_load(translate(text))
    assert data["server"]["port"] == EXPECTED_PORT


def test_physics():
    """Пример физического эксперимента транслируется."""
    text = (EXAMPLES / "physics.conf").read_text(encoding="utf-8")
    data = yaml.safe_load(translate(text))
    assert data["experiment"]["gravity"] == EXPECTED_GRAVITY


def test_finance():
    """Пример финансового портфеля транслируется."""
    text = (EXAMPLES / "finance.conf").read_text(encoding="utf-8")
    data = yaml.safe_load(translate(text))
    assert data["portfolio"]["tax_rate"] == EXPECTED_TAX
