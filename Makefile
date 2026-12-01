# Grand Chronology Makefile
#
# Root-level convenience commands for operating the Grand Chronology archive
# and its working applications. The canonical methodology remains
# GC_GUIDELINES.md.

SHELL := /bin/zsh
.DEFAULT_GOAL := help

PYTHON ?= python3
MAMBA ?= mamba

ROOT := $(CURDIR)

RUNNER_DIR := $(ROOT)/GC APPS/GC RUNNER
RUNNER := $(RUNNER_DIR)/gc_runner.py
RUNNER_BUILDER := $(RUNNER_DIR)/GC RUNNER BUILDER

VERIFIER_DIR := $(ROOT)/GC APPS/GC VERIFIER
VERIFIER := $(VERIFIER_DIR)/gc_verifier.py
VERIFIER_BUILDER := $(VERIFIER_DIR)/GC VERIFIER BUILDER

NLP_DIR := $(ROOT)/GC APPS/GC NLP
NLP := $(NLP_DIR)/gc_nlp.py
NLP_ENV := $(NLP_DIR)/environment.yml

MCP_DIR := $(ROOT)/GC APPS/GC MCP SERVER
MCP := $(MCP_DIR)/run_gc_mcp_server.py

INDEX_DIR := $(ROOT)/GC TEXT FILES/GC INDEX
INDEX_GIT_GUARD := $(INDEX_DIR)/check_git_repository.py
INDEX_TRANSITION_VALIDATOR := $(INDEX_DIR)/validate_gpt56_transition.py
INDEX_CREDENTIAL_GUARD := $(INDEX_DIR)/check_committed_credentials.py
INDEX_GIT_RECOVERY := $(INDEX_DIR)/run_git_recovery_test.py
RECOVERY_ALLOW_SOURCE_CHANGES ?= 0
export RECOVERY_EXPECTED_VISIBILITY ?= private

SKILL_DIR := $(ROOT)/skills/grand-chronology
SKILL := $(SKILL_DIR)/SKILL.md
SKILL_AGENT_CONFIG := $(SKILL_DIR)/agents/openai.yaml

DOCS := README.md GC_GUIDELINES.md AGENTS.md USER_GUIDE.md GIT_RECOVERY.md skills/grand-chronology/SKILL.md
INDEX_DOCS := \
	GC\ TEXT\ FILES/GC\ INDEX/AGENTS.md \
	GC\ TEXT\ FILES/GC\ INDEX/README.md \
	GC\ TEXT\ FILES/GC\ INDEX/USER_GUIDE.md \
	GC\ TEXT\ FILES/GC\ INDEX/CHANGELOG.md
APP_DOCS := \
	GC\ APPS/GC\ RUNNER/AGENTS.md \
	GC\ APPS/GC\ RUNNER/README.md \
	GC\ APPS/GC\ RUNNER/USER_GUIDE.md \
	GC\ APPS/GC\ RUNNER/CHANGELOG.md \
	GC\ APPS/GC\ VERIFIER/AGENTS.md \
	GC\ APPS/GC\ VERIFIER/README.md \
	GC\ APPS/GC\ VERIFIER/USER_GUIDE.md \
	GC\ APPS/GC\ VERIFIER/CHANGELOG.md \
	GC\ APPS/GC\ NLP/AGENTS.md \
	GC\ APPS/GC\ NLP/README.md \
	GC\ APPS/GC\ NLP/USER_GUIDE.md \
	GC\ APPS/GC\ NLP/CHANGELOG.md \
	GC\ APPS/GC\ MCP\ SERVER/AGENTS.md \
	GC\ APPS/GC\ MCP\ SERVER/README.md \
	GC\ APPS/GC\ MCP\ SERVER/USER_GUIDE.md \
	GC\ APPS/GC\ MCP\ SERVER/CHANGELOG.md

