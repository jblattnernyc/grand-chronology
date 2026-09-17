# Bounded adaptation of canonical root index entry points only.
SHELL := /bin/sh
.DEFAULT_GOAL := index-check
.PHONY: index-rebuild index-rebuild-check index-check index-validate dispatch
# One submake owns the complete combined goal graph, including under -j.
GOALS := $(patsubst index-%,%,$(filter index-rebuild index-rebuild-check index-check index-validate,$(MAKECMDGOALS)))
ifeq ($(strip $(GOALS)),)
GOALS := check
endif
index-rebuild index-rebuild-check index-check index-validate: dispatch
dispatch:
	@$(MAKE) -C ../implementation $(GOALS)
