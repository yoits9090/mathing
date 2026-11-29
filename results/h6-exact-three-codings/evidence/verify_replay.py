#!/usr/bin/env python3
import csv
from itertools import combinations
from pathlib import Path
import re
import sys

H = {"a": "ace", "b": "adf", "c": "bdf", "d": "bdc", "e": "afe", "f": "bce"}

def fail(message):
    print(f"coverage verification failed: {message}", file=sys.stderr)
    raise SystemExit(1)

def source_prefix(depth):
    word = "a"
    for _ in range(depth):
        word = "".join(H[c] for c in word)
    return word

def read_tsv(path):
    with path.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        if reader.fieldnames is None:
            fail(f"missing header: {path}")
        return reader.fieldnames, list(reader)

def image_code(row):
    return tuple(row[c] for c in "abcdef")

def row_key(row, pos_columns):
    return (tuple(int(row[c]) for c in pos_columns), image_code(row))

def validate_maps(rows, pos_columns, expect_contains_a, count, label):
    if len(rows) != count:
        fail(f"{label}: expected {count} maps, got {len(rows)}")
    positions = [tuple(int(row[c]) for c in pos_columns) for row in rows]
    expected_profiles = {
        p for p in combinations(range(6), 3)
        if (0 in p) == expect_contains_a
    }
    if not set(positions).issubset(expected_profiles):
        fail(f"{label}: residual row uses a profile outside the assigned ten")
    keys = set()
    profile_counts = {p: 0 for p in expected_profiles}
    for row, pos in zip(rows, positions):
        key = (pos, image_code(row))
        if key in keys:
            fail(f"{label}: duplicate map {key}")
        keys.add(key)
        profile_counts[pos] += 1
        long_positions = set(pos)
        for i, letter in enumerate("abcdef"):
            image = row[letter]
            if not image or any(ch not in "012" for ch in image):
                fail(f"{label}: invalid ternary image {image!r}")
            if i in long_positions:
                if len(image) != 3:
                    fail(f"{label}: selected long image has wrong length")
            elif len(image) not in (1, 2):
                fail(f"{label}: short image has wrong length")
    return keys

def parikh(word):
    return tuple(word.count(ch) for ch in "012")

def has_square(word, period):
    for start in range(len(word) - 2 * period + 1):
        if parikh(word[start:start + period]) == parikh(word[start + period:start + 2 * period]):
            return True
    return False

def validate_witnesses(rows, survivor_rows, pos_columns, label):
    survivors = {row_key(row, pos_columns) for row in survivor_rows}
    witnesses = {row_key(row, pos_columns) for row in rows}
    if len(witnesses) != len(rows):
        fail(f"{label}: duplicate witness keys")
    if witnesses != survivors:
        fail(f"{label}: witness keys do not equal residual map keys")
    source = source_prefix(3)
    if source != "acebdfafeadfbdcbceacebceafe":
        fail("independently generated h6^3(a) prefix is incorrect")

    for row in rows:
        mapped = "".join(row[c] for c in source)
        if any(has_square(mapped, p) for p in range(2, 6)):
            fail(f"{label}: residual unexpectedly has a K=2..5 square")
        if row.get("period") != "6":
            fail(f"{label}: certificate is not period 6")
        try:
            start = int(row["start"])
        except (KeyError, ValueError):
            fail(f"{label}: invalid witness offset")
        factor = row.get("factor", "")
        if start < 0 or mapped[start:start + 12] != factor or len(factor) != 12:
            fail(f"{label}: offset/factor mismatch for {row_key(row, pos_columns)}")
        first, second = factor[:6], factor[6:]
        if parikh(first) != parikh(second):
            fail(f"{label}: unequal Parikh vectors for {row_key(row, pos_columns)}")
        if "first_half" in row and row["first_half"] != first:
            fail(f"{label}: first-half column mismatch")
        if "second_half" in row and row["second_half"] != second:
            fail(f"{label}: second-half column mismatch")
        counts = parikh(first)
        for column, value in zip(("P0", "P1", "P2"), counts):
            if column in row and row[column] != str(value):
                fail(f"{label}: {column} Parikh count mismatch")
    return len(rows)

def require_log(path, patterns, label):
    text = path.read_text(encoding="utf-8")
    for pattern in patterns:
        if re.search(pattern, text, re.MULTILINE) is None:
            fail(f"{label}: expected replay summary missing: {pattern}")

