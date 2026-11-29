#!/usr/bin/env python3
"""Replay the compiled 011j import closure with Lean 4.33.0's own kernel.

`leanchecker` is the toolchain-distributed successor to `lean4checker`.
The --fresh pass rechecks imported and target declarations in an empty
environment. It is a separate kernel pass, not an independent implementation
of the kernel. The source/axiom gate remains scripts/verify_lean_011.py.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
TARGET = "proofs.RootToPhysicsManifest011j"
TOOLCHAIN = "leanprover/lean4:v4.33.0"
COMMAND = ["lake", "env", "leanchecker", "--fresh", "--verbose", TARGET]


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def write_receipt(path: Path, receipt: dict) -> None:
    temporary = path.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def capture(root: Path, command: list[str], environment: dict[str, str]) -> str:
    result = subprocess.run(
        command, cwd=root, env=environment, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60,
    )
    if result.returncode:
        raise RuntimeError(
            f"{command!r} exited {result.returncode}: {result.stderr.strip()}"
        )
    return result.stdout.strip()


def input_hashes(root: Path) -> dict[str, str]:
    paths = set((root / "proofs").glob("*.lean"))
    paths.update((root / "build").rglob("*.olean*"))
    paths.update(root / name for name in (
        "lean-toolchain", "lakefile.lean", "lake-manifest.json",
        "scripts/compile_lean_010u.py", "scripts/compile_lean_011.py",
        "scripts/verify_lean_010s.py", "scripts/verify_lean_011.py",
        "scripts/replay_lean_011.py",
        ".github/workflows/lean-root-to-physics-011.yml",
    ))
    return {
        str(path.relative_to(root)): sha256(path)
        for path in sorted(paths) if path.is_file()
    }


def run(root: Path = ROOT, timeout_seconds: int = 1800) -> int:
    root = root.resolve()
    output_dir = root / "build"
    output_dir.mkdir(parents=True, exist_ok=True)
    log = output_dir / "011-leanchecker.log"
    receipt_path = output_dir / "011-leanchecker-receipt.json"
    environment = os.environ.copy()
    environment["LEAN_PATH"] = os.pathsep.join(
        [str(root / "build"), str(root / "proofs")]
        + ([environment["LEAN_PATH"]] if environment.get("LEAN_PATH") else [])
    )
    run_id = environment.get("GITHUB_RUN_ID")
    repository = environment.get("GITHUB_REPOSITORY")
    server = environment.get("GITHUB_SERVER_URL", "https://github.com")
    receipt = {
        "schema": "011-kernel-replay/v1",
        "verdict": "FAIL",
        "phase": "preflight",
        "started_at": utc_now(),
        "command": COMMAND,
        "target_module": TARGET,
        "mode": "fresh",
        "scope": "Target module and its transitive imported environment",
        "checker": "Lean toolchain leanchecker; same Lean kernel implementation",
        "limits": [
            "Unsafe and partial constants are skipped by Lean.Environment.replay.",
            "Axioms are admitted as axioms; the separate theorem-axiom gate is required.",
            "This receipt concerns kernel acceptance of compiled declarations.",
        ],
        "axiom_gate": "scripts/verify_lean_011.py --log build/011-lean.log",
        "timeout_seconds": timeout_seconds,
        "checker_exit_code": None,
        "ci": {
            "repository": repository,
            "run_id": run_id,
            "run_attempt": environment.get("GITHUB_RUN_ATTEMPT"),
            "run_url": f"{server}/{repository}/actions/runs/{run_id}" if run_id and repository else None,
            "job": environment.get("GITHUB_JOB"),
            "workflow": environment.get("GITHUB_WORKFLOW"),
            "workflow_ref": environment.get("GITHUB_WORKFLOW_REF"),
            "event_sha": environment.get("GITHUB_SHA"),
        },
    }
    # Invalidate a previous PASS before any subprocess can be interrupted.
    # A killed run must leave an incomplete failure receipt, never old success.
    hashes = output_dir / "011-leanchecker.sha256"
    hashes.unlink(missing_ok=True)
    write_receipt(receipt_path, receipt)
    exit_code = 1
    with log.open("wb") as output:
        try:
            if timeout_seconds < 1:
                raise ValueError("timeout_seconds must be positive")
            if shutil.which("lake", path=environment.get("PATH")) is None:
                raise RuntimeError("LAKE UNAVAILABLE: kernel replay was not run")
            receipt["commit"] = capture(root, ["git", "rev-parse", "HEAD"], environment)
            receipt["tree"] = capture(root, ["git", "rev-parse", "HEAD^{tree}"], environment)
            receipt["worktree_status"] = capture(
                root, ["git", "status", "--porcelain", "--untracked-files=all"], environment,
            )
            receipt["working_tree_dirty"] = bool(receipt["worktree_status"])
            receipt["toolchain"] = (root / "lean-toolchain").read_text().strip()
            if receipt["toolchain"] != TOOLCHAIN:
                raise RuntimeError(f"Expected toolchain {TOOLCHAIN}, found {receipt['toolchain']}")
            receipt["lean_version"] = capture(root, ["lake", "env", "lean", "--version"], environment)
            if not re.search(r"\bversion 4\.33\.0(?:[, )]|$)", receipt["lean_version"]):
                raise RuntimeError(f"Unexpected running Lean: {receipt['lean_version']}")
            checker_binary = Path(capture(
                root, ["lake", "env", "sh", "-c", "command -v leanchecker"], environment,
            ))
            if not checker_binary.is_file():
                raise RuntimeError("LEANChecker UNAVAILABLE: no checker executable resolved")
            receipt["checker_binary_sha256"] = sha256(checker_binary)
            manifest = json.loads((root / "lake-manifest.json").read_text())
            mathlib = [package for package in manifest["packages"] if package["name"] == "mathlib"]
            if len(mathlib) != 1:
                raise RuntimeError("Expected exactly one pinned Mathlib dependency")
            receipt["mathlib_revision"] = mathlib[0]["rev"]
            mathlib_path = root / manifest["packagesDir"] / "mathlib"
            actual_mathlib = capture(mathlib_path, ["git", "rev-parse", "HEAD"], environment)
            receipt["mathlib_observed_revision"] = actual_mathlib
            if actual_mathlib != receipt["mathlib_revision"]:
                raise RuntimeError("Materialized Mathlib revision differs from the tracked manifest")
            target_olean = root / "build" / (TARGET.replace(".", "/") + ".olean")
            if not target_olean.is_file() or target_olean.stat().st_size == 0:
                raise RuntimeError(f"Missing compiled target: {target_olean.relative_to(root)}")
            receipt["input_sha256"] = input_hashes(root)
            output.write(("COMMAND " + " ".join(COMMAND) + "\n").encode())
            output.flush()
            receipt["phase"] = "replaying"
            write_receipt(receipt_path, receipt)
            print(f"Replaying {TARGET} with Lean's fresh-environment checker", flush=True)
            process = subprocess.Popen(
                COMMAND, cwd=root, env=environment, stdout=output,
                stderr=subprocess.STDOUT, start_new_session=True,
            )
            try:
                checker_exit = process.wait(timeout=timeout_seconds)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGTERM)
                try:
                    process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    os.killpg(process.pid, signal.SIGKILL)
                    process.wait()
                exit_code = 124
                raise RuntimeError(f"Kernel replay exceeded {timeout_seconds} seconds")
            receipt["checker_exit_code"] = checker_exit
            output.write(f"\nCHECKER_EXIT_CODE {checker_exit}\n".encode())
            receipt["inputs_unchanged"] = input_hashes(root) == receipt["input_sha256"]
            if not receipt["inputs_unchanged"]:
                raise RuntimeError("Replay inputs changed while the checker was running")
            if checker_exit != 0:
                exit_code = checker_exit if 0 < checker_exit < 256 else 1
                raise RuntimeError(f"Kernel replay exited {checker_exit}")
            receipt["verdict"] = "PASS"
            exit_code = 0
        except (OSError, ValueError, KeyError, RuntimeError, subprocess.SubprocessError) as error:
            receipt["error"] = str(error)
            output.write(f"\nREPLAY_FAIL {error}\n".encode())
            print(f"011 KERNEL REPLAY FAIL: {error}", file=sys.stderr, flush=True)
    receipt["finished_at"] = utc_now()
    receipt["phase"] = "finished"
    receipt["runner_exit_code"] = exit_code
    receipt["log"] = str(log.relative_to(root))
    receipt["log_sha256"] = sha256(log)
    write_receipt(receipt_path, receipt)
    hashes.write_text("".join(
        f"{sha256(path)}  {path.name}\n" for path in (log, receipt_path)
    ))
    print(f"011 KERNEL REPLAY {receipt['verdict']}: {receipt_path.relative_to(root)}", flush=True)
    print(f"Log SHA-256: {receipt['log_sha256']}", flush=True)
    return exit_code


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timeout-seconds", type=int, default=1800)
    args = parser.parse_args()
    return run(timeout_seconds=args.timeout_seconds)


if __name__ == "__main__":
    raise SystemExit(main())
