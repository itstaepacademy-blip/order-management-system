"""Исходная версия v1: намеренно монолитный учебный пример."""
import json
import os
import random
import datetime
import math
import sys

ORDERS_FILE = "orders.json"


def process_order(customer, items, discount_code=None, order_type="standard", history=[]):
    # В v1 намеренно смешаны ввод, бизнес-логика, хранение и вывод.
    print("Создание заказа...")
    if not customer:
        print("Ошибка: не указан покупатель")
        return None
    if not items:
        print("Ошибка: пустой заказ")
        return None

    total = 0
    normalized = []
    for item in items:
        if "name" not in item or "price" not in item or "quantity" not in item:
            print("Ошибка товара")
            return None
        if item["price"] < 0 or item["quantity"] <= 0:
            print("Неверная цена или количество")
            return None
        row = {
            "name": item["name"],
            "price": item["price"],
            "quantity": item["quantity"],
            "subtotal": item["price"] * item["quantity"],
        }
        normalized.append(row)
        total += item["price"] * item["quantity"]

    # Магические строки, числа и длинная цепочка ветвлений.
    if order_type == "standard":
        shipping = 1500 if total < 15000 else 0
    elif order_type == "express":
        shipping = 3000 if total < 20000 else 1000
    elif order_type == "pickup":
        shipping = 0
    elif order_type == "international":
        shipping = 7000
    else:
        shipping = 2500

    if discount_code == "SAVE10":
        total = total - total * 0.10
    elif discount_code == "SAVE15":
        total = total - total * 0.15
    elif discount_code == "STUDENT":
        total = total - total * 0.05
    elif discount_code == "VIP":
        total = total - total * 0.20
    else:
        total = total

    if total < 0:
        total = 0

    # Дублирование проверки и расчёта.
    if order_type == "standard":
        if total >= 15000:
            shipping = 0
        else:
            shipping = 1500
    if order_type == "express":
        if total >= 20000:
            shipping = 1000
        else:
            shipping = 3000

    grand_total = total + shipping
    order = {
        "id": random.randint(10000, 99999),
        "customer": customer,
        "items": normalized,
        "subtotal": round(sum(x["subtotal"] for x in normalized), 2),
        "discounted_total": round(total, 2),
        "shipping": shipping,
        "total": round(grand_total, 2),
        "status": "new",
        "created_at": str(datetime.datetime.now()),
    }

    history.append(order)
    try:
        if os.path.exists(ORDERS_FILE):
            file = open(ORDERS_FILE, "r", encoding="utf-8")
            old_orders = json.load(file)
            file.close()
        else:
            old_orders = []
        old_orders.append(order)
        file = open(ORDERS_FILE, "w", encoding="utf-8")
        json.dump(old_orders, file, ensure_ascii=False, indent=2)
        file.close()
    except:
        print("Не удалось сохранить заказ")

    print("Заказ создан:", order["id"])
    print("Покупатель:", customer)
    print("Товары:")
    for item in normalized:
        print(item["name"], item["quantity"], item["subtotal"])
    print("Сумма:", grand_total)
    return order


def update_order_status(order_id, status, orders=[]):
    if status == "new" or status == "processing" or status == "shipped" or status == "completed" or status == "cancelled":
        for order in orders:
            if order["id"] == order_id:
                order["status"] = status
                print("Статус изменён")
                return True
    else:
        print("Неизвестный статус")
    return False


def find_order(order_id, orders=[]):
    for order in orders:
        if order["id"] == order_id:
            print("Найден заказ", order)
            return order
    print("Заказ не найден")
    return None


if __name__ == "__main__":
    sample = [{"name": "Клавиатура", "price": 12000, "quantity": 1},
              {"name": "Мышь", "price": 5000, "quantity": 2}]
    process_order("Алия", sample, "SAVE10", "standard")
