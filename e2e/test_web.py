"""Playwright end-to-end tests for the order web app."""

import re

from playwright.sync_api import Page, expect


def test_create_order_is_visible(page: Page, live_server: str) -> None:
    page.goto(live_server)
    page.get_by_label("Покупатель").fill("Тестовый покупатель")
    page.get_by_label("Товар").fill("Наушники")
    page.get_by_label("Цена, ₸").fill("8500")
    page.get_by_label("Количество").fill("2")
    page.get_by_role("button", name="Создать заказ").click()
    expect(page.get_by_text("Тестовый покупатель")).to_be_visible()
    expect(page.get_by_text(re.compile("Заказ #1 создан"))).to_be_visible()


def test_order_status_can_be_changed(page: Page, live_server: str) -> None:
    page.goto(live_server)
    page.get_by_label("Покупатель").fill("Проверка статуса")
    page.get_by_label("Товар").fill("Книга")
    page.get_by_label("Цена, ₸").fill("1000")
    page.get_by_label("Количество").fill("1")
    page.get_by_role("button", name="Создать заказ").click()
    status_select = page.get_by_label("Статус заказа")
    status_select.select_option("processing")
    page.get_by_role("button", name="Сохранить").click()
    expect(page.locator(".status")).to_have_text("processing")
