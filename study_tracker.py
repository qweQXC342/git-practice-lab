"""A small command-line tracker for study tasks."""

import argparse
import json
from pathlib import Path


def load_tasks(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_tasks(path: Path, tasks: list[dict]) -> None:
    path.write_text(json.dumps(tasks, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def add_task(tasks: list[dict], title: str) -> dict:
    title = title.strip()
    if not title:
        raise ValueError("Название задачи не должно быть пустым")
    task = {"id": max((item["id"] for item in tasks), default=0) + 1,
            "title": title, "done": False}
    tasks.append(task)
    return task


def complete_task(tasks: list[dict], task_id: int) -> None:
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            return
    raise ValueError(f"Задача {task_id} не найдена")


def filter_tasks(tasks: list[dict], status: str) -> list[dict]:
    if status == "all":
        return tasks
    if status not in {"open", "done"}:
        raise ValueError(f"Неизвестный статус: {status}")
    return [task for task in tasks if task["done"] == (status == "done")]


def main() -> None:
    parser = argparse.ArgumentParser(description="Трекер учебных задач")
    parser.add_argument("--file", type=Path, default=Path(".study-tasks.json"))
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("add").add_argument("title")
    commands.add_parser("list").add_argument("--status", choices=["all", "open", "done"], default="all")
    commands.add_parser("done").add_argument("id", type=int)
    args = parser.parse_args()
    try:
        tasks = load_tasks(args.file)
        if args.command == "add":
            task = add_task(tasks, args.title)
            save_tasks(args.file, tasks)
            print(f"Добавлена задача {task['id']}")
        elif args.command == "done":
            complete_task(tasks, args.id)
            save_tasks(args.file, tasks)
            print("Задача выполнена")
        else:
            for task in filter_tasks(tasks, args.status):
                mark = "x" if task["done"] else " "
                print(f"{task['id']}. [{mark}] {task['title']}")
    except (ValueError, OSError) as exc:
        parser.exit(1, f"Ошибка: {exc}\n")


if __name__ == "__main__":
    main()
