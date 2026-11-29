#!/usr/bin/env python3
"""Build a self-contained source-and-receipt archive from the checked Git tree."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import tarfile
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGE_PREFIX = "coppalini-lean-checker"
SOURCE_PATHS = (
    "README.md", "CATALOG.md", "CITATION.md", "SHA256SUMS",
    "lean-toolchain", "lakefile.lean", "lake-manifest.json", "proofs", "checker",
    "scripts/compile_lean_010u.py", "scripts/compile_lean_011.py",
    "scripts/verify_archive.py", "scripts/verify_lean_011.py",
    "scripts/LeanAxiomReport011.lean", "scripts/build_lean_checker_archive.py",
)
REQUIRED_RECEIPTS = (
    "build/011-lean.log", "build/011-axioms.json", "build/011-axioms-s01-s02.log",
    "build/011-axioms-sd5.log", "build/011-axioms-s03-s06.log",
)


def run(*args: str) -> str:
    return subprocess.check_output(args, cwd=ROOT, text=True).strip()


def digest(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def require_clean_tree() -> None:
    state = run("git", "status", "--porcelain", "--untracked-files=no")
    if state:
        raise SystemExit("refusing a checker release from a modified tracked tree")


def write_statements(stage: Path) -> None:
    names = [line.strip() for line in (ROOT / "checker/statement-targets.txt").read_text().splitlines() if line.strip()]
    source = stage / "statement-query.lean"
    source.write_text(
        "import proofs.RootToPhysicsManifest011j\nimport proofs.SutureS02Unconditional011e\n" +
        "".join(f"#check {name}\n" for name in names),
        encoding="utf-8",
    )
    result = subprocess.run(
        ["lake", "env", "lean", "--root=.", str(source)], cwd=ROOT,
        env={**os.environ, "LEAN_PATH": "build:proofs"},
        capture_output=True, text=True, check=False,
    )
    if result.returncode:
        raise SystemExit("Lean statement extraction failed:\n" + result.stdout + result.stderr)
    (stage / "statements.txt").write_text(result.stdout + result.stderr, encoding="utf-8")
    source.unlink()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--run-url", required=True)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    if run("git", "rev-parse", "HEAD") != args.commit:
        raise SystemExit("release commit does not match HEAD")
    require_clean_tree()
    for relative in REQUIRED_RECEIPTS:
        if not (ROOT / relative).is_file():
            raise SystemExit(f"missing CI receipt: {relative}")

    output = args.output.resolve()
    if output.exists():
        shutil.rmtree(output)
    output.mkdir(parents=True)
    short = args.commit[:12]
    root_name = f"{PACKAGE_PREFIX}-{short}"
    archive = output / f"{root_name}.tar.gz"

    with tempfile.TemporaryDirectory(prefix="checker-release-") as temporary:
        stage = Path(temporary) / root_name
        stage.mkdir()
        base_tar = Path(temporary) / "source.tar"
        subprocess.run(
            ["git", "archive", "--format=tar", f"--prefix={root_name}/", "HEAD", "--", *SOURCE_PATHS],
            cwd=ROOT, check=True, stdout=base_tar.open("wb"),
        )
        with tarfile.open(base_tar) as source:
            source.extractall(Path(temporary), filter="data")
        for relative in REQUIRED_RECEIPTS:
            destination = stage / "receipt" / Path(relative).name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / relative, destination)
        write_statements(stage)

        receipt = {
            "schema": "coppalini/lean-checker-receipt/v0.1",
            "source_commit": args.commit,
            "ci_run": args.run_url,
            "lean_toolchain": (ROOT / "lean-toolchain").read_text().strip(),
            "mathlib_revision": json.loads((ROOT / "lake-manifest.json").read_text())["packages"][0]["rev"],
            "archive_method": "git archive from the named commit",
            "assertion": "The archive was built only after the named CI run completed its compile, source/hash, and axiom-report stages.",
        }
        (stage / "receipt.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")

        members = sorted(path for path in stage.rglob("*") if path.is_file() and path.name != "SHA256SUMS")
        lines = [f"{digest(path)}  {path.relative_to(stage).as_posix()}" for path in members]
        (stage / "SHA256SUMS").write_text("\n".join(lines) + "\n")
        with tarfile.open(archive, "w:gz", format=tarfile.PAX_FORMAT) as bundle:
            bundle.add(stage, arcname=root_name)

    (output / "SHA256SUMS").write_text(f"{digest(archive)}  {archive.name}\n")
    print(f"PASS: wrote {archive.name} from {args.commit}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
