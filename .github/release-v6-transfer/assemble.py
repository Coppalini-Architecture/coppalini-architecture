#!/usr/bin/env python3
"""Assemble the approved version 6 ZIP locally and verify its complete Git tree."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import tempfile


TRANSFER = Path(__file__).resolve().parent
ROOT = TRANSFER.parents[1]
TRANSFER_RELATIVE = ".github/release-v6-transfer"
WORKFLOW_RELATIVE = ".github/workflows/version-6-transfer.yml"
EXPECTED_WORKFLOW_SHA256 = "dd2ecbc80bd9891dc89d8dd6b773c70c5936d1457c33a1c1a2d8d39c72b008aa"
ZIP_RELATIVE = "papers/exact-read-physical-field-theory/Exact_Read_Physical_Field_Theory_Source_and_Checks.zip"
EXPECTED_BYTES = 34196440
EXPECTED_SHA256 = "16a8d50dad8322a81c6063de949a60a6e12633886052f84f5a7e422d4de7f644"
EXPECTED_BLOB = "002a2c8565d909115986bcb4fac9ce038ad4db54"
EXPECTED_TREE = "44979e2cf05d2b0ebc0376d5a0eaa9fb58003c67"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit("FAIL: " + message)


def git(*arguments: str) -> str:
    return subprocess.check_output(["git", "-C", str(ROOT), *arguments], text=True).strip()


def file_path(relative: str) -> Path:
    path = PurePosixPath(relative)
    require(not path.is_absolute() and ".." not in path.parts, "unsafe manifest path")
    result = ROOT.joinpath(*path.parts)
    require(not any(p.is_symlink() for p in (result, *result.parents) if p != ROOT.parent),
            "symlink in manifest path")
    require(result.resolve().is_relative_to(ROOT), "manifest path leaves repository")
    return result


def verify_bytes(data: bytes, record: dict) -> None:
    require(len(data) == record["bytes"], "byte count: " + record["path"])
    require(hashlib.sha256(data).hexdigest() == record["sha256"], "SHA-256: " + record["path"])
    blob = hashlib.sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest()
    require(blob == record["git_blob_sha"], "Git blob: " + record["path"])


def main() -> None:
    require(TRANSFER == ROOT / TRANSFER_RELATIVE, "unexpected assembly directory")
    require(Path(git("rev-parse", "--show-toplevel")).resolve() == ROOT, "unexpected repository root")
    require(not git("status", "--porcelain"), "assembly requires a clean checkout")
    workflow = file_path(WORKFLOW_RELATIVE)
    require(workflow.is_file(), "expected one-time transfer workflow")
    require(hashlib.sha256(workflow.read_bytes()).hexdigest() == EXPECTED_WORKFLOW_SHA256,
            "one-time transfer workflow hash mismatch")
    manifest = json.loads((TRANSFER / "transfer_manifest.json").read_text(encoding="utf-8"))
    require(manifest["staging_directory"] == TRANSFER_RELATIVE, "unexpected staging directory")
    require(manifest["expected_final_tree"] == EXPECTED_TREE, "unexpected final tree")
    payload = manifest["payload"]
    require((payload["path"], payload["bytes"], payload["sha256"], payload["git_blob_sha"])
            == (ZIP_RELATIVE, EXPECTED_BYTES, EXPECTED_SHA256, EXPECTED_BLOB), "unexpected payload")
    chunks = manifest["chunks"]
    require(len(chunks) == 5, "expected five ordered chunks")
    expected_names = {"assemble.py", "transfer_manifest.json"} | {f"zip.part{i:03d}" for i in range(5)}
    require({p.name for p in TRANSFER.iterdir()} == expected_names, "unexpected transfer-directory members")
    require(all(p.is_file() and not p.is_symlink() for p in TRANSFER.iterdir()), "invalid transfer member")
    other_files = manifest["other_final_files"]
    require(len(other_files) == 10 and len({r["path"] for r in other_files}) == 10,
            "expected ten other release files")
    for record in other_files:
        require(record["path"] not in {ZIP_RELATIVE, WORKFLOW_RELATIVE} and not record["path"].startswith(TRANSFER_RELATIVE + "/"),
                "invalid release-file path")
        verify_bytes(file_path(record["path"]).read_bytes(), record)
    target = file_path(ZIP_RELATIVE)
    require(target.is_file(), "expected preceding ZIP in checkout")
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="wb", prefix=target.name + ".v6-", suffix=".tmp",
                                         dir=target.parent, delete=False) as output:
            temporary = Path(output.name)
            digest = hashlib.sha256()
            blob = hashlib.sha1(f"blob {EXPECTED_BYTES}\0".encode("ascii"))
            written = 0
            for i, record in enumerate(chunks):
                name = f"zip.part{i:03d}"
                require(record["order"] == i and record["filename"] == name
                        and record["path"] == TRANSFER_RELATIVE + "/" + name, "chunk order/path mismatch")
                data = file_path(record["path"]).read_bytes()
                verify_bytes(data, record)
                output.write(data)
                digest.update(data)
                blob.update(data)
                written += len(data)
            output.flush()
            os.fsync(output.fileno())
        require(written == EXPECTED_BYTES, "assembled byte count")
        require(digest.hexdigest() == EXPECTED_SHA256, "assembled SHA-256")
        require(blob.hexdigest() == EXPECTED_BLOB, "assembled Git blob")
        os.chmod(temporary, 0o644)
        os.replace(temporary, target)
        temporary = None
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    workflow.unlink()
    shutil.rmtree(TRANSFER)
    intended_paths = [r["path"] for r in other_files] + [ZIP_RELATIVE, TRANSFER_RELATIVE, WORKFLOW_RELATIVE]
    git("add", "-A", "--", *intended_paths)
    tree = git("write-tree")
    require(tree == EXPECTED_TREE, "final Git tree differs: " + tree)
    print(json.dumps({"status": "pass", "bytes": EXPECTED_BYTES, "sha256": EXPECTED_SHA256,
                      "git_blob_sha": EXPECTED_BLOB, "tree": tree,
                      "transfer_directory_removed": TRANSFER_RELATIVE,
                      "control_workflow_removed": WORKFLOW_RELATIVE}, indent=2))


if __name__ == "__main__":
    main()
