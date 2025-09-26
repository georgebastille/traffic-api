# Repository Guidelines

## Project Structure & Module Organization
Source code lives at the repository root: `traffic_checker.py` exposes the CLI and reusable `TrafficChecker` class, while `example.py` and `demo.py` demonstrate scripted and interactive usage. Configuration sits in `pyproject.toml` (tooling, dependencies) and `.env.example` (API key template). Add automated tests under `tests/` mirroring module names; test fixtures can import helpers from `traffic_checker` directly.

## Build, Test, and Development Commands
Use `uv sync --extra dev` to create the virtual environment with tooling. Run the CLI locally via `uv run traffic_checker.py "Origin" "Destination"`. Execute quick smoke checks with `uv run demo.py` when an API key is unavailable. Format and lint with `uv run black .` and `uv run flake8`. Enforce typing using `uv run mypy traffic_checker.py`. Test suites run through `uv run pytest` or `uv run pytest tests/test_traffic_checker.py` for targeted cases.

## Coding Style & Naming Conventions
We target Python 3.9+ and rely on Black (line length 88). Keep imports sorted logically, prefer explicit module imports, and annotate public functions with precise types. Use `snake_case` for functions, variables, and module-level constants, reserving `PascalCase` for classes. Flag optional dependencies or experimental APIs in docstrings and guard blocks with clear comments.

## Testing Guidelines
Pytest is configured via `pyproject.toml`; name files `test_*.py` and group scenarios inside `Test*` classes when stateful fixtures help readability. Mock Google Maps responses to avoid quota consumption and make tests deterministic. Strive for high coverage on request parsing and response formatting; add regression tests whenever altering CLI flags or error handling. Run `uv run pytest --maxfail=1 --disable-warnings -q` before submitting.

## Commit & Pull Request Guidelines
Existing history favors short, descriptive titles (e.g., "Script to pull travel time"); keep future commits imperative and under ~70 characters, expanding detail in the body when needed. Reference related issues with `Fixes #ID` where applicable. For pull requests, include a summary of behavior changes, local test results, and screenshots or sample output when CLI formatting shifts. Confirm secrets stay out of diffs and note any follow-up chores in a checklist.

## Security & Configuration Tips
Never check real API keys into the repo; rely on `.env` or environment variables instead. Document new required settings inside `.env.example` and mention them in the README. When adding third-party calls, prefer dependency injection so callers can supply fakes during testing and enforcement scans remain simple.
