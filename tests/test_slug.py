from __future__ import annotations

from app.slug import make_slug


def test_cyrillic_slug() -> None:
    assert make_slug("Привет Мир") == "privet-mir"
