#!/usr/bin/env python3
"""Cross-check the disjoint Lab 14/Lab 49 exact-five finite counts."""
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LAB14 = ROOT / "lab14"
LAB49 = ROOT / "lab49"

def rows(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))

summary14 = rows(LAB14 / "h6_exact5_lab14_h3_summary.tsv")
assert {r["short_position"] for r in summary14} == set("abc")
assert len(summary14) == 3
for row in summary14:
    assert int(row["total"]) == 172_186_884
    assert int(row["local_K3"]) == 115_584_228
    assert int(row["unresolved"]) == 0
sum14 = {
    "total": sum(int(r["total"]) for r in summary14),
    "local": sum(int(r["local_K3"]) for r in summary14),
    "small": sum(int(r["first_K2_to_K5"]) for r in summary14),
    "large": sum(int(r["first_K6_plus"]) for r in summary14),
    "residual": sum(int(r["unresolved"]) for r in summary14),
}
assert sum14 == {"total": 516_560_652, "local": 346_752_684,
                 "small": 169_807_662, "large": 306, "residual": 0}

summary49 = (LAB49 / "h6_exact5_lab49_search_summary.txt").read_text(encoding="utf-8")
for token in ("maps=516560652", "local_K3=346752684", "scanned_after_local=169807968",
              "prefix_K2_to5=169807164", "prefix_K6_to100=804", "residual=0"):
    assert token in summary49, token
profile_lines = [line for line in summary49.splitlines() if line.startswith("profile=")]
assert len(profile_lines) == 3
assert {line.split()[0].removeprefix("profile=") for line in profile_lines} == {"abcef", "abcdf", "abcde"}
for profile_line in profile_lines:
    assert "total=172186884" in profile_line
    assert "local_K3=115584228" in profile_line
    assert "residual=0" in profile_line

w14 = rows(LAB14 / "h6_exact5_lab14_h3_large_witnesses.tsv")
w49 = rows(LAB49 / "h6_exact5_lab49_h6_3_large_witnesses.tsv")
u14 = rows(LAB14 / "h6_exact5_lab14_h3_unresolved.tsv")
u49 = rows(LAB49 / "h6_exact5_lab49_h6_3_residuals.tsv")
assert not u14 and not u49
assert len(w14) == 306 and len(w49) == 804
p14 = Counter(int(r["period"]) for r in w14)
p49 = Counter(int(r["period"]) for r in w49)
assert p14 == {6: 276, 7: 30}
assert p49 == {6: 654, 7: 150}
assert p14 + p49 == Counter({6: 930, 7: 180})

assert sum14["total"] + 516_560_652 == 1_033_121_304
assert sum14["local"] + 346_752_684 == 693_505_368
assert sum14["small"] + 169_807_164 == 339_614_826
assert sum14["large"] + len(w49) == 1_110
assert sum14["residual"] == 0

print("PASS: the six short-position profiles partition all 1,033,121,304 maps.")
print("PASS: local K=3=693,505,368; first K=2..5=339,614,826; K=6/7=930/180; residual=0.")
print("PASS: 1,110 explicit K=6/7 witnesses are disjoint across the two assigned halves.")
