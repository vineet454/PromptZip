# Makefile for PromptZip development

.PHONY: help install dev-install test lint format clean build

help:
	@echo "PromptZip Development Commands"
	@echo "=============================="
	@echo "make install      - Install the package"
	@echo "make dev-install  - Install with development dependencies"
	@echo "make test         - Run tests"
	@echo "make lint         - Run linting"
	@echo "make format       - Format code"
	@echo "make clean        - Clean build artifacts"
	@echo "make build        - Build distribution packages"

install:
	pip install -e .

dev-install:
	pip install -e .
	pip install -r requirements-dev.txt

test:
	python -m pytest tests/ -v --cov=promptzip

lint:
	python -m flake8 promptzip tests
	python -m black --check promptzip tests
	python -m isort --check-only promptzip tests

format:
	python -m black promptzip tests
	python -m isort promptzip tests

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf .pytest_cache/
	rm -rf .coverage
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

build: clean
	python -m build
	@echo "Build complete! Files in dist/"

.DEFAULT_GOAL := help
