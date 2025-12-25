# On Task Completion

After completing a task, always run the following commands to ensure code quality and consistency:
1. `uv run ruff format .` (format code)
2. `uv run ruff check .` (lint code)
3. `uv run mypy .` (type check)
4. `uv run pytest` (run tests)