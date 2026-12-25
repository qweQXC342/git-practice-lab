# Study Tracker

Учебный проект для практики Git и GitHub. Небольшая консольная программа хранит список учебных задач в JSON.

## Запуск

Нужен Python 3.10 или новее. Внешние зависимости отсутствуют.

```bash
python study_tracker.py add "Изучить git branch"
python study_tracker.py list
python study_tracker.py list --status open
python study_tracker.py done 1
python -m unittest discover -s tests -v
```

По умолчанию данные записываются в .study-tasks.json и исключены из Git. Другой файл можно указать через глобальный параметр --file перед командой.

## Практика Git

В истории проекта есть последовательные коммиты. Ветки и Pull Request показывают работу над улучшениями через отдельные изменения. Связанные задачи доступны в разделе Issues.

Для локальной работы используйте git clone, git switch -c, git add, git commit и git push. Перед отправкой изменений проверьте git status.

Для фильтрации доступны статусы all, open и done. По умолчанию используется all.
