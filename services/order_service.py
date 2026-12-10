"""Бизнес-логика заказов."""

from models.order import Order
from services.discount_strategy import get_discount

SHIPPING_FEES = {
    "standard": 1500.0,
    "express": 3000.0,
    "pickup": 0.0,
    "international": 7000.0,
}
FREE_SHIPPING_LIMITS = {"standard": 15000.0, "express": 20000.0}
ALLOWED_STATUSES = {"new", "processing", "shipped", "completed", "cancelled"}


class OrderService:
    def calculate_shipping(self, order: Order, discounted_total: float) -> float:
        if order.shipping_type not in SHIPPING_FEES:
            raise ValueError("Неизвестный способ доставки")
        if order.shipping_type in FREE_SHIPPING_LIMITS:
            limit = FREE_SHIPPING_LIMITS[order.shipping_type]
            if discounted_total >= limit:
                return 0.0
        return SHIPPING_FEES[order.shipping_type]

    def calculate_total(self, order: Order) -> dict[str, float]:
        discounted = get_discount(order.discount_code).apply(order.subtotal)
        shipping = self.calculate_shipping(order, discounted)
        return {
            "subtotal": order.subtotal,
            "discounted_total": discounted,
            "shipping": shipping,
            "total": round(discounted + shipping, 2),
        }

    def update_status(self, order: Order, status: str) -> None:
        if status not in ALLOWED_STATUSES:
            raise ValueError("Недопустимый статус заказа")
        order.status = status
