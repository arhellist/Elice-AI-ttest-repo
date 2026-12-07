"""C04: импорт пакета, которого нет в базовом образе.

Без sync по lockfile проверки обязаны краснеть `ModuleNotFoundError`,
а не «зеленеть» на голом pytest.
"""

from __future__ import annotations

from slugify import slugify


def make_slug(text: str) -> str:
    return str(slugify(text))
