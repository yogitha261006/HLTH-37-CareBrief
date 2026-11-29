.PHONY: setup test lint run evaluate reproduce demo clean help

PYTHON := python3
PIP := pip3
PYTEST := pytest
RUFF := ruff

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

setup: ## Set up the development environment
	$(PIP) install -e ".[dev]"
	$(PYTHON) -m spacy download en_core_web_sm || true
	cp -n .env.example .env 2>/dev/null || true
	@echo "✅ Setup complete"

setup-fixture: ## Build synthetic development fixture
	$(PYTHON) scripts/build_fixture.py
	@echo "✅ Fixture built"

test: ## Run all tests
	$(PYTEST) tests/ -v --tb=short -x

test-unit: ## Run unit tests only
	$(PYTEST) tests/unit/ -v --tb=short -m unit

test-integration: ## Run integration tests only
	$(PYTEST) tests/integration/ -v --tb=short -m integration

test-system: ## Run system tests only
	$(PYTEST) tests/system/ -v --tb=short -m system

test-negative: ## Run negative tests (NT-1 to NT-5)
	$(PYTEST) tests/negative/ -v --tb=short -m negative

test-cov: ## Run tests with coverage
	$(PYTEST) tests/ -v --cov=src --cov-report=html --cov-report=term-missing

lint: ## Run linting
	$(RUFF) check src/ tests/
	$(RUFF) format --check src/ tests/

format: ## Format code
	$(RUFF) format src/ tests/
	$(RUFF) check --fix src/ tests/

run: ## Run the API server
	$(PYTHON) -m uvicorn src.api.main:app --host 0.0.0.0 --port 8000 --reload

run-o2: ## Run O2 reference system
	$(PYTHON) scripts/run_o2.py --config configs/o2.yaml

run-o3: ## Run O3 patient instruction system
	$(PYTHON) scripts/run_o3.py --config configs/o3.yaml

evaluate: ## Run full KPI evaluation
	$(PYTHON) scripts/evaluate.py --config configs/evaluation.yaml

negative-tests: ## Run negative test scenarios
	$(PYTHON) scripts/run_negative_tests.py

demo: ## Run the demonstration
	$(PYTHON) scripts/run_demo.py

reproduce: ## Reproduce all results from scratch
	$(PYTHON) scripts/reproduce_all.py

frontend-install: ## Install frontend dependencies
	cd frontend && npm install

frontend-dev: ## Run frontend development server
	cd frontend && npm run dev

docker-build: ## Build Docker image
	docker-compose build

docker-run: ## Run with Docker Compose
	docker-compose up

clean: ## Clean generated artifacts
	rm -rf artifacts/metrics/* artifacts/predictions/* artifacts/logs/* artifacts/reports/*
	rm -rf data/processed/*
	rm -rf __pycache__ .pytest_cache .ruff_cache .mypy_cache
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	@echo "✅ Cleaned"
