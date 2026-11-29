#!/usr/bin/env bash
set -euo pipefail
root=$(cd "$(dirname "$0")" && pwd)
cd "$root"
shasum -a 256 -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp evidence/*.cpp evidence/*.py "$work/"
cd "$work"
unset PYTHONOPTIMIZE

compile_and_run() {
  "${CXX:-g++}" -O3 -std=c++17 "$1.cpp" -o "$1"
  "./$1"
}

compile_and_run h6_nonuniform_len12_search
compile_and_run h6_nonuniform_len12_prefix_verify
python3 verify_h6_nonuniform_len12_certificate.py
compile_and_run h6_nonuniform_one_len3_search
compile_and_run h6_nonuniform_one_len3_factor_verify
python3 verify_h6_nonuniform_one_len3_f10_witnesses.py
compile_and_run h6_nonuniform_two_len3_search
python3 derive_h6_nonuniform_two_len3_residuals.py
compile_and_run h6_nonuniform_two_len3_large_witness
python3 verify_h6_nonuniform_two_len3_certificates.py

for expected in "$root"/evidence/*.tsv; do
  cmp "$expected" "${expected##*/}"
done
echo 'All nine witness and residual tables reproduced byte for byte.'
