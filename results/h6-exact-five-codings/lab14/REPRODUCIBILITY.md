# Reproduction

From this directory, run `bash replay_lab14.sh` with C++17 and Python 3. The script independently recounts the local K=3 layer, runs the exhaustive scan in a fresh temporary directory, validates every K=6/7 witness, and compares the regenerated summary and TSV tables byte-for-byte with the frozen copies. It leaves the frozen evidence files untouched. `REPRODUCTION_OUTPUT.txt` records the freezing replay; `SHA256SUMS` pins the complete snapshot.
