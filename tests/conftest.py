"""Общие фикстуры для тестов."""

import pytest

from app import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app(str(tmp_path / "test.db"))
    app.config.update(TESTING=True, SECRET_KEY="test")
    with app.test_client() as test_client:
        yield test_client
