#!/bin/sh
set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TMP=$(mktemp -d "$ROOT/.replay.XXXXXX")
trap 'rm -rf "$TMP"' EXIT HUP INT TERM

cp "$ROOT/h6_exact5_lab49_search.cpp" "$TMP/"
cp "$ROOT/verify_h6_exact5_lab49_witnesses.py" "$TMP/"

c++ -O3 -std=c++17 "$TMP/h6_exact5_lab49_search.cpp" -o "$TMP/search"
(cd "$TMP" && ./search > h6_exact5_lab49_search_summary.txt)
python3 "$TMP/verify_h6_exact5_lab49_witnesses.py"

python3 "$ROOT/h6_exact5_local_counts.py" > "$TMP/h6_exact5_local_counts.txt"
cmp "$TMP/h6_exact5_lab49_search_summary.txt" "$ROOT/h6_exact5_lab49_search_summary.txt"
cmp "$TMP/h6_exact5_lab49_h6_3_large_witnesses.tsv" "$ROOT/h6_exact5_lab49_h6_3_large_witnesses.tsv"
cmp "$TMP/h6_exact5_lab49_h6_3_residuals.tsv" "$ROOT/h6_exact5_lab49_h6_3_residuals.tsv"
cmp "$TMP/h6_exact5_local_counts.txt" "$ROOT/h6_exact5_local_counts.txt"

echo "PASS: Lab 49 half replay, witness verification, and frozen-output comparisons."
