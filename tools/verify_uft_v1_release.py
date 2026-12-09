#!/usr/bin/env python3
"""Verify the public Unified Field Theory v1.0 release package.

Run from the repository root:
    python3 -I tools/verify_uft_v1_release.py
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import tarfile
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "papers/unified-field-theory/v1"
ARCHIVE = ROOT / "papers/unified-field-theory/Unified_Field_Theory_v1.0.tar.gz"
ARCHIVE_SUM = ROOT / "papers/unified-field-theory/Unified_Field_Theory_v1.0.tar.gz.sha256"
COMMIT = "312aedb76dc04216245a2a2f3f0d23f9727ca0be"
ARTIFACT_SHA = "de61d2269d4b556e47e5492be8912ff2272072f14f46f2c8fe751b0deadac86a"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fail(message: str) -> None:
    raise SystemExit("FAIL: " + message)


def read_manifest() -> dict[str, str]:
    entries: dict[str, str] = {}
    for raw in (PACKAGE / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        try:
            expected, name = raw.split("  ", 1)
        except ValueError:
            fail("malformed SHA256SUMS line")
        if len(expected) != 64 or any(c not in "0123456789abcdef" for c in expected):
            fail("invalid SHA-256 value in manifest")
        if not name or "/" in name or name in entries:
            fail("invalid or duplicate manifest filename")
        entries[name] = expected
    return entries


def main() -> int:
    required = {
        "README.md", "START_HERE.md", "REPLAY.md", "LICENSE-STATUS.md", "CI_RECEIPT.json", "CLAIMS.json",
        "unified_field_theory.pdf", "unified_field_theory.tex",
        "uft_verification_record.pdf", "uft_verification_record.tex",
        "check_uft.py", "check_card.py", "check_ci_artifact.py", "crosscheck_paper.py", "check_closure.py", "requirements.txt",
        "RESULTS.txt", "RESULTS_card.txt", "RESULTS_ci_artifact.txt", "RESULTS_closure.txt",
        "lean-011-ci-46299956623.zip", "coppalini-architecture-312aedb.bundle", "index.html",
    }
    entries = read_manifest()
    if set(entries) != {p.name for p in PACKAGE.iterdir() if p.is_file() and p.name != "SHA256SUMS"}:
        fail("SHA256SUMS does not cover exactly the package files")
    if not required <= set(entries):
        fail("release package omits a required file")
    for name, expected in entries.items():
        if digest(PACKAGE / name) != expected:
            fail("checksum mismatch: " + name)

    ci = json.loads((PACKAGE / "CI_RECEIPT.json").read_text(encoding="utf-8"))
    claims = json.loads((PACKAGE / "CLAIMS.json").read_text(encoding="utf-8"))
    if ci["source"]["commit"] != COMMIT or claims["source_commit"] != COMMIT:
        fail("source commit differs between release records")
    if ci["artifact"]["sha256"] != ARTIFACT_SHA or digest(PACKAGE / ci["artifact"]["archive"]) != ARTIFACT_SHA:
        fail("Lean CI artifact hash differs from its receipt")
    if (PACKAGE / ci["artifact"]["archive"]).stat().st_size != ci["artifact"]["bytes"]:
        fail("Lean CI artifact byte count differs from its receipt")
    if ci["fresh_kernel_replay"]["command"] != [
        "lake", "env", "leanchecker", "--fresh", "--verbose", "proofs.RootToPhysicsManifest011j"
    ]:
        fail("fresh Lean replay command differs from declared command")
    if len(claims.get("claims", [])) != 11:
        fail("claim register has an unexpected row count")
    artifact_reader = subprocess.run(
        [sys.executable, "-I", str(PACKAGE / "check_ci_artifact.py")],
        cwd=PACKAGE,
        capture_output=True,
        text=True,
    )
    if artifact_reader.returncode != 0 or artifact_reader.stdout != (PACKAGE / "RESULTS_ci_artifact.txt").read_text(encoding="utf-8"):
        fail("Lean CI artifact reader differs from its retained receipt")

    archive_line = ARCHIVE_SUM.read_text(encoding="utf-8").strip().split("  ")
    if len(archive_line) != 2 or archive_line[1] != ARCHIVE.name or archive_line[0] != digest(ARCHIVE):
        fail("archive sidecar does not match the archive bytes")
    with tarfile.open(ARCHIVE, "r:gz") as tar:
        members = {member.name.removeprefix("./") for member in tar.getmembers() if member.isfile()}
    if members != set(entries) | {"SHA256SUMS"}:
        fail("archive contents differ from canonical package")

    verified = subprocess.run(
        ["git", "-C", str(ROOT), "bundle", "verify", str(PACKAGE / "coppalini-architecture-312aedb.bundle")],
        capture_output=True,
        text=True,
    )
    if verified.returncode != 0 or COMMIT not in verified.stdout:
        fail("source bundle does not verify at the pinned commit")

    for page, marker in (
        (ROOT / "unified-field-theory/index.html", "Exact-Read Physical Field Theory"),
        (PACKAGE / "index.html", "Canonical release package"),
        (ROOT / "proofs/uft-v1/START_HERE.html", "leanchecker --fresh"),
    ):
        if marker not in page.read_text(encoding="utf-8"):
            fail("public route lacks required marker: " + str(page.relative_to(ROOT)))

    print("PASS: Unified Field Theory v1.0 package, archive, source bundle, and public routes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
