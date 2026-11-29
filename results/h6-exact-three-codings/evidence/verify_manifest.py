#!/usr/bin/env python3
from hashlib import sha256
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "SHA256SUMS"

def fail(message):
    print(f"manifest verification failed: {message}", file=sys.stderr)
    raise SystemExit(1)

def main():
    if not MANIFEST.is_file():
        fail("SHA256SUMS is missing")
    expected = {}
    for number, line in enumerate(MANIFEST.read_text(encoding="utf-8").splitlines(), 1):
        if len(line) < 67 or line[64:66] != "  ":
            fail(f"malformed line {number}")
        digest, name = line[:64], line[66:]
        if len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest):
            fail(f"malformed digest on line {number}")
        path = Path(name)
        if path.is_absolute() or ".." in path.parts or name in ("", "SHA256SUMS"):
            fail(f"unsafe path on line {number}")
        if name in expected:
            fail(f"duplicate path: {name}")
        expected[name] = digest

    actual = {
        p.relative_to(ROOT).as_posix()
        for p in ROOT.rglob("*")
        if p.is_file() and p != MANIFEST
    }
    if actual != set(expected):
        missing = sorted(set(expected) - actual)
        extra = sorted(actual - set(expected))
        fail(f"file inventory mismatch; missing={missing}, extra={extra}")

    for name, digest in expected.items():
        path = ROOT / name
        if sha256(path.read_bytes()).hexdigest() != digest:
            fail(f"hash mismatch: {name}")
    print(f"Manifest OK: {len(expected)} files; SHA256SUMS sha256={sha256(MANIFEST.read_bytes()).hexdigest()}")

if __name__ == "__main__":
    main()
