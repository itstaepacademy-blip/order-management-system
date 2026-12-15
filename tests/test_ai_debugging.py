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



def test_blank_item_name_is_rejected():
    with pytest.raises(ValueError, match="Название товара"):
        OrderItem("   ", 100, 1)


def test_none_customer_is_rejected_with_value_error():
    with pytest.raises(ValueError, match="Покупатель"):
        Order(None, [OrderItem("Книга", 100, 1)])


def test_empty_order_items_are_rejected():
    with pytest.raises(ValueError, match="хотя бы один товар"):
        Order("Дана", [])


def test_multiple_items_are_added_to_order_subtotal():
    order = Order(
        "Дана",
        [
            OrderItem("Книга", 500, 2),
            OrderItem("Ручка", 100, 3),
        ],
    )

    assert order.subtotal == 1300


def test_infinite_price_is_rejected():
    with pytest.raises(ValueError, match="конечным числом"):
        OrderItem("Книга", float("inf"), 1)


def test_zero_price_is_accepted():
    item = OrderItem("Подарок", 0, 1)

    assert item.subtotal == 0
