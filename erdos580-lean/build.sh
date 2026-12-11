#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lean_bin="${LEAN:-lean}"
build_dir="$(mktemp -d)"
trap 'rm -rf "$build_dir"' EXIT
export LEAN_PATH="$build_dir${LEAN_PATH:+:$LEAN_PATH}"
"$lean_bin" --version
for module in Vertex Density CycleMask; do
  printf '\n--- %s ---\n' "$module"
  "$lean_bin" "$module.lean"
done
printf '\n--- Ledger data ---\n'
"$lean_bin" -o "$build_dir/StageData.olean" StageData.lean
printf '\n--- Ledger proof and audit ---\n'
"$lean_bin" Ledger.lean
printf '\nAll Lean modules built successfully.\n'
