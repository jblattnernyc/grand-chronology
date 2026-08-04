#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
APP_DIR=$(cd "$SCRIPT_DIR/.." && pwd)

# shellcheck source=release_metadata.sh
source "$SCRIPT_DIR/release_metadata.sh"

require_literal() {
  local path="$1"
  local expected="$2"
  if ! grep -Fq -- "$expected" "$path"; then
    echo "[error] Release metadata mismatch in $path" >&2
    echo "[error] Missing expected text: $expected" >&2
    exit 1
  fi
}

require_literal "$APP_DIR/README.md" "# Grand Chronology Runner (v${RELEASE_APP_VERSION})"
require_literal "$APP_DIR/README.md" "$RELEASE_BUNDLE_ID"
require_literal "$APP_DIR/USER_GUIDE.md" "# Grand Chronology Runner v${RELEASE_APP_VERSION} User Guide"
require_literal "$APP_DIR/CHANGELOG.md" "## [${RELEASE_APP_VERSION}] - "
require_literal "$SCRIPT_DIR/Grand Chronology Runner.spec" "bundle_identifier='${RELEASE_BUNDLE_ID}'"
# These checks intentionally search for the literal builder variable reference.
# shellcheck disable=SC2016
require_literal "$SCRIPT_DIR/build_all.sh" 'source "$SCRIPT_DIR/release_metadata.sh"'
# shellcheck disable=SC2016
require_literal "$SCRIPT_DIR/build_mac_app_pyinstaller.sh" 'source "$SCRIPT_DIR/release_metadata.sh"'
# shellcheck disable=SC2016
require_literal "$SCRIPT_DIR/make_app_dmg.sh" 'source "$SCRIPT_DIR/release_metadata.sh"'

printf '[ok] Runner release metadata is synchronized: %s (%s)\n' \
  "$RELEASE_APP_VERSION" "$RELEASE_BUNDLE_ID"
