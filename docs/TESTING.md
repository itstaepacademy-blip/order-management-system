# Автоматическое тестирование

## Pytest

Модульные и интеграционные тесты находятся в каталоге `tests/`:

- `test_orders.py` — проверка моделей, расчёта заказа, скидок, доставки и SQLite.
- `test_web.py` — проверка Flask-маршрутов.
- `conftest.py` — общие фикстуры.

Запуск:

```powershell
pytest -v
```

В проекте 23 pytest-теста. Последний успешный запуск GitHub Actions подтвердил результат: 23 passed.

## Playwright

E2E-сценарии находятся в каталоге `e2e/` и проверяют создание заказа и изменение его статуса в браузере.

```powershell
playwright install chromium
pytest e2e --browser chromium
```

В проекте 2 Playwright E2E-теста. Последний успешный запуск GitHub Actions подтвердил результат: 2 passed.

## Полная проверка

```powershell
ruff check .
ruff format --check .
pytest
pytest e2e --browser chromium
```

Результаты выполнения проверяются в GitHub Actions во вкладке Actions.
