# Grand Chronology Text Files SQLite Index Makefile
#
# Local maintenance commands for the SQLite catalog in this directory.
# Run from GC TEXT FILES/GC INDEX, or use:
#   make -C "GC TEXT FILES/GC INDEX" <target>

SHELL := /bin/zsh
.DEFAULT_GOAL := help

PYTHON ?= python3
SQLITE ?= sqlite3

DB := gc_text_files.sqlite
BUILDER := build_gc_text_index.py
SCHEMA := gc_schema.sql
QUERIES := gc_queries.sql
GIT_GUARD := check_git_repository.py
TRANSITION_VALIDATOR := validate_gpt56_transition.py
CREDENTIAL_GUARD := check_committed_credentials.py
GIT_RECOVERY := run_git_recovery_test.py

.PHONY: help
help: ## Show available Makefile targets.
	@printf "Grand Chronology Text Files SQLite Index\n\n"
	@printf "Usage:\n"
	@printf "  make <target>\n"
	@printf "  make -C \"GC TEXT FILES/GC INDEX\" <target>\n\n"
	@printf "Targets:\n"
	@awk 'BEGIN {FS = ":.*## "}; /^[A-Za-z0-9_.-]+:.*## / {printf "  %-18s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

.PHONY: source-paths-check
source-paths-check: ## Confirm that reproducible index source and documentation files are present.
	@test -f "$(BUILDER)"
	@test -f "$(SCHEMA)"
	@test -f "$(QUERIES)"
	@test -f "$(GIT_GUARD)"
	@test -f "$(TRANSITION_VALIDATOR)"
	@test -f "$(CREDENTIAL_GUARD)"
	@test -f "$(GIT_RECOVERY)"
	@test -f "test_build_gc_text_index.py"
	@test -f "test_git_repository.py"
	@test -f "test_validate_gpt56_transition.py"
	@test -f "test_committed_credentials.py"
	@test -f "test_git_recovery.py"
	@test -f "test_sqlite_readonly.py"
	@test -f "AGENTS.md"
	@test -f "README.md"
	@test -f "USER_GUIDE.md"
	@test -f "CHANGELOG.md"
	@printf "Required reproducible index source files are present.\n"

.PHONY: database-paths-check
database-paths-check: require-database ## Confirm that the generated local SQLite catalog is present.
	@printf "Generated SQLite catalog is present.\n"

.PHONY: paths-check
paths-check: source-paths-check database-paths-check ## Confirm source files and the generated local database are present.

.PHONY: require-database
require-database:
	@if [ ! -f "$(DB)" ]; then \
		printf "SQLite catalog does not exist: %s\n" "$(DB)" >&2; \
		exit 1; \
	fi

.PHONY: python-check
python-check: ## Compile-check the index builder.
	@"$(PYTHON)" -m py_compile "$(BUILDER)"
	@"$(PYTHON)" -m py_compile "$(GIT_GUARD)"
	@"$(PYTHON)" -m py_compile "$(TRANSITION_VALIDATOR)"
	@"$(PYTHON)" -m py_compile "$(CREDENTIAL_GUARD)"
	@"$(PYTHON)" -m py_compile "$(GIT_RECOVERY)"
	@printf "Python compile check passed.\n"

.PHONY: test
test: ## Run focused index-package regression tests.
	@# Hook settings can redirect fixture writes into the pushing worktree.
	@repo_vars=$$(git rev-parse --local-env-vars) && [[ -n "$$repo_vars" ]] && \
	  unset -- $$=repo_vars && \
	  "$(PYTHON)" -m unittest test_build_gc_text_index.py test_git_repository.py test_validate_gpt56_transition.py test_committed_credentials.py test_git_recovery.py test_sqlite_readonly.py

.PHONY: git-scope-check
git-scope-check: ## Reject active workspaces, invalid accessions, collisions, and forbidden tracked files.
	@"$(PYTHON)" "$(GIT_GUARD)" scope

.PHONY: git-archive-check
git-archive-check: ## Reject staged changes to existing transcripts and historical archive records.
	@"$(PYTHON)" "$(GIT_GUARD)" immutability

.PHONY: credential-check
credential-check: ## Scan the committed tree for high-confidence credential patterns.
	@"$(PYTHON)" "$(CREDENTIAL_GUARD)" --tree HEAD

.PHONY: source-check
source-check: source-paths-check python-check test ## Check reproducible source without requiring the generated database.
	@printf "Index reproducible-source checks completed.\n"

.PHONY: rebuild
rebuild: ## Rebuild the SQLite index from GC TEXT FILES.
	@"$(PYTHON)" "$(BUILDER)"

.PHONY: integrity
integrity: require-database ## Run SQLite integrity check.
	@"$(SQLITE)" -readonly "$(DB)" "PRAGMA integrity_check;"

.PHONY: metadata
metadata: require-database ## Show build metadata.
	@"$(SQLITE)" -readonly -header -column "$(DB)" "SELECT key, value FROM index_metadata ORDER BY key;"

