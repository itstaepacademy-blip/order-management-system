# Order Management System

Учебный проект для экзамена «Рефакторинг легаси-сервиса». Сервис создаёт заказы интернет-магазина, рассчитывает скидки и доставку, хранит данные в SQLite и предоставляет веб-интерфейс на Flask.

## Стек

Python 3.13, Flask, SQLite, dataclasses, Strategy, pytest, Playwright, Ruff, GitHub Actions.

## Запуск в Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

Откройте `http://127.0.0.1:5000`.

## Проверки

```powershell
ruff check .
ruff format --check .
pytest
playwright install chromium
pytest e2e --browser chromium
```

В проекте 19 модульных и интеграционных pytest-тестов и 2 Playwright E2E-теста.

## Pre-commit hook

После клонирования репозитория выполните:

```powershell
python scripts/install_hooks.py
```

Hook запускает Ruff, проверку форматирования и pytest перед коммитом. Если проверка завершается ошибкой, коммит блокируется.

## Архитектура v2

- `models/order.py` — модели заказа и позиции на `dataclass`.
- `services/order_service.py` — бизнес-правила, расчёт доставки и статусов.
- `services/discount_strategy.py` — стратегии скидок и выбор по промокоду.
- `repositories/order_repository.py` — SQLite-хранилище.
- `app.py` — Flask-маршруты и связь слоёв.
- `main.py` — точка запуска.

## Переход v1 → v2

`legacy.py` — сохранённая исходная монолитная версия. В ней намеренно оставлены учебные проблемы: смешение логики и ввода/вывода, ветвления, магические значения, повторные вычисления, изменяемые аргументы по умолчанию, голый `except`, ручное управление файлами и отсутствие типизации.

## Метрики «Было / Стало»

Метрики получены в GitHub Actions на Python 3.13, Ruff 0.17.6 и Radon 6.0.1. Для Ruff v1 отдельно проверяется `legacy.py`, для v2 — код приложения, тесты и E2E.

| Метрика | v1 | v2 |
|---|---:|---:|
| Файлы модулей приложения (без `__init__.py`) | 1 | 6 |
| Замечания Ruff | 13 | 0 |
| Максимальная цикломатическая сложность Radon | 28 (D) | 4 (A) |
| Средняя цикломатическая сложность Radon | 13.0 (C) | 2.19 (A) |
| Автоматические тесты | 0 | 19 pytest + 2 Playwright |

Ruff v1 обнаружил 13 замечаний: в том числе изменяемые аргументы по умолчанию, голый `except`, неиспользуемые импорты и сложную структуру функции. Для v2 `ruff check .` выдал `All checks passed!`.

## GitHub Issues и Pull Requests

Созданы три задачи и отдельные PR. Все три PR объединены в `main`:

| Issue | Ветка | Pull Request |
|---|---|---|
| [#4 Рефакторинг сервиса](https://github.com/itstaepacademy-blip/order-management-system/issues/4) | `refactor/order-architecture` | [#7](https://github.com/itstaepacademy-blip/order-management-system/pull/7) |
| [#5 Автоматические тесты](https://github.com/itstaepacademy-blip/order-management-system/issues/5) | `test/order-coverage-final` | [#10](https://github.com/itstaepacademy-blip/order-management-system/pull/10) |
| [#6 Quality Gate](https://github.com/itstaepacademy-blip/order-management-system/issues/6) | `ci/quality-gate` | [#9](https://github.com/itstaepacademy-blip/order-management-system/pull/9) |

## CI

Workflow `.github/workflows/quality.yml` запускает Ruff, проверку форматирования, pytest и Playwright в GitHub Actions. Также в логе публикуются метрики Ruff и Radon для сравнения v1 и v2.

Перед сдачей откройте вкладку **Actions** и убедитесь, что последняя проверка завершилась успешно.
