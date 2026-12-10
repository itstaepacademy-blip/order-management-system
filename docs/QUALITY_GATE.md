# Quality Gate

## Локальные проверки

Перед отправкой изменений выполните:

```powershell
ruff check .
ruff format --check .
pytest
```

Ruff настроен в `pyproject.toml` на группы правил E, F, I, UP, B, SIM и C90.

## Pre-commit hook

Установите локальный hook:

```powershell
python scripts/install_hooks.py
```

Hook запускает проверки перед созданием коммита. Если проверка завершается ошибкой, коммит должен быть остановлен.

## GitHub Actions

Workflow находится в `.github/workflows/quality.yml`. Он запускает проверки проекта при событиях GitHub, указанных в файле workflow.

## Перед сдачей

Проверьте вкладку Actions в GitHub и приложите фактический успешный результат. Не указывайте, что CI прошёл, пока workflow не завершился со статусом Success.
