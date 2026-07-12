# Grand Chronology NLP Makefile
#
# Local, conservative commands for running and checking the GC NLP command-line
# application and its environment definitions.

SHELL := /bin/zsh
.DEFAULT_GOAL := help

PYTHON ?= python3
MAMBA ?= mamba

APP_DIR := $(CURDIR)
ENTRY := $(APP_DIR)/gc_nlp.py
ENVIRONMENT := $(APP_DIR)/environment.yml
REQUIREMENTS := $(APP_DIR)/requirements.txt
TESTS := $(APP_DIR)/test_gc_nlp.py

DOCS := AGENTS.md README.md USER_GUIDE.md CHANGELOG.md

.PHONY: help
help: ## Show available GC NLP targets.
	@printf "Grand Chronology NLP Makefile\n\n"
	@printf "Usage:\n  make <target>\n\n"
	@printf "Targets:\n"
	@awk 'BEGIN {FS = ":.*## "}; /^[A-Za-z0-9_.-]+:.*## / {printf "  %-18s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

.PHONY: run
run: ## Launch GC NLP from source.
	@"$(PYTHON)" "$(ENTRY)"

.PHONY: paths-check
paths-check: ## Confirm GC NLP source, documentation, and environment files exist.
	@test -f "$(ENTRY)"
	@test -f "$(ENVIRONMENT)"
	@test -f "$(REQUIREMENTS)"
	@test -f "$(TESTS)"
	@test -f "$(APP_DIR)/AGENTS.md"
	@test -f "$(APP_DIR)/README.md"
	@test -f "$(APP_DIR)/USER_GUIDE.md"
	@test -f "$(APP_DIR)/CHANGELOG.md"
	@printf "GC NLP paths are present.\n"

.PHONY: env-check
env-check: ## Validate that GC NLP environment definitions are present and named correctly.
	@grep -q '^name: gc-nlp$$' "$(ENVIRONMENT)"
	@test -s "$(REQUIREMENTS)"
	@if command -v "$(MAMBA)" >/dev/null; then printf "mamba is available for GC NLP environment management.\n"; else printf "mamba was not found; environment files were checked without creating an environment.\n"; fi

.PHONY: python-check
python-check: ## Compile the GC NLP Python source without starting an interactive session.
	@"$(PYTHON)" -m py_compile "$(ENTRY)" "$(TESTS)"
	@printf "GC NLP Python compile check passed.\n"

.PHONY: test
test: ## Run the focused GC NLP parser, retrieval, citation, and model-mode tests.
	@"$(PYTHON)" -m unittest -v test_gc_nlp.py

.PHONY: docs-check
docs-check: ## Check GC NLP documentation for known stale strings.
	@command -v rg >/dev/null
	@printf "Checking GC NLP documentation for stale strings...\n"
	@! rg -n 'SUPPLEMANTARY|Documents/AI/GRAND CHRONOLOGY|GC APPS/GC VERIFIER/gc_verify_v2\.py' $(DOCS)
	@printf "GC NLP documentation string check passed.\n"

.PHONY: check
check: paths-check env-check docs-check python-check test ## Run non-destructive GC NLP checks and tests.
	@printf "Grand Chronology NLP checks completed.\n"

.PHONY: clean-preview
clean-preview: ## List disposable local cache files that clean would remove.
	@find "$(APP_DIR)" \( -path "$(APP_DIR)/.venv" -o -path "$(APP_DIR)/venv" -o -path "$(APP_DIR)/models" \) -prune -o \( -name ".DS_Store" -o -name "__pycache__" -o -name "*.pyc" -o -name "*.pyo" -o -name ".pytest_cache" -o -name ".mypy_cache" -o -name ".ruff_cache" \) -print

.PHONY: clean
clean: ## Remove disposable local Finder and Python cache files outside environment and model directories.
	@find "$(APP_DIR)" \( -path "$(APP_DIR)/.venv" -o -path "$(APP_DIR)/venv" -o -path "$(APP_DIR)/models" \) -prune -o -name ".DS_Store" -exec rm -f {} +
	@find "$(APP_DIR)" \( -path "$(APP_DIR)/.venv" -o -path "$(APP_DIR)/venv" -o -path "$(APP_DIR)/models" \) -prune -o -name "__pycache__" -type d -exec rm -rf {} +
	@find "$(APP_DIR)" \( -path "$(APP_DIR)/.venv" -o -path "$(APP_DIR)/venv" -o -path "$(APP_DIR)/models" \) -prune -o \( -name "*.pyc" -o -name "*.pyo" \) -exec rm -f {} +
	@find "$(APP_DIR)" \( -path "$(APP_DIR)/.venv" -o -path "$(APP_DIR)/venv" -o -path "$(APP_DIR)/models" \) -prune -o \( -name ".pytest_cache" -o -name ".mypy_cache" -o -name ".ruff_cache" \) -type d -exec rm -rf {} +
	@printf "GC NLP disposable cache files removed.\n"