.PHONY: help
help: ## Show available Makefile targets.
	@printf "Grand Chronology Makefile\n\n"
	@printf "Usage:\n  make <target>\n\n"
	@printf "Targets:\n"
	@awk 'BEGIN {FS = ":.*## "}; /^[A-Za-z0-9_.-]+:.*## / {printf "  %-22s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

.PHONY: paths-check
paths-check: ## Confirm that active project files and application entry points exist.
	@test -f "$(ROOT)/README.md"
	@test -f "$(ROOT)/GC_GUIDELINES.md"
	@test -f "$(ROOT)/AGENTS.md"
	@test -f "$(ROOT)/USER_GUIDE.md"
	@test -f "$(ROOT)/GIT_RECOVERY.md"
	@test -f "$(SKILL)"
	@test -f "$(SKILL_AGENT_CONFIG)"
	@test -f "$(INDEX_DIR)/AGENTS.md"
	@test -f "$(INDEX_DIR)/README.md"
	@test -f "$(INDEX_DIR)/USER_GUIDE.md"
	@test -f "$(INDEX_DIR)/CHANGELOG.md"
	@test -f "$(INDEX_GIT_GUARD)"
	@test -f "$(INDEX_TRANSITION_VALIDATOR)"
	@test -f "$(INDEX_CREDENTIAL_GUARD)"
	@test -f "$(INDEX_GIT_RECOVERY)"
	@test -f "$(RUNNER)"
	@test -f "$(VERIFIER)"
	@test -f "$(NLP)"
	@test -f "$(MCP)"
	@test -f "$(RUNNER_DIR)/Makefile"
	@test -f "$(VERIFIER_DIR)/Makefile"
	@test -f "$(NLP_DIR)/Makefile"
	@test -f "$(MCP_DIR)/Makefile"
	@test -f "$(RUNNER_DIR)/USER_GUIDE.md"
	@test -f "$(VERIFIER_DIR)/USER_GUIDE.md"
	@test -f "$(NLP_DIR)/USER_GUIDE.md"
	@test -f "$(MCP_DIR)/USER_GUIDE.md"
	@test -d "$(RUNNER_BUILDER)"
	@test -d "$(VERIFIER_BUILDER)"
	@printf "Active project paths are present.\n"

.PHONY: docs-check
docs-check: ## Check active documentation for known misspellings and active-path drift.
	@command -v rg >/dev/null
	@printf "Checking active documentation for stale strings...\n"
	@! rg -n 'SUPPLEMANTARY|GC TEXT FILES/GPT-|GC APPS/GC VERIFIER/gc_verify_v2\.py|GC APPS/GC OPENAI EXPORT STAGER|Documents/AI/GRAND CHRONOLOGY' $(DOCS) $(INDEX_DOCS) $(APP_DOCS)
	@printf "Active documentation string check passed.\n"

.PHONY: skill-docs-check
skill-docs-check: ## Check maintained skill documentation without application or database operations.
	@"$(PYTHON)" -B "$(SKILL_DIR)/scripts/check_docs.py" --root "$(ROOT)" --skill-dir "$(SKILL_DIR)"

.PHONY: check
check: paths-check docs-check index-source-check runner-check verifier-check nlp-check mcp-check git-scope-check credential-check ## Run non-destructive project and application checks.
	@printf "Grand Chronology checks completed.\n"

.PHONY: index-help
index-help: ## Show SQLite index Makefile targets.
	@$(MAKE) -C "$(INDEX_DIR)" help

.PHONY: index-rebuild
index-rebuild: ## Rebuild the SQLite session-file index.
	@$(MAKE) -C "$(INDEX_DIR)" rebuild

.PHONY: index-validate
index-validate: ## Run standard SQLite index validation queries.
	@$(MAKE) -C "$(INDEX_DIR)" validate

.PHONY: index-check
index-check: ## Run SQLite index package, builder, and database checks.
	@$(MAKE) -C "$(INDEX_DIR)" check

.PHONY: index-source-check
index-source-check: ## Check reproducible index source without requiring the generated database.
	@$(MAKE) -C "$(INDEX_DIR)" source-check

