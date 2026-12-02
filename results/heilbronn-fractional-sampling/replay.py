"""Offline reproduction of the unchanged reviewed checker against its pinned sources."""
from pathlib import Path
from subprocess import check_call, check_output
from tempfile import TemporaryDirectory
import hashlib
import sys

root = Path(__file__).resolve().parent
reviewed = root / "reviewed"
dependencies = root / "dependencies"
formal = dependencies / "r5-release-v1"
commit = "6189ae976a538f309232e73ad147c351dc2410f2"

def verify_manifest(directory, expected):
    manifest = (directory / "SHA256SUMS").read_bytes()
    if hashlib.sha256(manifest).hexdigest() != expected:
        raise ValueError(f"Unexpected manifest in {directory.name}")
    for line in manifest.decode().splitlines():
        digest, filename = line.split(maxsplit=1)
        if hashlib.sha256((directory / filename).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Unexpected content in {filename}")

verify_manifest(reviewed, "d19235ee664ed2273d3de451637706bd9535d4444ea60a8edd5cef6b7b8eccda")
verify_manifest(formal, "524f3d64a11faebcf627310ccb6fa6784a8ac513b152dd97ee62a2cec67d55d7")

with TemporaryDirectory(prefix="heilbronn-sampling-") as temp:
    checkout = Path(temp) / "source"
    check_call(["git", "clone", "-q", "--no-checkout", dependencies / "comparator.bundle", checkout])
    git = ["git", "-C", checkout]
    check_call([*git, "checkout", "-q", "--detach", commit])
    check_call([*git, "apply", "--check", formal / "proof.patch"])
    check_call([*git, "apply", formal / "proof.patch"])
    result = check_output([sys.executable, "-B", reviewed / "check.py",
                           "--release", formal, "--checkout", checkout])
    if result != (reviewed / "check.log").read_bytes():
        raise ValueError("Checker output differs from the independently reviewed revision")
    sys.stdout.buffer.write(result)
