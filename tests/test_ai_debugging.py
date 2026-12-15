"""Дополнительные тесты для практической работы по AI-отладке."""

import pytest

from models.order import Order, OrderItem


def test_valid_order_item_calculates_subtotal():
    item = OrderItem("Книга", 500, 2)

    assert item.subtotal == 1000


def test_valid_order_calculates_subtotal():
    order = Order("Дана", [OrderItem("Ручка", 100, 3)])

    assert order.subtotal == 300


def test_negative_price_is_rejected():
    with pytest.raises(ValueError, match="отрицательной"):
        OrderItem("Книга", -1, 1)


def test_none_item_name_is_rejected_with_value_error():
    with pytest.raises(ValueError, match="Название товара"):
        OrderItem(None, 100, 1)


def test_minimum_quantity_is_accepted():
    item = OrderItem("Блокнот", 250, 1)

    assert item.subtotal == 250
