#!/usr/bin/env python3
"""Verify release hashes, predecessor linkage, and frozen boundary output."""
from pathlib import Path
import hashlib
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PREDECESSOR_DIGEST = "58303ebe7374cfb78d4a4f293cb610d6aefbed8921f104e3bd3cb8990410e83d"

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def parse_manifest(path: Path) -> dict[str, str]:
    result: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, name = line.split("  ", 1)
        if len(digest) != 64 or name in result:
            raise ValueError(f"malformed or duplicate manifest row: {line!r}")
        result[name] = digest
    return result

def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")

release_manifest_path = ROOT / "SHA256SUMS"
release_entries = parse_manifest(release_manifest_path)
actual_files = {p.name for p in ROOT.iterdir() if p.is_file()}
require(actual_files == set(release_entries) | {"SHA256SUMS"}, "release file set differs from SHA256SUMS")
for name, expected in release_entries.items():
    path = ROOT / name
    require(path.is_file(), f"missing release member {name}")
    require(sha(path.read_bytes()) == expected, f"release hash mismatch: {name}")

predecessor_path = ROOT / "PREDECESSOR-SHA256SUMS"
predecessor_bytes = predecessor_path.read_bytes()
require(sha(predecessor_bytes) == PREDECESSOR_DIGEST, "predecessor manifest digest mismatch")
predecessor_entries = parse_manifest(predecessor_path)
for name, expected in predecessor_entries.items():
    require(name in release_entries, f"predecessor member not included in release: {name}")
    require(release_entries[name] == expected, f"predecessor member hash changed in release manifest: {name}")
require(len(predecessor_entries) == 21, "unexpected predecessor member count")

result = subprocess.run([sys.executable, str(ROOT / "boundary.py")], cwd=ROOT, capture_output=True)
require(result.returncode == 0, f"boundary.py exited {result.returncode}: {result.stderr.decode(errors='replace')}")
require(not result.stderr, f"boundary.py wrote stderr: {result.stderr.decode(errors='replace')}")
expected_output = (ROOT / "boundary.log").read_bytes()
require(result.stdout == expected_output, "boundary.py output differs from frozen boundary.log")

print(f"Predecessor manifest verified: {PREDECESSOR_DIGEST} ({len(predecessor_entries)} members)")
print(f"Release entries verified: {len(release_entries)}")
print("Literal boundary checker output matches boundary.log byte-for-byte")
print(f"Release manifest SHA-256: {sha(release_manifest_path.read_bytes())}")