def main():
    if len(sys.argv) != 2:
        fail("usage: verify_replay.py TEMPORARY_REPLAY_DIRECTORY")
    run = Path(sys.argv[1]).resolve()
    a_dir, no_a_dir = run / "lab14", run / "lab49"
    require_log(a_dir / "search.log", [
        r"morphisms checked: 340122240 = 10\*27\^3\*12\^3",
        r"with explicit K=2\.\.5 square in the mapped prefix: 340121442",
        r"prefix survivors: 798",
    ], "a-containing scan")
    require_log(no_a_dir / "search.log", [
        r"maps=340122240 local_period3=94919040 scanned_after_local=245203200 prefix_period2_to5=245202918 residual=282",
    ], "no-a scan")
    profile_lines = re.findall(
        r"long positions (\d),(\d),(\d): total=(\d+) local_period3=(\d+) scanned=(\d+) prefix_period2_to5=(\d+) residual=(\d+)",
        (no_a_dir / "search.log").read_text(encoding="utf-8"),
    )
    expected_no_a_profiles = {p for p in combinations(range(6), 3) if 0 not in p}
    if len(profile_lines) != 10:
        fail(f"no-a scan: expected ten profile summaries, got {len(profile_lines)}")
    observed_no_a_profiles = set()
    for fields in profile_lines:
        profile = tuple(int(x) for x in fields[:3])
        total, local, scanned, short, residual = (int(x) for x in fields[3:])
        observed_no_a_profiles.add(profile)
        if total != 34012224 or local + scanned != total or local + short + residual != total:
            fail(f"no-a scan: profile count partition fails for {profile}")
    if observed_no_a_profiles != expected_no_a_profiles:
        fail("no-a scan: profile summaries do not cover exactly the ten profiles omitting a")

    a_fields, a_survivors = read_tsv(a_dir / "h6_nonuniform_three_len3_a_survivors.tsv")
    no_a_fields, no_a_survivors = read_tsv(no_a_dir / "h6_exact3_no_a_h6_3_survivors.tsv")
    a_pos = [f"long_letter_{i}" for i in (1, 2, 3)]
    no_a_pos = [f"long_{i}" for i in (1, 2, 3)]
    if not set(a_pos + list("abcdef")).issubset(a_fields):
        fail("a-containing survivor header is incomplete")
    if not set(no_a_pos + list("abcdef")).issubset(no_a_fields):
        fail("no-a survivor header is incomplete")

    a_keys = validate_maps(a_survivors, a_pos, True, 798, "a-containing residuals")
    no_a_keys = validate_maps(no_a_survivors, no_a_pos, False, 282, "no-a residuals")
    if a_keys & no_a_keys:
        fail("the two residual halves overlap")

    _, a_witnesses = read_tsv(a_dir / "h6_nonuniform_three_len3_a_h3_large_witnesses.tsv")
    _, a_unresolved = read_tsv(a_dir / "h6_nonuniform_three_len3_a_h3_large_survivors.tsv")
    _, no_a_witnesses = read_tsv(no_a_dir / "h6_exact3_no_a_h6_3_k6_witnesses.tsv")
    if a_unresolved:
        fail(f"a-containing K=6 generator left {len(a_unresolved)} unresolved maps")
    validate_witnesses(a_witnesses, a_survivors, a_pos, "a-containing K=6")
    validate_witnesses(no_a_witnesses, no_a_survivors, no_a_pos, "no-a K=6")

    all_profiles = set(combinations(range(6), 3))
    a_profiles = {p for p in all_profiles if 0 in p}
    no_a_profiles = {p for p in all_profiles if 0 not in p}
    if len(a_profiles) != 10 or len(no_a_profiles) != 10 or a_profiles & no_a_profiles:
        fail("the position-profile partition is incorrect")
    total_per_profile = 27**3 * 12**3
    total = len(all_profiles) * total_per_profile
    small = 340121442 + 94919040 + 245202918
    k6 = len(a_witnesses) + len(no_a_witnesses)
    if total != 680244480 or small != 680243400 or k6 != 1080 or small + k6 != total:
        fail("the disjoint witness totals do not close")
    if len(no_a_survivors) + 94919040 + 245202918 != 340122240:
        fail("the no-a count partition does not close")
    if len(a_survivors) + 340121442 != 340122240:
        fail("the a-containing count partition does not close")

    print("Coverage OK: 20 disjoint profiles, 680244480 maps, K=2..5 count 680243400, K=6 certificates 1080.")
    print("Certificate OK: every residual map has no K=2..5 square and the listed K=6 factor has equal ternary Parikh vectors.")

if __name__ == "__main__":
    main()
