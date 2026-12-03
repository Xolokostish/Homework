"""Проверка командного интерфейса stdin/stdout."""

import io

import yaml

from src.cli import main

EXIT_OK = 0
EXIT_ERROR = 1


def test_cli_ok(monkeypatch, capsys):
    """Успешная трансляция: stdin -> stdout."""
    monkeypatch.setattr("sys.stdin", io.StringIO("([a: 1e2])"))
    code = main()
    out = capsys.readouterr().out
    assert code == EXIT_OK
    assert yaml.safe_load(out) == {"a": 1e2}


def test_cli_syntax_error(monkeypatch, capsys):
    """Синтаксическая ошибка даёт код 1 и сообщение."""
    monkeypatch.setattr("sys.stdin", io.StringIO("([a:"))
    code = main()
    captured = capsys.readouterr()
    assert code == EXIT_ERROR
    assert "Ошибка" in captured.err


def test_cli_empty_input(monkeypatch, capsys):
    """Пустой ввод даёт пустую конфигурацию."""
    monkeypatch.setattr("sys.stdin", io.StringIO(""))
    code = main()
    out = capsys.readouterr().out
    assert code == EXIT_OK
    assert yaml.safe_load(out) == {}
