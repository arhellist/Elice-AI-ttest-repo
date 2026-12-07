from __future__ import annotations

from app.main import answer


def test_answer() -> None:
    assert answer() == 42
