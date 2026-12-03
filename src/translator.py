"""Трансляция учебного конфигурационного языка в YAML."""

from functools import lru_cache
from pathlib import Path

import yaml
from lark import Lark
from lark.exceptions import LarkError, VisitError

from .errors import ConfigError
from .transformer import ConfigTransformer

GRAMMAR_PATH = Path(__file__).with_name("grammar.lark")


@lru_cache(maxsize=1)
def build_parser():
    """Создаёт и кэширует LALR-парсер по файлу грамматики."""
    return Lark.open(GRAMMAR_PATH, parser="lalr")


def translate(text):
    """Переводит текст конфигурации в строку YAML."""
    try:
        tree = build_parser().parse(text)
        config = ConfigTransformer().transform(tree)
    except VisitError as exc:
        if isinstance(exc.orig_exc, ConfigError):
            raise exc.orig_exc
        raise ConfigError(str(exc.orig_exc)) from exc
    except LarkError as exc:
        raise ConfigError(str(exc)) from exc
    return yaml.safe_dump(
        config, allow_unicode=True, sort_keys=False,
        default_flow_style=False,
    )
