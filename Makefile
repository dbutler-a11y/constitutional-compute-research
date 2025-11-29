.PHONY: reproduce eval dashboard install clean test setup help

# Default target
help: ## Show this help message
	@echo "Constitutional Compute Research Framework"
	@echo "========================================"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

setup: ## Initial project setup and dependency installation
	python3 -m pip install --upgrade pip
	python3 -m pip install -r requirements.txt
	chmod +x eval/run.py
	@echo "Setup complete. Run 'make dashboard' to start the local server."

install: setup ## Alias for setup

reproduce: ## End-to-end reproducibility smoke test
	@echo "=== REPRODUCIBILITY CHECK ==="
	@echo "Python version:"
	@python3 -V
	@echo "Creating artifacts directory..."
	@mkdir -p artifacts
	@echo "Capturing environment..."
	python3 -m pip freeze > artifacts/pip-freeze.txt
	@echo "Running evaluation smoke test..."
	python3 eval/run.py --provider market --workload infer_llm --replicas 2 --seed 1337 --out artifacts/smoke-test.jsonl
	@echo "Environment captured in artifacts/pip-freeze.txt"
	@echo "Results in artifacts/smoke-test.jsonl"
	@wc -l artifacts/smoke-test.jsonl

eval: ## Run full evaluation matrix
	@echo "=== FULL EVALUATION MATRIX ==="
	@mkdir -p artifacts
	python3 eval/run.py --provider aws,spot,market --workload train_small,infer_llm,batch_processing --replicas 5 --seed 1337 --out artifacts/results.jsonl
	@echo "Full results in artifacts/results.jsonl"
	@wc -l artifacts/results.jsonl

eval-quick: ## Run quick evaluation for testing
	@echo "=== QUICK EVALUATION ==="
	@mkdir -p artifacts  
	python3 eval/run.py --provider aws,spot --workload infer_llm --replicas 2 --seed 42 --out artifacts/quick-results.jsonl

dashboard: ## Start local FastAPI dashboard server
	@echo "=== STARTING DASHBOARD ==="
	@echo "Dashboard will be available at: http://127.0.0.1:8000"
	@echo "Press Ctrl+C to stop"
	python3 -m uvicorn app:app --reload --port 8000 --host 127.0.0.1

dashboard-prod: ## Start dashboard in production mode
	python3 -m uvicorn app:app --port 8000 --host 0.0.0.0 --workers 2

test-dashboard: ## Test dashboard functionality with sample data
	@echo "=== TESTING DASHBOARD ==="
	@echo "Starting dashboard in background..."
	@python3 -m uvicorn app:app --port 8001 --host 127.0.0.1 &
	@sleep 3
	@echo "Posting sample experiment..."
	@python3 -c "import requests; import json; \
	payload = {'project': 'test-project', 'phase': 'Validate', \
	'scores': {'rigor': 4, 'repro': 3, 'safety': 4, 'reliability': 3, 'efficiency': 3, 'delivery': 4, 'impact': 3}, \
	'notes': 'Dashboard functionality test'}; \
	resp = requests.post('http://127.0.0.1:8001/api/experiment', json=payload); \
	print('Response:', resp.json())"
	@sleep 1
	@echo "Fetching experiments..."
	@curl -s http://127.0.0.1:8001/api/experiments | python3 -m json.tool
	@echo "Stopping test server..."
	@pkill -f "uvicorn app:app --port 8001" || true
	@echo "Dashboard test complete!"

clean: ## Clean generated files and artifacts
	rm -rf artifacts/
	rm -f dashboard.sqlite3
	rm -rf __pycache__/
	rm -rf .pytest_cache/
	find . -name "*.pyc" -delete
	find . -name "*.pyo" -delete

test: ## Run all tests
	@echo "=== RUNNING TESTS ==="
	python3 -m pytest tests/ -v || echo "No tests found - create tests/ directory"
	@echo "Running evaluation smoke test..."
	@make reproduce
	@echo "Running dashboard test..."
	@make test-dashboard

lint: ## Run code linting
	@echo "=== LINTING ==="
	python3 -m flake8 --max-line-length=100 --ignore=E203,W503 eval/ app.py || echo "flake8 not installed - run: pip install flake8"

format: ## Format code
	@echo "=== FORMATTING ==="
	python3 -m black --line-length 100 eval/ app.py || echo "black not installed - run: pip install black"

validate: ## Validate configuration and setup
	@echo "=== VALIDATION ==="
	@echo "Checking Python version..."
	@python3 -c "import sys; print(f'Python {sys.version}'); assert sys.version_info >= (3, 8), 'Python 3.8+ required'"
	@echo "Checking dependencies..."
	@python3 -c "import fastapi, uvicorn, pydantic, sqlite3; print('Core dependencies OK')"
	@echo "Checking file structure..."
	@test -f eval/run.py || (echo "Missing eval/run.py" && exit 1)
	@test -f app.py || (echo "Missing app.py" && exit 1)
	@test -f templates/index.html || (echo "Missing templates/index.html" && exit 1)
	@test -f docs/constitution.md || (echo "Missing constitution.md" && exit 1)
	@echo "Validation passed!"

env-export: ## Export current environment for reproducibility
	@echo "=== ENVIRONMENT EXPORT ==="
	@mkdir -p artifacts
	python3 -m pip freeze > artifacts/requirements-frozen.txt
	python3 -c "import sys, platform, os; print(f'Python: {sys.version}\\nPlatform: {platform.platform()}\\nCWD: {os.getcwd()}')" > artifacts/environment.txt
	git rev-parse HEAD > artifacts/git-commit.txt 2>/dev/null || echo "not-a-git-repo" > artifacts/git-commit.txt
	@echo "Environment exported to artifacts/"

paper-metrics: ## Extract metrics for paper from evaluation results
	@echo "=== GENERATING PAPER METRICS ==="
	@if [ -f artifacts/results.jsonl ]; then \
		python3 -c "import json; import statistics; \
		data = [json.loads(line) for line in open('artifacts/results.jsonl')]; \
		successful = [r for r in data if r['success']]; \
		print(f'Total experiments: {len(data)}'); \
		print(f'Success rate: {len(successful)/len(data)*100:.1f}%'); \
		if successful: \
			costs = [r['cost_per_gpu_hr_effective'] for r in successful if r['cost_per_gpu_hr_effective'] != float('inf')]; \
			print(f'Avg cost per GPU-hr: ${statistics.mean(costs):.2f} ± ${statistics.stdev(costs):.2f}'); \
			latencies = [r['start_latency_s'] for r in successful]; \
			print(f'Avg start latency: {statistics.mean(latencies):.1f}s ± {statistics.stdev(latencies):.1f}s'); \
		"; \
	else \
		echo "No results.jsonl found. Run 'make eval' first."; \
	fi

all: setup validate reproduce eval test ## Run complete setup and validation pipeline

# Development shortcuts
dev: setup dashboard ## Setup and start dashboard for development

quick: setup eval-quick test-dashboard ## Quick setup and test cycle

analyze: ## Run SDLC analysis and show current project status
	python3 sdlc_analyzer.py

status: analyze ## Alias for analyze