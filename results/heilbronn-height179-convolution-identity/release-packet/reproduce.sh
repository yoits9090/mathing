#!/bin/sh
# Run in the pinned Mathlib environment. A fresh directory holds all local oleans.
set -eu
packet=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
lean=$(command -v lean)
test -n "${LEAN_PATH:?Run with lake env in the pinned Mathlib checkout}"
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
cp "$packet"/*.lean "$scratch/"
cd "$scratch"
export LEAN_PATH="$scratch:$LEAN_PATH"
for mod in Rows Norm Trace NormTrace Coordinates Core Contract Collect Sum179 MatrixSlice HeightFinal Factor Orientation Coefficient179; do
  "$lean" -j1 -o "$mod.olean" "$mod.lean"
done
"$lean" -j1 Check179.lean
"$lean" -j1 Replay179.lean
