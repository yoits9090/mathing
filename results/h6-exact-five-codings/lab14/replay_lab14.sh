#!/usr/bin/env bash
set -euo pipefail
ROOT=$(cd "$(dirname "$0")" && pwd)
cd "$ROOT"
OUT=REPRODUCTION_OUTPUT.txt
: > "$OUT"
exec > >(tee -a "$OUT") 2>&1

run_in() {
  local label=$1
  local dir=$2
  shift 2
  printf '\n$ [%s]' "$label"
  printf ' %q' "$@"
  printf '\n'
  (cd "$dir" && "$@")
}

run_in 'independent local K=3 recount' "$ROOT" python3 h6_exact5_lab14_local_counts.py
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT
cp h6_exact5_lab14_prefix_search.cpp verify_h6_exact5_lab14_certificates.py "$WORK/"
run_in 'exhaustive scan compile' "$WORK" g++ -O3 -std=c++17 h6_exact5_lab14_prefix_search.cpp -o search
run_in 'exhaustive scan' "$WORK" ./search
run_in 'independent certificate verifier' "$WORK" python3 verify_h6_exact5_lab14_certificates.py
cmp h6_exact5_lab14_h3_large_witnesses.tsv "$WORK/h6_exact5_lab14_h3_large_witnesses.tsv"
cmp h6_exact5_lab14_h3_unresolved.tsv "$WORK/h6_exact5_lab14_h3_unresolved.tsv"
cmp h6_exact5_lab14_h3_summary.tsv "$WORK/h6_exact5_lab14_h3_summary.tsv"
printf '\nAll three regenerated tables match the frozen evidence byte-for-byte.\n'
