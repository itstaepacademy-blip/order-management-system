"""Модели предметной области."""

from dataclasses import dataclass, field
from datetime import UTC, datetime
from math import isfinite


@dataclass(frozen=True)
class OrderItem:
    name: str
    price: float
    quantity: int

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Название товара не может быть пустым")
        if not isfinite(self.price):
            raise ValueError("Цена должна быть конечным числом")
        if self.price < 0:
            raise ValueError("Цена не может быть отрицательной")
        if self.quantity <= 0:
            raise ValueError("Количество должно быть больше нуля")

    @property
    def subtotal(self) -> float:
        return round(self.price * self.quantity, 2)


@dataclass
class Order:
    customer: str
    items: list[OrderItem]
    shipping_type: str = "standard"
    discount_code: str | None = None
    status: str = "new"
    order_id: int | None = None
    created_at: str = field(default_factory=lambda: datetime.now(UTC).isoformat())

    def __post_init__(self) -> None:
        if not isinstance(self.customer, str) or not self.customer.strip():
            raise ValueError("Покупатель обязателен")
        if not self.items:
            raise ValueError("Заказ должен содержать хотя бы один товар")

    @property
    def subtotal(self) -> float:
        return round(sum(item.subtotal for item in self.items), 2)
