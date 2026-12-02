# Project guide for contributors and agents

## Project

Task Manager CLI is a Python command-line to-do list that persists tasks to a local JSON file. Keep its behavior simple, offline, and understandable to a new Python learner.

## Setup and commands

Use Python 3.10 or later. Install development tools with `python -m pip install -r requirements-dev.txt`.

- Run the CLI: `python task_manager.py --help`
- Run all tests: `python -m pytest`
- Run one test module: `python -m pytest tests/test_task_manager.py -v`

The default task file is `~/.task-manager/tasks.json`; `TASK_MANAGER_FILE` overrides it.

## Project layout

- `task_manager.py`: task data validation, JSON persistence, CLI parsing, and commands.
- `tests/test_task_manager.py`: behavior and edge-case tests.
- `.github/workflows/tests.yml`: test workflow for pushes and pull requests.
- `README.md`: installation, usage, examples, and limitations.
- `AI_USAGE.md`: disclosure of AI assistance for this project.

## Conventions

- Prefer standard-library code for runtime features; keep dependencies minimal.
- Use clear snake_case names, type hints for public functions, and focused functions.
- Keep user-facing errors actionable and write errors to standard error.
- Add or update tests when behavior changes. Do not weaken tests to make an implementation pass.
- Use concise commit subjects in the repository's existing style, such as `Add task completion command`.
- Preserve the JSON schema (`id`, `title`, `completed`) unless a deliberate migration is designed and documented.

## Important constraints

- Do not commit virtual environments, generated caches, local task data, or secrets.
- Do not silently discard malformed task data; report it so the user can recover it.
- Keep the app offline and local unless the project owner explicitly approves a scope change.