.PHONY: index-rebuild-check
index-rebuild-check: ## Rebuild the SQLite index and run package validation.
	@$(MAKE) -C "$(INDEX_DIR)" rebuild-check

.PHONY: git-scope-check
git-scope-check: ## Reject active workspaces, invalid accessions, collisions, and forbidden tracked files.
	@$(PYTHON) "$(INDEX_GIT_GUARD)" scope

.PHONY: archive-git-check
archive-git-check: ## Reject staged changes to existing transcripts or historical archive records.
	@$(PYTHON) "$(INDEX_GIT_GUARD)" immutability

.PHONY: credential-check
credential-check: ## Scan the committed tree for high-confidence credential patterns.
	@$(PYTHON) "$(INDEX_CREDENTIAL_GUARD)" --tree HEAD

.PHONY: staged-credential-check
staged-credential-check: ## Scan the staged index for high-confidence credential patterns.
	@$(PYTHON) "$(INDEX_CREDENTIAL_GUARD)" --staged

.PHONY: git-check
git-check: git-scope-check archive-git-check credential-check staged-credential-check ## Run all local Git repository safeguards.
	@printf "Grand Chronology Git safeguards passed.\n"

.PHONY: git-hooks-install
git-hooks-install: ## Activate the tracked local Git hooks for this clone.
	@git config --local core.hooksPath .githooks
	@test -x .githooks/pre-push
	@printf "Grand Chronology local Git hooks activated.\n"

.PHONY: recovery-test
recovery-test: ## Verify expected visibility, validate a temporary recovery clone, and remove it.
	@if [[ "$(RECOVERY_ALLOW_SOURCE_CHANGES)" == "1" ]]; then \
		$(PYTHON) "$(INDEX_GIT_RECOVERY)" --expected-visibility "$$RECOVERY_EXPECTED_VISIBILITY" --allow-source-changes; \
	else \
		$(PYTHON) "$(INDEX_GIT_RECOVERY)" --expected-visibility "$$RECOVERY_EXPECTED_VISIBILITY"; \
	fi

.PHONY: index-metadata
index-metadata: ## Show SQLite index build metadata.
	@$(MAKE) -C "$(INDEX_DIR)" metadata

.PHONY: index-quality
index-quality: ## Summarize SQLite index metadata quality.
	@$(MAKE) -C "$(INDEX_DIR)" quality

.PHONY: index-gaps
index-gaps: ## Summarize SQLite index metadata gaps.
	@$(MAKE) -C "$(INDEX_DIR)" gaps

.PHONY: index-timestamps
index-timestamps: ## Summarize detailed SQLite index timestamp classifications.
	@$(MAKE) -C "$(INDEX_DIR)" timestamps

.PHONY: runner-help
runner-help: ## Show Grand Chronology Runner Makefile targets.
	@$(MAKE) -C "$(RUNNER_DIR)" help

.PHONY: runner-run
runner-run: ## Launch Grand Chronology Runner from source.
	@$(MAKE) -C "$(RUNNER_DIR)" run

.PHONY: runner-check
runner-check: ## Run Grand Chronology Runner local checks.
	@$(MAKE) -C "$(RUNNER_DIR)" check

.PHONY: runner-python-check
runner-python-check: ## Compile Grand Chronology Runner source without launching the GUI.
	@$(MAKE) -C "$(RUNNER_DIR)" python-check

.PHONY: runner-docs-check
runner-docs-check: ## Run Grand Chronology Runner documentation checks.
	@$(MAKE) -C "$(RUNNER_DIR)" docs-check

.PHONY: runner-build
runner-build: ## Build the current Grand Chronology Runner app and DMG.
	@$(MAKE) -C "$(RUNNER_DIR)" build

.PHONY: runner-build-app
runner-build-app: ## Build only the current Grand Chronology Runner .app bundle.
	@$(MAKE) -C "$(RUNNER_DIR)" build-app

.PHONY: runner-build-dmg
runner-build-dmg: ## Build only the current Grand Chronology Runner DMG.
	@$(MAKE) -C "$(RUNNER_DIR)" build-dmg

