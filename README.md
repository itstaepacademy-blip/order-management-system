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

## Pre-commit hook

После клонирования репозитория выполните:

```powershell
python scripts/install_hooks.py
```

Перед каждым коммитом hook запускает Ruff, проверку форматирования и pytest. Если любая проверка завершится ошибкой, коммит будет остановлен.

## Архитектура v2

- `models/order.py` — модели заказа и позиции на `dataclass`.
- `services/order_service.py` — бизнес-правила и расчёт доставки.
- `services/discount_strategy.py` — стратегии скидок и диспетчеризация по промокоду.
- `repositories/order_repository.py` — SQLite-хранилище.
- `app.py` — Flask-маршруты и связь слоёв.
- `main.py` — точка запуска.

## Переход v1 → v2

`legacy.py` — сохранённая исходная монолитная версия. В ней намеренно оставлены учебные проблемы: смешение логики и ввода/вывода, ветвления, магические значения, повторные вычисления, изменяемые аргументы по умолчанию, голый `except`, ручное управление файлами, отсутствие типизации.

## Метрики «Было / Стало»

| Метрика | v1 | v2 |
|---|---:|---:|
| Основной файл с бизнес-логикой | `legacy.py`, монолит | Разделён на модели, сервисы и репозиторий |
| Модули приложения | 1 | 6 |
| Ruff warnings | Измерить на исходной версии командой `ruff check legacy.py` | Цель: 0 |
| Ruff format | Не соответствует единому формату | Цель: без изменений |
| Максимальная цикломатическая сложность | Измерить `radon cc legacy.py -s -a` | Измерить `radon cc models services repositories app.py -s -a` |
| Автоматические тесты | 0 | 8+ pytest и 2 Playwright |

Числа по Ruff и Radon следует заполнить фактическим выводом команд на вашей машине: версии инструментов могут влиять на результат. Не подставляйте вымышленные значения.

## GitHub Issues и Pull Requests

Для экзамена создайте в GitHub минимум три Issues и выполняйте каждую в отдельной ветке и PR:

1. `Refactor legacy order service` — декомпозиция монолита.
2. `Add automated tests` — модульные и E2E-тесты.
3. `Configure quality gate` — Ruff, GitHub Actions и pre-commit.

Рекомендуемые имена веток: `refactor/order-architecture`, `test/order-coverage`, `ci/quality-gate`.

**Важно:** локальные файлы и коммиты не создают GitHub Issues или Pull Requests автоматически. Их нужно создать на странице репозитория GitHub, чтобы преподаватель увидел реальную историю PR.
