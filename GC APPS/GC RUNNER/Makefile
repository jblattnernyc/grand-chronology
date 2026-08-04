# Grand Chronology Runner Makefile
#
# Local, conservative commands for running, checking, and packaging the
# Grand Chronology Runner application.

SHELL := /bin/zsh
.DEFAULT_GOAL := help

PYTHON ?= python3

APP_DIR := $(CURDIR)
ENTRY := $(APP_DIR)/gc_runner.py
BUILDER_DIR := $(APP_DIR)/GC RUNNER BUILDER

DOCS := AGENTS.md README.md USER_GUIDE.md CHANGELOG.md

.PHONY: help
help: ## Show available Runner targets.
	@printf "Grand Chronology Runner Makefile\n\n"
	@printf "Usage:\n  make <target>\n\n"
	@printf "Targets:\n"
	@awk 'BEGIN {FS = ":.*## "}; /^[A-Za-z0-9_.-]+:.*## / {printf "  %-18s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

.PHONY: run
run: ## Launch Grand Chronology Runner from source.
	@"$(PYTHON)" "$(ENTRY)"

.PHONY: paths-check
paths-check: ## Confirm Runner source, documentation, and builder scripts exist.
	@test -f "$(ENTRY)"
	@test -f "$(APP_DIR)/AGENTS.md"
	@test -f "$(APP_DIR)/README.md"
	@test -f "$(APP_DIR)/USER_GUIDE.md"
	@test -f "$(APP_DIR)/CHANGELOG.md"
	@test -d "$(BUILDER_DIR)"
	@test -x "$(BUILDER_DIR)/build_all.sh"
	@test -x "$(BUILDER_DIR)/build_mac_app_pyinstaller.sh"
	@test -x "$(BUILDER_DIR)/clean_old_builds.sh"
	@test -x "$(BUILDER_DIR)/make_app_dmg.sh"
	@test -x "$(BUILDER_DIR)/release_metadata.sh"
	@test -x "$(BUILDER_DIR)/verify_release_metadata.sh"
	@test -f "$(BUILDER_DIR)/Grand Chronology Runner.spec"
	@printf "Runner paths are present.\n"

.PHONY: python-check
python-check: ## Compile the Runner Python source without launching the GUI.
	@"$(PYTHON)" -m py_compile "$(ENTRY)"
	@printf "Runner Python compile check passed.\n"

.PHONY: test
test: ## Run focused Runner regression tests.
	@"$(PYTHON)" -m unittest test_gc_runner.py

.PHONY: docs-check
docs-check: ## Check Runner documentation for known stale strings.
	@command -v rg >/dev/null
	@printf "Checking Runner documentation for stale strings...\n"
	@! rg -n 'SUPPLEMANTARY|Documents/AI/GRAND CHRONOLOGY|GC APPS/GC VERIFIER/gc_verify_v2\.py' $(DOCS)
	@printf "Runner documentation string check passed.\n"

.PHONY: release-metadata-check
release-metadata-check: ## Confirm source, builder, package, and documentation release metadata agree.
	@"$(BUILDER_DIR)/verify_release_metadata.sh"

.PHONY: check
check: paths-check docs-check python-check test release-metadata-check ## Run non-destructive Runner checks.
	@printf "Grand Chronology Runner checks completed.\n"

.PHONY: build
build: ## Build the Runner app and DMG through the existing builder script.
	@cd "$(BUILDER_DIR)" && ./build_all.sh

.PHONY: build-app
build-app: ## Build only the Runner .app bundle through the existing builder script.
	@cd "$(BUILDER_DIR)" && ./build_mac_app_pyinstaller.sh

.PHONY: build-dmg
build-dmg: ## Build only the Runner DMG from an existing .app bundle.
	@cd "$(BUILDER_DIR)" && ./make_app_dmg.sh

.PHONY: version
version: ## Print the Runner build version declared by the active builder.
	@"$(BUILDER_DIR)/release_metadata.sh"

.PHONY: clean-preview
clean-preview: ## List disposable local cache files that clean would remove.
	@find "$(APP_DIR)" \( -path "$(BUILDER_DIR)/.venv" -o -path "$(BUILDER_DIR)/build" -o -path "$(BUILDER_DIR)/dist" -o -path "$(APP_DIR)/.venv" -o -path "$(APP_DIR)/venv" \) -prune -o \( -name ".DS_Store" -o -name "__pycache__" -o -name "*.pyc" -o -name "*.pyo" -o -name ".pytest_cache" -o -name ".mypy_cache" -o -name ".ruff_cache" \) -print

.PHONY: clean
clean: ## Remove disposable local Finder and Python cache files outside build and virtual-environment directories.
	@find "$(APP_DIR)" \( -path "$(BUILDER_DIR)/.venv" -o -path "$(BUILDER_DIR)/build" -o -path "$(BUILDER_DIR)/dist" -o -path "$(APP_DIR)/.venv" -o -path "$(APP_DIR)/venv" \) -prune -o -name ".DS_Store" -exec rm -f {} +
	@find "$(APP_DIR)" \( -path "$(BUILDER_DIR)/.venv" -o -path "$(BUILDER_DIR)/build" -o -path "$(BUILDER_DIR)/dist" -o -path "$(APP_DIR)/.venv" -o -path "$(APP_DIR)/venv" \) -prune -o -name "__pycache__" -type d -exec rm -rf {} +
	@find "$(APP_DIR)" \( -path "$(BUILDER_DIR)/.venv" -o -path "$(BUILDER_DIR)/build" -o -path "$(BUILDER_DIR)/dist" -o -path "$(APP_DIR)/.venv" -o -path "$(APP_DIR)/venv" \) -prune -o \( -name "*.pyc" -o -name "*.pyo" \) -exec rm -f {} +
	@find "$(APP_DIR)" \( -path "$(BUILDER_DIR)/.venv" -o -path "$(BUILDER_DIR)/build" -o -path "$(BUILDER_DIR)/dist" -o -path "$(APP_DIR)/.venv" -o -path "$(APP_DIR)/venv" \) -prune -o \( -name ".pytest_cache" -o -name ".mypy_cache" -o -name ".ruff_cache" \) -type d -exec rm -rf {} +
	@printf "Runner disposable cache files removed.\n"
