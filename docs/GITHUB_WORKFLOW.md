# GitHub workflow

## Первый push

Создайте пустой репозиторий на GitHub, затем из папки проекта:

```powershell
git remote add origin https://github.com/ВАШ_ЛОГИН/order-management-system.git
git push -u origin main
```

## Ветки и PR

Создайте Issue №1, затем:

```powershell
git switch -c refactor/order-architecture
git add .
git commit -m "refactor: split order service into layers"
git push -u origin refactor/order-architecture
```

На GitHub откройте Pull Request в `main`, привяжите Issue и выполните Merge.

Повторите аналогично для `test/order-coverage` и `ci/quality-gate`, каждый раз создавая отдельный Issue и PR.

Если проект уже содержит итоговую v2, не выдавайте один общий коммит за историю рефакторинга. Для достоверной экзаменационной истории создайте PR с реальными изменениями из отдельных веток, а исходную v1 оставьте в первом коммите `main`.
