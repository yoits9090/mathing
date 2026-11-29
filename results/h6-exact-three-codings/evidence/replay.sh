#!/bin/sh
set -e
if [ -z "$CXX" ]; then CXX=c++; fi
if [ -z "$TMPDIR" ]; then TMP_BASE=/tmp; else TMP_BASE=$TMPDIR; fi
set -u

ROOT=$(CDPATH= cd "$(dirname "$0")" && pwd)
python3 "$ROOT/verify_manifest.py"

WORK=$(mktemp -d "$TMP_BASE/h6-exact-three.XXXXXX")
trap 'rm -rf "$WORK"' 0 HUP INT TERM
mkdir -p "$WORK/lab14" "$WORK/lab49"

cp "$ROOT/source/lab14/h6_nonuniform_three_len3_a_search.cpp" "$WORK/lab14/"
cp "$ROOT/source/lab14/derive_h6_nonuniform_three_len3_a_h3_large.py" "$WORK/lab14/"
cp "$ROOT/expected/lab14_survivors.tsv" "$WORK/lab14/h6_nonuniform_three_len3_a_survivors.tsv"
cp "$ROOT/source/lab49/h6_exact3_no_a_search.cpp" "$WORK/lab49/"
cp "$ROOT/source/lab49/reconstruct_h6_exact3_no_a_h6_3_k6.py" "$WORK/lab49/"
cp "$ROOT/expected/lab49_survivors.tsv" "$WORK/lab49/h6_exact3_no_a_h6_3_survivors.tsv"

"$CXX" -O3 -std=c++17 "$WORK/lab14/h6_nonuniform_three_len3_a_search.cpp" -o "$WORK/lab14/search"
(cd "$WORK/lab14" && ./search > search.log 2>&1)
cat "$WORK/lab14/search.log"
(cd "$WORK/lab14" && python3 derive_h6_nonuniform_three_len3_a_h3_large.py)
cmp "$WORK/lab14/h6_nonuniform_three_len3_a_survivors.tsv" "$ROOT/expected/lab14_survivors.tsv"
cmp "$WORK/lab14/h6_nonuniform_three_len3_a_h3_large_witnesses.tsv" "$ROOT/expected/lab14_k6_witnesses.tsv"
cmp "$WORK/lab14/h6_nonuniform_three_len3_a_h3_large_survivors.tsv" "$ROOT/expected/lab14_k6_unresolved.tsv"

"$CXX" -O3 -std=c++17 "$WORK/lab49/h6_exact3_no_a_search.cpp" -o "$WORK/lab49/search"
(cd "$WORK/lab49" && ./search > search.log 2>&1)
cat "$WORK/lab49/search.log"
(cd "$WORK/lab49" && python3 reconstruct_h6_exact3_no_a_h6_3_k6.py)
cmp "$WORK/lab49/h6_exact3_no_a_h6_3_survivors.tsv" "$ROOT/expected/lab49_survivors.tsv"
cmp "$WORK/lab49/h6_exact3_no_a_h6_3_k6_witnesses.tsv" "$ROOT/expected/lab49_k6_witnesses.tsv"

python3 "$ROOT/verify_replay.py" "$WORK"
printf '\nExact-three replay passed: regenerated tables match, and all 680244480 maps are covered.\n'
