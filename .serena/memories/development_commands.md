# Development Commands

## General Commands
- **Git:** Standard `git` commands (`git status`, `git diff HEAD`, `git add`, `git commit`, `git log`).
- **File System:** Standard Linux commands (`ls`, `cd`, `grep`, `find`).

## Project-Specific Commands
- **Run Application:** `uv run app2` (runs the main application script defined in `pyproject.toml`).
- **Install/Sync Dependencies:** `uv sync`
- **Add Dependency:** `uv add <package_name>`
- **Remove Dependency:** `uv remove <package_name>`
- **Run Tests:** `uv run pytest`
- **Run Linter/Formatter:** `uv run ruff check .` and `uv run ruff format .`
- **Run Type Checker:** `uv run mypy .`