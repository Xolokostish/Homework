"""Преобразование дерева разбора в структуру конфигурации."""

from lark import Transformer

from .errors import ConfigError


class ConfigTransformer(Transformer):
    """Строит словарь конфигурации и вычисляет константы."""

    def __init__(self):
        """Создаёт пустое окружение констант."""
        super().__init__()
        self.constants = {}

    def number(self, items):
        """Преобразует токен числа в float."""
        return float(items[0])

    def pair(self, items):
        """Возвращает пару (имя, значение)."""
        return (str(items[0]), items[1])

    def dict(self, items):
        """Собирает словарь, запрещая повторные ключи.

        Пустой словарь даёт placeholder None в items,
        такие элементы пропускаются.
        """
        result = {}
        for item in items:
            if item is None:
                continue
            name, value = item
            if name in result:
                raise ConfigError(f"Повторный ключ словаря: {name}")
            result[name] = value
        return result

    def const_decl(self, items):
        """Запоминает значение константы в окружении.

        Ключевое слово global может присутствовать в items,
        поэтому имя и значение берутся с конца списка.
        """
        name = str(items[-2])
        if name in self.constants:
            raise ConfigError(f"Константа уже объявлена: {name}")
        self.constants[name] = items[-1]
        return None

    def const_ref(self, items):
        """Подставляет значение ранее объявленной константы."""
        token = items[0]
        name = str(token)
        if name not in self.constants:
            raise ConfigError(
                f"Неизвестная константа {name} "
                f"(строка {token.line})"
            )
        return self.constants[name]

    def start(self, items):
        """Объединяет словари верхнего уровня в корневой."""
        root = {}
        for item in items:
            if item is None:
                continue
            for name, value in item.items():
                if name in root:
                    raise ConfigError(
                        f"Повторный ключ верхнего уровня: {name}"
                    )
                root[name] = value
        return root
