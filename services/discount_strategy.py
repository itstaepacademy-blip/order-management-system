"""Стратегии расчёта скидок."""

from typing import Protocol


class DiscountStrategy(Protocol):
    def apply(self, amount: float) -> float: ...


class PercentageDiscount:
    def __init__(self, percent: float) -> None:
        if not 0 <= percent <= 100:
            raise ValueError("Скидка должна быть от 0 до 100 процентов")
        self.percent = percent

    def apply(self, amount: float) -> float:
        return round(amount * (1 - self.percent / 100), 2)


class NoDiscount:
    def apply(self, amount: float) -> float:
        return round(amount, 2)


DISCOUNTS: dict[str, DiscountStrategy] = {
    "SAVE10": PercentageDiscount(10),
    "SAVE15": PercentageDiscount(15),
    "STUDENT": PercentageDiscount(5),
    "VIP": PercentageDiscount(20),
}


def get_discount(code: str | None) -> DiscountStrategy:
    if code is None:
        return NoDiscount()
    return DISCOUNTS.get(code.upper(), NoDiscount())
