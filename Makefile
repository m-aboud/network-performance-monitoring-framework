.PHONY: install test lint format demo lab-up lab-down package

install:
	python -m pip install --upgrade pip
	pip install -e .[dev]

test:
	pytest

lint:
	ruff check .
	mypy netperfmon

format:
	ruff check --fix .
	ruff format .

demo:
	netperfmon demo --events data/demo_events.json

lab-up:
	docker compose up -d prometheus grafana node-exporter

lab-down:
	docker compose down

package:
	python -m build
