#!/usr/bin/env bash
# Run after fetching the Mathlib cache. Exit on every failed check.
set -euo pipefail
cd "$(dirname "$0")"
lean --version
lake build
audit="$(mktemp)"
trap 'rm -f "$audit"' EXIT
lake env lean Audit.lean | tee "$audit"
test "$(grep -c 'depends on axioms:' "$audit")" -eq 16
if grep 'depends on axioms:' "$audit" | grep -vF '[propext, Classical.choice, Quot.sound]'; then
  echo 'Unexpected axiom list.' >&2
  exit 1
fi
if grep -nE '\b(sorry|admit|axiom|native_decide|unsafe)\b' Rainbow.lean Rainbow/*.lean; then
  echo 'Unexpected declaration, placeholder or evaluation method.' >&2
  exit 1
fi
lake env leanchecker -v Rainbow
echo 'Lean build, sixteen axiom checks and kernel replay passed.'
