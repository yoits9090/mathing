#!/bin/sh
set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
(cd "$ROOT" && sha256sum -c SHA256SUMS)
(cd "$ROOT/lab14" && sha256sum -c SHA256SUMS)
(cd "$ROOT/lab49" && sha256sum -c SHA256SUMS)

TMP=$(mktemp -d "$ROOT/.combined-replay.XXXXXX")
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
cp -R "$ROOT/lab14" "$TMP/lab14"
cp -R "$ROOT/lab49" "$TMP/lab49"

(cd "$TMP/lab14" && TMPDIR="$TMP" bash replay_lab14.sh > "$TMP/lab14-replay.log" 2>&1)
(cd "$TMP/lab49" && bash replay_lab49.sh)
python3 "$ROOT/verify_combined_counts.py"
(cd "$ROOT" && sha256sum -c SHA256SUMS)

echo "PASS: both disjoint child replays and the combined count verifier."
