# Автоматическое тестирование

## Pytest

Модульные тесты находятся в каталоге `tests/`:

- `test_orders.py` — проверки бизнес-логики заказов.
- `test_web.py` — проверки Flask-маршрутов.
- `conftest.py` — общие фикстуры тестов.

Запуск:

```powershell
pytest -v
```

## Playwright

E2E-тесты находятся в каталоге `e2e/`. Они проверяют пользовательские сценарии через браузер.

Установка браузера и запуск:

```powershell
playwright install chromium
pytest e2e --browser chromium
```

## Полная проверка

```powershell
ruff check .
ruff format --check .
pytest
pytest e2e --browser chromium
```

Фактический результат тестов нужно получить запуском команд в своей среде; этот документ не подменяет отчёт о выполнении.
