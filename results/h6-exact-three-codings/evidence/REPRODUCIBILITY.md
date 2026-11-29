# Reproducing the exact-three result

This directory is self-contained. Copy it to any writable directory and run:

    sh replay.sh

Requirements: a POSIX-style shell, Python 3 with its standard library, a C++17 compiler, and the usual cp, cmp, mktemp, and cat utilities. By default the script uses c++; set the environment variable CXX to a compiler executable such as clang++ if needed. No network access, project checkout, private path, or external package is required.

The replay verifies SHA256SUMS, compiles and runs both exhaustive searches in a fresh temporary directory, regenerates all survivor and K=6 tables, compares regenerated tables byte-for-byte with expected/, and runs the coverage and certificate verifier. Temporary files are removed on exit. The sources and expected tables in this packet are not changed.

The package manifest pins every packet file except SHA256SUMS itself. The SHA-256 of SHA256SUMS identifies this packet revision.
