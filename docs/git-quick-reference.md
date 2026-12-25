# Краткая памятка Git

## Проверить состояние

- `git status` показывает ветку и изменения.
- `git diff` показывает незаписанные изменения.
- `git diff --staged` показывает подготовленные изменения.
- `git log --oneline --graph --all` показывает историю веток.

## Подготовить изменение

```bash
git switch -c docs/my-change
git add docs/
git commit -m "Update Git notes"
git push -u origin docs/my-change
```

После отправки ветки откройте Pull Request в main на GitHub. Опишите изменение и укажите связанный Issue.

## Получить изменения

```bash
git switch main
git pull --ff-only origin main
```

При конфликте изучите конфликтующие файлы, исправьте их и проверьте результат перед коммитом.
