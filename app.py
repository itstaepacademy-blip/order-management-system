"""Веб-интерфейс учебной системы заказов."""

import os

from flask import Flask, flash, redirect, render_template, request, url_for

from models.order import Order, OrderItem
from repositories.order_repository import OrderRepository
from services.order_service import OrderService


def create_app(database_path: str = "orders.db") -> Flask:
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-change-me")
    repository = OrderRepository(database_path)
    service = OrderService()

    @app.get("/")
    def index():
        orders = repository.list_all()
        return render_template("index.html", orders=orders)

    @app.post("/orders")
    def create_order():
        try:
            item = OrderItem(
                name=request.form.get("item_name", "").strip(),
                price=float(request.form.get("price", "0")),
                quantity=int(request.form.get("quantity", "0")),
            )
            order = Order(
                customer=request.form.get("customer", "").strip(),
                items=[item],
                shipping_type=request.form.get("shipping_type", "standard"),
                discount_code=request.form.get("discount_code") or None,
            )
            totals = service.calculate_total(order)
            repository.add(order)
            flash(f"Заказ #{order.order_id} создан. Итого: {totals['total']:.2f} ₸")
        except (ValueError, TypeError) as error:
            flash(str(error))
        return redirect(url_for("index"))

    @app.post("/orders/<int:order_id>/status")
    def update_status(order_id: int):
        order = repository.get(order_id)
        if order is None:
            flash("Заказ не найден")
        else:
            try:
                service.update_status(order, request.form.get("status", ""))
                repository.update(order)
                flash("Статус обновлён")
            except ValueError as error:
                flash(str(error))
        return redirect(url_for("index"))


    return app


if __name__ == "__main__":
    create_app().run(debug=os.environ.get("FLASK_DEBUG") == "1")