.PHONY: verifier-help
verifier-help: ## Show Grand Chronology Verifier Makefile targets.
	@$(MAKE) -C "$(VERIFIER_DIR)" help

.PHONY: verifier-run
verifier-run: ## Launch Grand Chronology Verifier from source.
	@$(MAKE) -C "$(VERIFIER_DIR)" run

.PHONY: verifier-check
verifier-check: ## Run Grand Chronology Verifier local checks.
	@$(MAKE) -C "$(VERIFIER_DIR)" check

.PHONY: verifier-python-check
verifier-python-check: ## Compile Grand Chronology Verifier source without launching the GUI.
	@$(MAKE) -C "$(VERIFIER_DIR)" python-check

.PHONY: verifier-docs-check
verifier-docs-check: ## Run Grand Chronology Verifier documentation checks.
	@$(MAKE) -C "$(VERIFIER_DIR)" docs-check

.PHONY: verifier-build
verifier-build: ## Build the current Grand Chronology Verifier app and DMG.
	@$(MAKE) -C "$(VERIFIER_DIR)" build

.PHONY: verifier-build-app
verifier-build-app: ## Build only the current Grand Chronology Verifier .app bundle.
	@$(MAKE) -C "$(VERIFIER_DIR)" build-app

.PHONY: verifier-build-dmg
verifier-build-dmg: ## Build only the current Grand Chronology Verifier DMG.
	@$(MAKE) -C "$(VERIFIER_DIR)" build-dmg

.PHONY: verifier-version
verifier-version: ## Print the active Grand Chronology Verifier version.
	@$(MAKE) -C "$(VERIFIER_DIR)" version

.PHONY: nlp-help
nlp-help: ## Show GC NLP Makefile targets.
	@$(MAKE) -C "$(NLP_DIR)" help

.PHONY: nlp-run
nlp-run: ## Launch GC NLP from source.
	@$(MAKE) -C "$(NLP_DIR)" run

.PHONY: nlp-check
nlp-check: ## Run GC NLP local checks.
	@$(MAKE) -C "$(NLP_DIR)" check

.PHONY: nlp-python-check
nlp-python-check: ## Compile GC NLP source without starting an interactive session.
	@$(MAKE) -C "$(NLP_DIR)" python-check

.PHONY: nlp-docs-check
nlp-docs-check: ## Run GC NLP documentation checks.
	@$(MAKE) -C "$(NLP_DIR)" docs-check

.PHONY: nlp-env-check
nlp-env-check: ## Validate GC NLP environment definition files.
	@$(MAKE) -C "$(NLP_DIR)" env-check

.PHONY: nlp-env
nlp-env: ## Create the GC NLP mamba environment.
	@"$(MAMBA)" env create -f "$(NLP_ENV)"

.PHONY: mcp-help
mcp-help: ## Show Grand Chronology MCP Server Makefile targets.
	@$(MAKE) -C "$(MCP_DIR)" help

.PHONY: mcp-run
mcp-run: ## Run the Grand Chronology MCP Server over stdio.
	@$(MAKE) -C "$(MCP_DIR)" run

.PHONY: mcp-run-http
mcp-run-http: ## Run the Grand Chronology MCP Server with Streamable HTTP transport.
	@$(MAKE) -C "$(MCP_DIR)" run-http

.PHONY: mcp-check
mcp-check: ## Run Grand Chronology MCP Server local checks.
	@$(MAKE) -C "$(MCP_DIR)" check

.PHONY: mcp-python-check
mcp-python-check: ## Compile Grand Chronology MCP Server source without starting the server.
	@$(MAKE) -C "$(MCP_DIR)" python-check

.PHONY: mcp-docs-check
mcp-docs-check: ## Run Grand Chronology MCP Server documentation checks.
	@$(MAKE) -C "$(MCP_DIR)" docs-check

.PHONY: mcp-test
mcp-test: ## Run Grand Chronology MCP Server unit tests.
	@$(MAKE) -C "$(MCP_DIR)" test