.PHONY: count
count: require-database ## Count indexed session files.
	@"$(SQLITE)" -readonly -header -column "$(DB)" "SELECT COUNT(*) AS indexed_session_files FROM sessions;"

.PHONY: formats
formats: require-database ## Count indexed files by source format.
	@"$(SQLITE)" -readonly -header -column "$(DB)" "SELECT source_format, file_extension, COUNT(*) AS n FROM sessions GROUP BY source_format, file_extension ORDER BY source_format, file_extension;"

.PHONY: quality
quality: require-database ## Summarize extracted metadata quality.
	@"$(SQLITE)" -readonly -header -column "$(DB)" "SELECT source_format, metadata_quality, COUNT(*) AS n FROM sessions GROUP BY source_format, metadata_quality ORDER BY source_format, metadata_quality;"

.PHONY: gaps
gaps: require-database ## Summarize incomplete extracted metadata patterns.
	@"$(SQLITE)" -readonly -header -column "$(DB)" "SELECT source_format, notes, COUNT(*) AS n FROM sessions WHERE metadata_quality <> 'complete' GROUP BY source_format, notes ORDER BY source_format, n DESC, notes;"

.PHONY: timestamps
timestamps: require-database ## Summarize timestamp convention classifications.
	@"$(SQLITE)" -readonly -header -column "$(DB)" "SELECT source_format, timestamp_convention, timestamp_convention_status, timestamp_consistency_status, current_convention_status, timestamp_iso_precision, timestamp_timezone_abbrev, timestamp_utc_offset, timestamp_closing_request_present, COUNT(*) AS n FROM sessions GROUP BY source_format, timestamp_convention, timestamp_convention_status, timestamp_consistency_status, current_convention_status, timestamp_iso_precision, timestamp_timezone_abbrev, timestamp_utc_offset, timestamp_closing_request_present ORDER BY source_format, timestamp_convention, timestamp_convention_status, timestamp_consistency_status, current_convention_status, timestamp_iso_precision, timestamp_timezone_abbrev, timestamp_utc_offset, timestamp_closing_request_present;"

.PHONY: recent
recent: require-database ## Show the 20 most recent timestamped sessions.
	@"$(SQLITE)" -readonly -header -column "$(DB)" "SELECT generation_folder, topic_folder, session_date, topic, ai_generated_title, filename FROM sessions WHERE timestamp_iso8601 IS NOT NULL ORDER BY timestamp_iso8601 DESC LIMIT 20;"

.PHONY: duplicates
duplicates: require-database ## Show duplicate file checksums.
	@"$(SQLITE)" -readonly -header -column "$(DB)" "SELECT sha256, COUNT(*) AS n FROM sessions GROUP BY sha256 HAVING n > 1 ORDER BY n DESC, sha256;"

.PHONY: duplicate-paths
duplicate-paths: require-database ## Show paths for files with duplicate checksums.
	@"$(SQLITE)" -readonly -header -column "$(DB)" "SELECT sha256, relative_path FROM sessions WHERE sha256 IN (SELECT sha256 FROM sessions GROUP BY sha256 HAVING COUNT(*) > 1) ORDER BY sha256, relative_path;"

.PHONY: duplicate-timestamps
duplicate-timestamps: require-database ## Show duplicate ISO 8601 timestamps.
	@"$(SQLITE)" -readonly -header -column "$(DB)" "SELECT timestamp_iso8601, COUNT(*) AS n FROM sessions WHERE timestamp_iso8601 IS NOT NULL GROUP BY timestamp_iso8601 HAVING n > 1 ORDER BY n DESC, timestamp_iso8601;"

.PHONY: queries
queries: require-database ## Run the saved query companion.
	@"$(SQLITE)" -readonly -header -column "$(DB)" < "$(QUERIES)"

.PHONY: validate
validate: integrity metadata count formats quality gaps timestamps ## Run standard read-only validation queries.

.PHONY: check
check: paths-check python-check test validate ## Run package, builder, and database checks.

.PHONY: rebuild-check
rebuild-check: rebuild check ## Rebuild the database and run package validation.

.PHONY: clean-preview
clean-preview: ## List disposable local cache and sidecar files.
	@find . -maxdepth 2 \( -name "__pycache__" -o -name ".pytest_cache" -o -name ".mypy_cache" -o -name ".ruff_cache" -o -name "*.pyc" -o -name "*.pyo" -o -name "*.sqlite-wal" -o -name "*.sqlite-shm" -o -name "*.sqlite-journal" -o -name "*.db-wal" -o -name "*.db-shm" -o -name "*.db-journal" \) -print

.PHONY: clean
clean: ## Remove disposable local cache and SQLite sidecar files.
	@rm -rf __pycache__ .pytest_cache .mypy_cache .ruff_cache
	@find . -maxdepth 1 -type f \( -name "*.pyc" -o -name "*.pyo" -o -name "*.sqlite-wal" -o -name "*.sqlite-shm" -o -name "*.sqlite-journal" -o -name "*.db-wal" -o -name "*.db-shm" -o -name "*.db-journal" \) -delete
	@printf "Disposable local index files removed.\n"
