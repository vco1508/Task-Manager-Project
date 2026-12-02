# Task Manager CLI

Task Manager CLI is a small command-line tool for keeping a personal to-do list in a local JSON file. Add tasks, review what is still open, mark work complete, and remove tasks you no longer need. It uses only the Python standard library at runtime, so your task data stays on your computer and the program works offline.

Tasks have a numeric ID, a title, and a completion state. The file is created automatically the first time you add a task. You can optionally choose a different data-file path with the `TASK_MANAGER_FILE` environment variable.

## Requirements

- Python 3.10 or later
- `pytest` to run the test suite

## Installation

Clone the repository and enter its folder:

```powershell
git clone https://github.com/vco1508/Tracking-Project.git
cd Tracking-Project
```

Create and activate a virtual environment, then install the development dependency:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
```

On macOS or Linux, activate the environment with `source .venv/bin/activate`.

## Usage

Run commands with `python task_manager.py`. Tasks are saved by default to `~/.task-manager/tasks.json`.

Add a task:

```text
> python task_manager.py add "Review lecture notes"
Added task #1: Review lecture notes
```

List tasks:

```text
> python task_manager.py list
[ ] #1 Review lecture notes
```

Mark a task complete and remove a task:

```text
> python task_manager.py complete 1
Completed task #1: Review lecture notes
> python task_manager.py delete 1
Deleted task #1: Review lecture notes
```

Other useful examples:

```powershell
python task_manager.py list
python task_manager.py add "Submit project"
python task_manager.py complete 2
```

Set an alternate storage path for one PowerShell session:

```powershell
$env:TASK_MANAGER_FILE = ".\my-tasks.json"
python task_manager.py list
```

Missing task IDs and unreadable or invalid task data produce an error message on standard error and a non-zero exit status. An empty list reports that there are no tasks yet.

## Tests

Install the development dependency as described above, then run:

```powershell
python -m pytest
```

The tests cover persistence, adding tasks, completion, deletion, empty lists, invalid data, and CLI behavior.

## Known limitations and future ideas

- This is a single-user, local-file application; it does not synchronize data between devices.
- Tasks do not currently include due dates, priorities, categories, or search.
- The JSON file is intended for use by this program rather than concurrent editors.
