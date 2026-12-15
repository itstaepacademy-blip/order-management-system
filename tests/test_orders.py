"""Модульные тесты бизнес-логики и SQLite-хранилища."""

import math

import pytest

from models.order import Order, OrderItem
from repositories.order_repository import OrderRepository
from services.order_service import OrderService


def sample_order(**kwargs):
    values = {"customer": "Dana", "items": [OrderItem("Книга", 5000, 2)]}
    values.update(kwargs)
    return Order(**values)


def test_order_subtotal():
    assert sample_order().subtotal == 10000


def test_order_item_subtotal():
    assert OrderItem("Ручка", 250, 4).subtotal == 1000


def test_create_order_and_calculate_total():
    result = OrderService().calculate_total(sample_order())
    assert result == {
        "subtotal": 10000,
        "discounted_total": 10000,
        "shipping": 1500,
        "total": 11500,
    }


def test_free_standard_shipping_at_limit():
    order = Order("Dana", [OrderItem("Товар", 15000, 1)])
    assert OrderService().calculate_total(order)["shipping"] == 0


def test_express_shipping_below_free_limit():
    order = Order("Dana", [OrderItem("Товар", 10000, 1)], shipping_type="express")
    assert OrderService().calculate_total(order)["shipping"] == 3000


def test_pickup_has_no_shipping():
    order = Order("Dana", [OrderItem("Товар", 100, 1)], shipping_type="pickup")
    assert OrderService().calculate_total(order)["shipping"] == 0


def test_discount_code_is_case_insensitive():
    order = Order("Dana", [OrderItem("Товар", 10000, 1)], discount_code="save10")
    assert OrderService().calculate_total(order)["discounted_total"] == 9000


def test_unknown_discount_does_not_change_price():
    order = Order("Dana", [OrderItem("Товар", 1000, 1)], discount_code="UNKNOWN")
    assert OrderService().calculate_total(order)["discounted_total"] == 1000


def test_invalid_item_price_is_rejected():
    with pytest.raises(ValueError, match="Цена"):
        OrderItem("Товар", -1, 1)


@pytest.mark.parametrize("price", [math.nan, math.inf, -math.inf])
def test_non_finite_item_price_is_rejected(price):
    with pytest.raises(ValueError, match="конечным"):
        OrderItem("Товар", price, 1)


def test_zero_quantity_is_rejected():
    with pytest.raises(ValueError, match="Количество"):
        OrderItem("Товар", 100, 0)


def test_empty_customer_is_rejected():
    with pytest.raises(ValueError, match="Покупатель"):
        Order(" ", [OrderItem("Товар", 100, 1)])


def test_empty_order_is_rejected():
    with pytest.raises(ValueError, match="хотя бы один"):
        Order("Dana", [])


def test_invalid_shipping_type_is_rejected():
    order = Order("Dana", [OrderItem("Товар", 100, 1)], shipping_type="teleport")
    with pytest.raises(ValueError, match="доставки"):
        OrderService().calculate_total(order)


def test_status_update_and_validation():
    order = sample_order()
    service = OrderService()
    service.update_status(order, "processing")
    assert order.status == "processing"
    with pytest.raises(ValueError, match="статус"):
        service.update_status(order, "unknown")


def test_repository_saves_and_reads_order(tmp_path):
    repository = OrderRepository(str(tmp_path / "orders.db"))
    saved = repository.add(sample_order())
    loaded = repository.get(saved.order_id)
    assert loaded is not None
    assert loaded.customer == "Dana"
    assert loaded.items[0].name == "Книга"


def test_repository_lists_all_orders_with_details(tmp_path):
    repository = OrderRepository(str(tmp_path / "orders.db"))
    repository.add(sample_order())
    repository.add(sample_order(customer="Алия"))

    orders = repository.list_all()

    assert len(orders) == 2
    assert [order.customer for order in orders] == ["Dana", "Алия"]


def test_repository_updates_status(tmp_path):
    repository = OrderRepository(str(tmp_path / "orders.db"))
    order = repository.add(sample_order())
    order.status = "shipped"
    repository.update(order)
    assert repository.get(order.order_id).status == "shipped"
