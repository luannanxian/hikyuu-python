.PHONY: help install install-dev test test-all lint format type-check clean docs

help:
	@echo "Available commands:"
	@echo "  install      Install package"
	@echo "  install-dev  Install package with dev dependencies"
	@echo "  test         Run tests"
	@echo "  test-all     Run tests on all Python versions"
	@echo "  lint         Run linting checks"
	@echo "  format       Format code"
	@echo "  type-check   Run type checking"
	@echo "  clean        Clean build artifacts"
	@echo "  docs         Build documentation"

install:
	pip install -e .

install-dev:
	pip install -e ".[dev]"
	pip install -r requirements-dev.txt

test:
	pytest

test-all:
	tox

lint:
	black --check --diff hikyuu_pure tests
	isort --check-only --diff hikyuu_pure tests
	flake8 hikyuu_pure tests

format:
	black hikyuu_pure tests
	isort hikyuu_pure tests

type-check:
	mypy hikyuu_pure

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf .tox/
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/
	rm -rf htmlcov/
	find . -type d -name __pycache__ -delete
	find . -type f -name "*.pyc" -delete

docs:
	sphinx-build -b html docs docs/_build/html