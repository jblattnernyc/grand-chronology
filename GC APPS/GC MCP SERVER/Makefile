# Grand Chronology MCP Server Makefile
#
# Local, conservative commands for running and checking the read-only MCP
# server over the Grand Chronology SQLite index.

SHELL := /bin/zsh
.DEFAULT_GOAL := help

PYTHON ?= python3
RUFF ?= ruff
MYPY ?= mypy

APP_DIR := $(CURDIR)
ENTRY := $(APP_DIR)/run_gc_mcp_server.py
SRC_DIR := $(APP_DIR)/src
REQUIREMENTS := $(APP_DIR)/requirements.txt
DOCS := AGENTS.md README.md USER_GUIDE.md CHANGELOG.md

.PHONY: help
help: ## Show available GC MCP Server targets.
	@printf "Grand Chronology MCP Server\n\n"
	@printf "Usage:\n  make <target>\n\n"
	@printf "Targets:\n"
	@awk 'BEGIN {FS = ":.*## "}; /^[A-Za-z0-9_.-]+:.*## / {printf "  %-18s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

.PHONY: run
run: ## Run the MCP server over stdio.
	@"$(PYTHON)" "$(ENTRY)"

.PHONY: run-http
run-http: ## Run the MCP server with Streamable HTTP transport.
	@"$(PYTHON)" "$(ENTRY)" --transport streamable-http

.PHONY: paths-check
paths-check: ## Confirm MCP server source and documentation files exist.
	@test -f "$(ENTRY)"
	@test -f "$(REQUIREMENTS)"
	@test -f "$(APP_DIR)/pyproject.toml"
	@test -d "$(SRC_DIR)/gc_mcp_server"
	@test -f "$(SRC_DIR)/gc_mcp_server/__main__.py"
	@test -f "$(SRC_DIR)/gc_mcp_server/database.py"
	@test -f "$(SRC_DIR)/gc_mcp_server/source_integrity.py"
	@test -f "$(APP_DIR)/AGENTS.md"
	@test -f "$(APP_DIR)/README.md"
	@test -f "$(APP_DIR)/USER_GUIDE.md"
	@test -f "$(APP_DIR)/CHANGELOG.md"
	@printf "GC MCP Server paths are present.\n"

.PHONY: python-check
python-check: ## Compile-check MCP server Python source without starting the server.
	@"$(PYTHON)" -m py_compile "$(ENTRY)"
	@find "$(SRC_DIR)" -name "*.py" -print0 | xargs -0 "$(PYTHON)" -m py_compile
	@find "$(APP_DIR)/tests" -name "*.py" -print0 | xargs -0 "$(PYTHON)" -m py_compile
	@printf "GC MCP Server Python compile check passed.\n"

.PHONY: docs-check
docs-check: ## Check MCP server documentation for known stale strings.
	@command -v rg >/dev/null
	@printf "Checking GC MCP Server documentation for stale strings...\n"
	@! rg -n 'SUPPLEMANTARY|Documents/AI/GRAND CHRONOLOGY|GC APPS/GC VERIFIER/gc_verify_v2\.py|edit_transcript|delete_transcript|rename_transcript' $(DOCS)
	@! rg -n 'mcp==1\.28\.0|session_file_count: [0-9]+' README.md USER_GUIDE.md
	@printf "GC MCP Server documentation string check passed.\n"

.PHONY: lint
lint: ## Run Ruff without creating a repository cache.
	@PYTHONPATH="$(SRC_DIR)" "$(RUFF)" check --no-cache "$(ENTRY)" "$(SRC_DIR)" tests

.PHONY: type-check
type-check: ## Run mypy without creating an incremental cache.
	@MYPYPATH="$(SRC_DIR)" "$(MYPY)" --no-incremental "$(ENTRY)" "$(SRC_DIR)" tests

.PHONY: test
test: ## Run unit, registration, and stdio integration tests; MCP tests skip if unavailable.
	@PYTHONPATH="$(SRC_DIR)" "$(PYTHON)" -m unittest discover -s tests

.PHONY: check
check: paths-check docs-check python-check lint type-check test ## Run non-destructive MCP server checks.
	@printf "Grand Chronology MCP Server checks completed.\n"

.PHONY: clean-preview
clean-preview: ## List disposable local cache files that clean would remove.
	@find "$(APP_DIR)" \( -path "$(APP_DIR)/.venv" -o -path "$(APP_DIR)/venv" \) -prune -o \( -name ".DS_Store" -o -name "__pycache__" -o -name "*.pyc" -o -name "*.pyo" -o -name ".pytest_cache" -o -name ".mypy_cache" -o -name ".ruff_cache" -o -name "*.egg-info" \) -print

.PHONY: clean
clean: ## Remove disposable local Finder, Python, and packaging cache files.
	@find "$(APP_DIR)" \( -path "$(APP_DIR)/.venv" -o -path "$(APP_DIR)/venv" \) -prune -o -name ".DS_Store" -exec rm -f {} +
	@find "$(APP_DIR)" \( -path "$(APP_DIR)/.venv" -o -path "$(APP_DIR)/venv" \) -prune -o -name "__pycache__" -type d -exec rm -rf {} +
	@find "$(APP_DIR)" \( -path "$(APP_DIR)/.venv" -o -path "$(APP_DIR)/venv" \) -prune -o \( -name "*.pyc" -o -name "*.pyo" \) -exec rm -f {} +
	@find "$(APP_DIR)" \( -path "$(APP_DIR)/.venv" -o -path "$(APP_DIR)/venv" \) -prune -o \( -name ".pytest_cache" -o -name ".mypy_cache" -o -name ".ruff_cache" -o -name "*.egg-info" \) -type d -exec rm -rf {} +
	@printf "GC MCP Server disposable cache files removed.\n"
