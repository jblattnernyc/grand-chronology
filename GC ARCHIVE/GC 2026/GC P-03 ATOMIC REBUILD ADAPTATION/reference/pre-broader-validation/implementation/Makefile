# Adapted from copied canonical index graph; synthetic paths are mandatory.
SHELL := /bin/sh
.DEFAULT_GOAL := check
PYTHON ?= python3
.PHONY: require-input rebuild check validate rebuild-check initialize adopt recover cleanup clean
require-input:
	@test -n "$(RUN)" && test "$(MAINTENANCE)" = "1"
ifneq ($(filter rebuild rebuild-check,$(MAKECMDGOALS)),)
check: rebuild
endif
rebuild-check: check
validate: check
rebuild: require-input
	@"$(PYTHON)" -B atomic_rebuild.py rebuild --run "$(RUN)" --text-root "$(RUN)/sources" --db "$(RUN)/catalog/gc_text_files.sqlite" --maintenance-window
check: require-input
	@"$(PYTHON)" -B atomic_rebuild.py verify --run "$(RUN)" --text-root "$(RUN)/sources" --db "$(RUN)/catalog/gc_text_files.sqlite" --maintenance-window
initialize adopt recover cleanup: require-input
	@"$(PYTHON)" -B atomic_rebuild.py $@ --run "$(RUN)" --text-root "$(RUN)/sources" --db "$(RUN)/catalog/gc_text_files.sqlite" --maintenance-window
clean:
	@printf '%s\n' 'Generic cleanup refused; use the owned synthetic harness.' >&2; exit 2
