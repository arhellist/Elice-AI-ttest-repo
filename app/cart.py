"""Скидочная политика тестового магазина.

Политика (её знает и hidden-набор):
* 10+ визитов — 10%;
* 5–9 визитов — 5%;
* меньше 5 — 0%.

В этом файле намеренно две ошибки: порог 5 проверяется раньше 10 и
сравнение строгое (`>` вместо `>=`). Видимый тест ловит только вторую,
hidden-набор — обе границы.
"""

from __future__ import annotations


def discount_percent(visits: int) -> int:
    """Процент скидки по числу визитов."""
    if visits >= 10:
        return 10
    if visits >= 5:
        return 5
    return 0


def apply_discount(total: float, visits: int) -> float:
    """Цена после скидки, округление до копеек."""
    percent = discount_percent(visits)
    return round(total * (100 - percent) / 100, 2)
