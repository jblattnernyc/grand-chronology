# Grand Chronology Verifier Makefile
#
# Local, conservative commands for running, checking, and packaging the
# Grand Chronology Verifier application.

SHELL := /bin/zsh
.DEFAULT_GOAL := help

PYTHON ?= python3

APP_DIR := $(CURDIR)
ENTRY := $(APP_DIR)/gc_verifier.py
BUILDER_DIR := $(APP_DIR)/GC VERIFIER BUILDER

DOCS := AGENTS.md README.md USER_GUIDE.md CHANGELOG.md

.PHONY: help
help: ## Show available Verifier targets.
	@printf "Grand Chronology Verifier Makefile\n\n"
	@printf "Usage:\n  make <target>\n\n"
	@printf "Targets:\n"
	@awk 'BEGIN {FS = ":.*## "}; /^[A-Za-z0-9_.-]+:.*## / {printf "  %-18s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

.PHONY: run
run: ## Launch Grand Chronology Verifier from source.
	@"$(PYTHON)" "$(ENTRY)"

.PHONY: paths-check
paths-check: ## Confirm Verifier source, documentation, and builder scripts exist.
	@test -f "$(ENTRY)"
	@test -f "$(APP_DIR)/requirements.txt"
	@test -f "$(APP_DIR)/AGENTS.md"
	@test -f "$(APP_DIR)/README.md"
	@test -f "$(APP_DIR)/USER_GUIDE.md"
	@test -f "$(APP_DIR)/CHANGELOG.md"
	@test -d "$(BUILDER_DIR)"
	@test -x "$(BUILDER_DIR)/build_all.sh"
	@test -x "$(BUILDER_DIR)/build_mac_app_pyinstaller.sh"
	@test -x "$(BUILDER_DIR)/build_dmg.sh"
	@test -x "$(BUILDER_DIR)/clean_old_builds.sh"
	@test -x "$(BUILDER_DIR)/release_metadata.sh"
	@test -x "$(BUILDER_DIR)/verify_release_metadata.sh"
	@test -f "$(BUILDER_DIR)/Grand Chronology Verifier.spec"
	@printf "Verifier paths are present.\n"

.PHONY: python-check
python-check: ## Compile the Verifier Python source without launching the GUI.
	@"$(PYTHON)" -m py_compile "$(ENTRY)"
	@printf "Verifier Python compile check passed.\n"

.PHONY: test
test: ## Run focused Verifier regression tests.
	@"$(PYTHON)" -m unittest test_gc_verifier.py

.PHONY: docs-check
docs-check: ## Check Verifier documentation for known stale strings.
	@command -v rg >/dev/null
	@printf "Checking Verifier documentation for stale strings...\n"
	@! rg -n 'SUPPLEMANTARY|Documents/AI/GRAND CHRONOLOGY|GC APPS/GC VERIFIER/gc_verify_v2\.py' $(DOCS)
	@printf "Verifier documentation string check passed.\n"

.PHONY: release-metadata-check
release-metadata-check: ## Confirm source, builder, package, and documentation release metadata agree.
	@"$(BUILDER_DIR)/verify_release_metadata.sh"

.PHONY: check
check: paths-check docs-check python-check test release-metadata-check ## Run non-destructive Verifier checks.
	@printf "Grand Chronology Verifier checks completed.\n"

.PHONY: build
build: ## Build the Verifier app and DMG through the existing builder script.
	@cd "$(BUILDER_DIR)" && ./build_all.sh

.PHONY: build-app
build-app: ## Build only the Verifier .app bundle through the existing builder script.
	@cd "$(BUILDER_DIR)" && ./build_mac_app_pyinstaller.sh

.PHONY: build-dmg
build-dmg: ## Build only the Verifier DMG through the existing builder script.
	@cd "$(BUILDER_DIR)" && ./build_dmg.sh

.PHONY: version
version: ## Print the active Verifier application version.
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
	@printf "Verifier disposable cache files removed.\n"
