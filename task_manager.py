"""A small local JSON-backed task manager CLI."""

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any


Task = dict[str, Any]


class TaskDataError(Exception):
    """Raised when the saved task file is invalid or unreadable as task data."""


class TaskNotFoundError(Exception):
    """Raised when an operation refers to an unknown task ID."""


def default_data_file() -> Path:
    """Return the configured task file, or the user's default data location."""
    configured_path = os.environ.get("TASK_MANAGER_FILE")
    if configured_path:
        return Path(configured_path).expanduser()
    return Path.home() / ".task-manager" / "tasks.json"


def _validate_tasks(data: object) -> list[Task]:
    if not isinstance(data, list):
        raise TaskDataError("task data must be a JSON list")

    tasks: list[Task] = []
    seen_ids: set[int] = set()
    for index, task in enumerate(data):
        if not isinstance(task, dict):
            raise TaskDataError(f"task at position {index + 1} must be an object")

        task_id = task.get("id")
        title = task.get("title")
        completed = task.get("completed")
        if (
            isinstance(task_id, bool)
            or not isinstance(task_id, int)
            or task_id < 1
            or not isinstance(title, str)
            or not title.strip()
            or not isinstance(completed, bool)
        ):
            raise TaskDataError(f"task at position {index + 1} has invalid fields")
        if task_id in seen_ids:
            raise TaskDataError(f"duplicate task ID: {task_id}")

        seen_ids.add(task_id)
        tasks.append({"id": task_id, "title": title, "completed": completed})

    return tasks


def load_tasks(data_file: str | Path) -> list[Task]:
    """Load tasks from JSON, returning an empty list when the file is absent."""
    path = Path(data_file)
    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as error:
        raise TaskDataError(f"invalid JSON in '{path}': {error.msg}") from error
    except OSError as error:
        raise TaskDataError(f"could not read '{path}': {error}") from error

    return _validate_tasks(data)


def save_tasks(data_file: str | Path, tasks: list[Task]) -> None:
    """Validate and write tasks as indented JSON."""
    path = Path(data_file)
    validated_tasks = _validate_tasks(tasks)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as file:
            json.dump(validated_tasks, file, indent=2)
            file.write("\n")
    except OSError as error:
        raise TaskDataError(f"could not write '{path}': {error}") from error


def add_task(tasks: list[Task], title: str) -> Task:
    """Append a task and return it, rejecting blank titles."""
    clean_title = title.strip()
    if not clean_title:
        raise ValueError("task title cannot be empty")

    next_id = max((task["id"] for task in tasks), default=0) + 1
    task = {"id": next_id, "title": clean_title, "completed": False}
    tasks.append(task)
    return task


def _get_task(tasks: list[Task], task_id: int) -> Task:
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise TaskNotFoundError(f"task #{task_id} was not found")


def complete_task(tasks: list[Task], task_id: int) -> tuple[Task, bool]:
    """Mark a task complete and return it with whether it changed."""
    task = _get_task(tasks, task_id)
    changed = not task["completed"]
    task["completed"] = True
    return task, changed


def delete_task(tasks: list[Task], task_id: int) -> Task:
    """Remove and return a task by ID."""
    task = _get_task(tasks, task_id)
    tasks.remove(task)
    return task


def format_tasks(tasks: list[Task]) -> str:
    """Format tasks for display, including a helpful empty-state message."""
    if not tasks:
        return "No tasks yet. Add one with: python task_manager.py add \"Your task\""

    return "\n".join(
        f"[{'x' if task['completed'] else ' '}] #{task['id']} {task['title']}"
        for task in tasks
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="task-manager",
        description="Manage a personal to-do list saved in a local JSON file.",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    add_parser = commands.add_parser("add", help="Add a task")
    add_parser.add_argument("title", nargs="+", help="Task title")

    commands.add_parser("list", help="List all tasks")

    complete_parser = commands.add_parser("complete", help="Mark a task complete")
    complete_parser.add_argument("task_id", type=int, help="ID of the task")

    delete_parser = commands.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("task_id", type=int, help="ID of the task")
    return parser


def main(argv: list[str] | None = None, data_file: str | Path | None = None) -> int:
    """Run the CLI and return an exit status."""
    args = build_parser().parse_args(argv)
    path = Path(data_file) if data_file is not None else default_data_file()

    try:
        tasks = load_tasks(path)
        if args.command == "add":
            task = add_task(tasks, " ".join(args.title))
            save_tasks(path, tasks)
            print(f"Added task #{task['id']}: {task['title']}")
        elif args.command == "list":
            print(format_tasks(tasks))
        elif args.command == "complete":
            task, changed = complete_task(tasks, args.task_id)
            if changed:
                save_tasks(path, tasks)
                print(f"Completed task #{task['id']}: {task['title']}")
            else:
                print(f"Task #{task['id']} is already complete.")
        elif args.command == "delete":
            task = delete_task(tasks, args.task_id)
            save_tasks(path, tasks)
            print(f"Deleted task #{task['id']}: {task['title']}")
    except (TaskDataError, TaskNotFoundError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
