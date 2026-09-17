# P-03 synthetic workspace only. Paths are validated again by Python.
SHELL := /bin/sh
.DEFAULT_GOAL := help
PYTHON ?= python3
export PYTHONDONTWRITEBYTECODE := 1
.PHONY: help require-input rebuild check rebuild-check recover clean test
help:
	@printf '%s\n' 'P-03 synthetic-only targets: rebuild, check, rebuild-check, recover. Supply RUN, SOURCES, DB, MAINTENANCE=1.'
require-input:
	@test -n "$(RUN)" && test -n "$(SOURCES)" && test -n "$(DB)" && test "$(MAINTENANCE)" = 1
rebuild: require-input
	@"$(PYTHON)" -B atomic_rebuild.py rebuild --run "$(RUN)" --text-root "$(SOURCES)" --db "$(DB)" --maintenance-window
# Share one rebuild node for combined goals as well as rebuild-check under -j.
ifneq ($(filter rebuild rebuild-check,$(MAKECMDGOALS)),)
check: rebuild
else
check: require-input
endif
check:
	@"$(PYTHON)" -B atomic_rebuild.py verify --run "$(RUN)" --text-root "$(SOURCES)" --db "$(DB)" --maintenance-window
# The dependency graph orders validation after one completed rebuild.
rebuild-check: check
recover: require-input
	@"$(PYTHON)" -B atomic_rebuild.py recover --run "$(RUN)" --text-root "$(SOURCES)" --db "$(DB)" --maintenance-window
clean:
	@printf '%s\n' 'REFUSED: cleanup requires the harness owner inventory; no generic sidecar deletion.' >&2
	@exit 2
test:
	@"$(PYTHON)" -B ../tests/fixture_factory.py
