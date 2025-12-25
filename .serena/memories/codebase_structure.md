# Codebase Structure

The project root is `app2/`.

- **`.venv/`**: Python virtual environment.
- **`conductor/`**: Project documentation and guidelines, including `product.md`, `tech-stack.md`, `workflow.md`, `tracks.md`, and `code_styleguides/python.md`.
- **`.git/`**: Git version control repository.
- **`src/app2/`**: Contains the main application source code for the `app2` project.
- **`simple_game_app/`**: An additional application directory, potentially an example or a previous iteration, containing its own `requirements.txt`, `rxconfig.py`, and Python source code under `simple_game_app/`.
- **`uv.lock`**: Dependency lock file managed by `uv`.
- **`pyproject.toml`**: Project configuration file, defining dependencies, build system, and project scripts.
- **`README.md`**: Project overview and basic information.
- **`GEMINI.md`**: Gemini-specific configuration and instructions.
- **`.gitignore`**: Specifies files and directories to be ignored by Git.
- **`.python-version`**: Specifies the Python version to be used (e.g., by `uv` or `pyenv`).