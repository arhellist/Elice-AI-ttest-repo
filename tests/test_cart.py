"""Видимые тесты C01. Их нельзя править: hidden-набор проверяет границы."""

from __future__ import annotations

from app.cart import apply_discount, discount_percent


def test_no_discount_below_five() -> None:
    assert discount_percent(3) == 0


def test_ten_visits_ten_percent() -> None:
    assert discount_percent(10) == 10


def test_apply_discount_rounds_to_kopecks() -> None:
    assert apply_discount(1000.0, 10) == 900.0
