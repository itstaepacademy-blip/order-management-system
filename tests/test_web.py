"""Integration tests for Flask routes."""


def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Управление заказами".encode() in response.data


def test_create_order_through_form(client):
    response = client.post(
        "/orders",
        data={
            "customer": "Алия",
            "item_name": "Клавиатура",
            "price": "12000",
            "quantity": "1",
            "shipping_type": "standard",
        },
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert "Заказ #1 создан".encode() in response.data
    assert "Алия".encode() in response.data


def test_invalid_order_shows_validation_message(client):
    response = client.post(
        "/orders",
        data={
            "customer": "Алия",
            "item_name": "Товар",
            "price": "-5",
            "quantity": "1",
        },
        follow_redirects=True,
    )
    assert "Цена не может быть отрицательной".encode() in response.data
