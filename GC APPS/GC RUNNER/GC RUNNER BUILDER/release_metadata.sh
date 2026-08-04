#!/usr/bin/env bash
set -euo pipefail

# Single release-metadata source for the active Grand Chronology Runner build.
# This file may be sourced by builder scripts or executed to print the release.

RELEASE_SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
RELEASE_ENTRY="$RELEASE_SCRIPT_DIR/../gc_runner.py"
RELEASE_APP_NAME="Grand Chronology Runner"

RELEASE_APP_VERSION=$(awk -F '"' '
  /^APP_VERSION = "[0-9]+\.[0-9]+\.[0-9]+"$/ {value=$2; count++}
  END {if (count != 1) exit 1; print value}
' "$RELEASE_ENTRY") || {
  echo "[error] Could not read one semantic APP_VERSION from: $RELEASE_ENTRY" >&2
  exit 1
}

if [[ ! "$RELEASE_APP_VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]; then
  echo "[error] Invalid Runner APP_VERSION: $RELEASE_APP_VERSION" >&2
  exit 1
fi

RELEASE_VERSION_FAMILY="${RELEASE_APP_VERSION%.*}"
RELEASE_BUNDLE_SUFFIX="${RELEASE_VERSION_FAMILY//./_}"
# Exported to the scripts that source this release-metadata file.
# shellcheck disable=SC2034
RELEASE_BUNDLE_ID="com.johnblattner.grandchronology.v${RELEASE_BUNDLE_SUFFIX}"
# shellcheck disable=SC2034
RELEASE_DMG_NAME="${RELEASE_APP_NAME} v${RELEASE_APP_VERSION}.dmg"

if [[ "${BASH_SOURCE[0]}" == "$0" ]]; then
  printf '%s %s\n' "$RELEASE_APP_NAME" "$RELEASE_APP_VERSION"
fi