.PHONY: run-runner
run-runner: runner-run ## Alias for runner-run.

.PHONY: run-verifier
run-verifier: verifier-run ## Alias for verifier-run.

.PHONY: run-nlp
run-nlp: nlp-run ## Alias for nlp-run.

.PHONY: run-mcp
run-mcp: mcp-run ## Alias for mcp-run.

.PHONY: build-runner
build-runner: runner-build ## Alias for runner-build.

.PHONY: build-runner-app
build-runner-app: runner-build-app ## Alias for runner-build-app.

.PHONY: build-verifier
build-verifier: verifier-build ## Alias for verifier-build.

.PHONY: build-verifier-app
build-verifier-app: verifier-build-app ## Alias for verifier-build-app.

CLEAN_PRUNE_PATHS = \
	-path "./GC TEXT FILES" -o \
	-path "./GC ARCHIVE" -o \
	-path "./GC PUBLIC EDITION" -o \
	-path "*/.venv" -o \
	-path "*/venv" -o \
	-path "*/build" -o \
	-path "*/dist" -o \
	-path "*/node_modules"

.PHONY: clean-preview
clean-preview: ## List disposable files that the clean target would remove.
	@find . \( $(CLEAN_PRUNE_PATHS) \) -prune -o \
		\( -name ".DS_Store" \
		-o -name "__pycache__" \
		-o -name "*.pyc" \
		-o -name "*.pyo" \
		-o -name ".pytest_cache" \
		-o -name ".mypy_cache" \
		-o -name ".ruff_cache" \) -print

.PHONY: clean
clean: ## Remove disposable Finder and Python cache files outside protected, dependency, and build directories.
	@find . \( $(CLEAN_PRUNE_PATHS) \) -prune -o \
		-name ".DS_Store" -exec rm -f {} +
	@find . \( $(CLEAN_PRUNE_PATHS) \) -prune -o \
		-name "__pycache__" -type d -exec rm -rf {} +
	@find . \( $(CLEAN_PRUNE_PATHS) \) -prune -o \
		\( -name "*.pyc" -o -name "*.pyo" \) -exec rm -f {} +
	@find . \( $(CLEAN_PRUNE_PATHS) \) -prune -o \
		\( -name ".pytest_cache" \
		-o -name ".mypy_cache" \
		-o -name ".ruff_cache" \) \
		-type d -exec rm -rf {} +
	@printf "Disposable cache files removed.\n"

.PHONY: clean-builds
clean-builds: ## Run interactive builder cleanup scripts for active app builders.
	@cd "$(RUNNER_BUILDER)" && ./clean_old_builds.sh
	@cd "$(VERIFIER_BUILDER)" && ./clean_old_builds.sh

.PHONY: list-apps
list-apps: ## Print active application entry points.
	@printf "Runner:   %s\n" "$(RUNNER)"
	@printf "Verifier: %s\n" "$(VERIFIER)"
	@printf "GC NLP:   %s\n" "$(NLP)"
	@printf "GC MCP:   %s\n" "$(MCP)"

.PHONY: docs
docs: ## Print primary project and SQLite index documentation paths.
	@printf "%s\n" "$(ROOT)/README.md"
	@printf "%s\n" "$(ROOT)/GC_GUIDELINES.md"
	@printf "%s\n" "$(ROOT)/USER_GUIDE.md"
	@printf "%s\n" "$(ROOT)/AGENTS.md"
	@printf "%s\n" "$(ROOT)/GIT_RECOVERY.md"
	@printf "%s\n" "$(SKILL)"
	@printf "%s\n" "$(SKILL_AGENT_CONFIG)"
	@printf "%s\n" "$(INDEX_DIR)/README.md"
	@printf "%s\n" "$(INDEX_DIR)/USER_GUIDE.md"
	@printf "%s\n" "$(INDEX_DIR)/AGENTS.md"
	@printf "%s\n" "$(INDEX_DIR)/CHANGELOG.md"
