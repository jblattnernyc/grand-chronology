# Phase 15 Autorunner MCP Control-Plane Scaffold

This directory contains the first planning-to-code scaffold for Phase 15 of
the Grand Chronology Autorunner. It is a local STDIO MCP server for bounded
status, validation, and archive-safety checks.

It is not production automation. It does not submit prompts, press Enter or
Return, click Send, mark completion, advance Autorunner state, automate Prompt
#35, inspect private browser material, store raw browser contents, or modify
archived transcript files under `GC TEXT FILES`.

## Tools

The scaffold exposes only read-only or non-submitting tools:

1. `autorunner_status`
2. `phase14_stage2e_scaffold_check`
3. `phase14_contract_validate`
4. `local_validation`
5. `archive_immutability_check`
6. `phase14_provider_status`

Tool names containing submission, completion, state-advancement, Prompt #35,
browser-private-material, screenshot, raw page, raw DOM, or raw Accessibility
terms are refused by policy.

## Optional Local Configuration

This server is not registered by default. A future local Codex configuration
may add it explicitly:

```toml
[mcp_servers.gc_autorunner]
command = "python3"
args = ["GC APPS/GC AUTORUNNER/dev/gc_autorunner_mcp/server.py"]
cwd = "/Users/john-blattner/Documents/GRAND CHRONOLOGY"
enabled = true
default_tools_approval_mode = "prompt"
```

Do not add root Makefile integration or plugin packaging until the Autorunner's
long-term executable location is settled.

## Validation

From the repository root:

```bash
PYTHONPYCACHEPREFIX=/private/tmp/gc_pycache python3 -m py_compile \
  "GC APPS/GC AUTORUNNER/dev/gc_autorunner_mcp/policies.py" \
  "GC APPS/GC AUTORUNNER/dev/gc_autorunner_mcp/tools.py" \
  "GC APPS/GC AUTORUNNER/dev/gc_autorunner_mcp/server.py"

PYTHONPYCACHEPREFIX=/private/tmp/gc_pycache python3 -m unittest discover \
  "GC APPS/GC AUTORUNNER" -p "test_gc_desktop_phase15.py"
```

The same validation surface may be exercised through direct STDIO MCP calls
without registering the server permanently. For example:

```bash
printf '%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"local_validation","arguments":{"suite":"phase14_compile"}}}' \
  | PYTHONPYCACHEPREFIX=/private/tmp/gc_pycache python3 \
    "GC APPS/GC AUTORUNNER/dev/gc_autorunner_mcp/server.py"
```

Allowlisted `local_validation` suites are `phase14_compile`,
`phase14_tests`, `autorunner_tests`, and `make_check`. These validations do
not register the MCP server, invoke Chrome, invoke a live provider, submit
prompts, mutate state, advance prompts, or involve Prompt #35.

## Native Codex MCP Validation

After Codex reload, a temporary local `gc_autorunner` MCP registration was
successfully discovered through Codex's native MCP tool surface. The following
safe native MCP checks passed:

1. `autorunner_status`
2. `archive_immutability_check`
3. `local_validation` with `phase14_compile`
4. `local_validation` with `phase14_tests`
5. `local_validation` with `autorunner_tests`
6. `local_validation` with `make_check`

This native validation preserved the Phase 15 boundary: it did not invoke
Chrome, invoke a live provider, submit prompts, mutate state, advance prompts,
or involve Prompt #35.
