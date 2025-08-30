run_server:
	uv run src/api.py

run_tests:
	uv run pytest

refactor:
	uv run black src/
	uv run isort .