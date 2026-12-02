# AI usage disclosure

I used Copilot, an AI assistant in VS Code, while developing this project. I chose the task-manager/habit-tracker direction; the assistant helped scope it as a small task manager, implement the Python commands and JSON persistence, draft tests and project documentation, and configure GitHub Actions.

The assistant also read the course capstone requirements and inspected the starter repository, which initially contained only a placeholder README. It proposed a local JSON file with add, list, complete, and delete commands. The assistant ran the complete pytest suite and exercised the CLI commands; all checks passed. This is useful evidence that the specified behavior works, but it does not prove that every design choice is ideal or that I understand every line. I still need to personally review the code and be prepared to explain and maintain it.

In this development session, the first complete test run passed, so there was no failing-test-driven correction to report. I should still manually review the code, especially how malformed task files are reported, and confirm the installation and examples on my own machine before submission.

Next time, I would first write down expected command behavior and data-file edge cases, then implement and test one feature at a time. That would make it easier to distinguish my own decisions from AI-generated suggestions and to catch misunderstandings earlier.
