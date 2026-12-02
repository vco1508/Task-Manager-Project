import json

import pytest

from task_manager import (
    TaskDataError,
    TaskNotFoundError,
    add_task,
    complete_task,
    delete_task,
    format_tasks,
    load_tasks,
    main,
    save_tasks,
)


def test_missing_file_loads_as_empty_list(tmp_path):
    assert load_tasks(tmp_path / "missing.json") == []


def test_add_task_trims_title_and_assigns_next_id():
    tasks = [{"id": 3, "title": "Existing", "completed": True}]

    task = add_task(tasks, "  New task  ")

    assert task == {"id": 4, "title": "New task", "completed": False}
    assert tasks[-1] is task


def test_add_task_rejects_blank_title():
    with pytest.raises(ValueError, match="cannot be empty"):
        add_task([], "   ")


def test_tasks_round_trip_to_json(tmp_path):
    path = tmp_path / "nested" / "tasks.json"
    tasks = [add_task([], "Write tests")]

    save_tasks(path, tasks)

    assert load_tasks(path) == tasks
    assert json.loads(path.read_text(encoding="utf-8")) == tasks


def test_complete_task_marks_task_and_reports_repeat():
    tasks = [add_task([], "Study")]

    task, changed = complete_task(tasks, 1)
    repeated_task, changed_again = complete_task(tasks, 1)

    assert task["completed"] is True
    assert changed is True
    assert repeated_task is task
    assert changed_again is False


def test_missing_task_operations_raise_clear_error():
    with pytest.raises(TaskNotFoundError, match="task #7"):
        complete_task([], 7)
    with pytest.raises(TaskNotFoundError, match="task #7"):
        delete_task([], 7)


def test_delete_task_removes_and_returns_task():
    task = add_task([], "Discard")
    tasks = [task]

    removed = delete_task(tasks, task["id"])

    assert removed is task
    assert tasks == []


def test_format_tasks_displays_completion_state():
    tasks = [
        {"id": 1, "title": "Open task", "completed": False},
        {"id": 2, "title": "Finished task", "completed": True},
    ]

    assert format_tasks(tasks) == "[ ] #1 Open task\n[x] #2 Finished task"


def test_corrupt_json_is_reported(tmp_path):
    path = tmp_path / "tasks.json"
    path.write_text("{bad json", encoding="utf-8")

    with pytest.raises(TaskDataError, match="invalid JSON"):
        load_tasks(path)


def test_cli_add_list_complete_delete(tmp_path, capsys):
    path = tmp_path / "tasks.json"

    assert main(["add", "Finish", "project"], path) == 0
    assert "Added task #1: Finish project" in capsys.readouterr().out

    assert main(["list"], path) == 0
    assert "[ ] #1 Finish project" in capsys.readouterr().out

    assert main(["complete", "1"], path) == 0
    assert "Completed task #1" in capsys.readouterr().out

    assert main(["delete", "1"], path) == 0
    assert "Deleted task #1" in capsys.readouterr().out


def test_cli_missing_task_returns_error(tmp_path, capsys):
    assert main(["complete", "42"], tmp_path / "tasks.json") == 1
    assert "task #42 was not found" in capsys.readouterr().err
