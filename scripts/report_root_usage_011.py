#!/usr/bin/env python3
"""Inspect compiled headline theorem terms and emit a pinned root-usage report.

This is a dependency report, not a proof of mathematical necessity.  It keeps
statement and proof seeds, expression edges, and inductive-family edges separate.
"""

from __future__ import annotations

import argparse
from collections import deque
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
TARGETS = ROOT / "scripts/root_usage_targets_011.json"
INSPECTOR = ROOT / "scripts/RootUsageReport011.lean"
PREFIX = ROOT / "build/011-root-usage"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path: Path, data: object) -> None:
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def run_text(argv: list[str]) -> str:
    return subprocess.check_output(argv, cwd=ROOT, text=True).strip()


def compiled_inputs() -> dict[str, str]:
    return {
        str(path.relative_to(ROOT)): sha256(path)
        for path in sorted((ROOT / "build").rglob("*.olean*")) if path.is_file()
    }


def reachable_paths(
    seeds: list[str], graph: dict[str, dict], *, expand_families: bool
) -> dict[str, list[str]]:
    """Shortest reference paths; cycles are retained once, never truncated."""
    parents: dict[str, str | None] = {}
    queue: deque[str] = deque()
    for name in sorted(set(seeds)):
        parents[name] = None
        queue.append(name)
    while queue:
        name = queue.popleft()
        if name not in graph:
            raise ValueError(f"dependency missing from graph: {name}")
        node = graph[name]
        dependencies = node["dependencies"] if expand_families else sorted(
            set(node["typeConstants"]) | set(node["valueConstants"])
        )
        for dependency in dependencies:
            if dependency not in parents:
                parents[dependency] = name
                queue.append(dependency)
    paths = {}
    for name in parents:
        path = [name]
        parent = parents[name]
        while parent is not None:
            path.append(parent)
            parent = parents[parent]
        paths[name] = list(reversed(path))
    return paths


def theorem_report(name: str, graph: dict[str, dict], roots: set[str]) -> dict:
    node = graph.get(name)
    if node is None or node["kind"] != "theorem":
        raise ValueError(f"missing theorem in compiled graph: {name}")
    result = {"theorem": name, "module": node["moduleName"]}
    for label, key in (("statement", "typeConstants"), ("proof", "valueConstants")):
        paths = reachable_paths(node[key], graph, expand_families=False)
        full_paths = reachable_paths(node[key], graph, expand_families=True)
        found = sorted(roots & paths.keys())
        family_extra = sorted((roots & full_paths.keys()) - set(found))
        result[label] = {
            "direct_constants": node[key],
            "direct_inventory_references": sorted(roots & set(node[key])),
            "transitive_inventory_references": found,
            "shortest_paths": {root: [name] + paths[root] for root in found},
            "additional_inductive_family_references": family_extra,
            "inductive_family_paths": {
                root: [name] + full_paths[root] for root in family_extra
            },
            "expression_dependency_count": len(paths),
            "declaration_dependency_count": len(full_paths),
        }
    return result


def markdown(report: dict) -> str:
    inventory = {entry["name"]: entry for entry in report["root_inventory"]}
    rows = {row["theorem"]: row for row in report["theorems"]}
    matrix = {
        name for name, entry in inventory.items()
        if entry["category"] in {
            "root_matrix", "separate_root_matrix_encoding", "separate_signature_encoding"
        }
    }

    def render(names: list[str]) -> str:
        return ", ".join(f"`{name}`" for name in names) or "none in this inventory"

    lines = [
        "# 011 root-usage report", "",
        f"Checker source: `{report['checker_source_commit']}`. "
        f"Report checkout: `{report['report_commit']}`.", "",
        f"Coverage: **{len(report['claims'])} headline claims; "
        f"{len(report['theorems'])} distinct theorems; "
        f"{len(inventory)} named inventory definitions**.", "",
        "## Reading the report", "",
        "Statement and proof columns start from the compiled theorem's type and "
        "proof value respectively. They traverse the actual constant names in "
        "each referenced declaration's type and value, including opaque proof "
        "values. A proof term includes type annotations, so a proof-column "
        "reference alone does not establish indispensable use of a root value.", "",
        "Inductive-family expansion is reported separately: it also visits "
        "constructors and recursor families, following Lean 4.33.0's "
        "`ConstantInfo.getUsedConstantsAsSet`. It can reach a root certificate "
        "through a type's available constructors even when the particular "
        "theorem has no such expression reference. The JSON retains a shortest "
        "reference path to each reported inventory definition, and the complete inspected dependency graph is retained "
        "as `011-root-usage-graph.json`.", "",
        "These are unnormalised syntactic dependencies. They do not establish "
        "minimal hypotheses, root necessity under substitution, an empirical "
        "derivation, or dependence on an undeclared Q/Omega generator. Equal "
        "literal matrices in different modules remain separately named "
        "encodings. Provenance tags remain in their own column.", "",
        "The receipt pins source and compiled-object hashes before inspection "
        "and checks that both remain stable afterward. Their build correspondence "
        "comes from the preceding clean compilation step.", "",
        "## Matrix and signature references by claim", "",
        "This summary shows root matrix values and separately encoded signatures. The per-theorem "
        "section and JSON include finite/smooth lifts and arithmetic support.", "",
        "| Claim | Declared provenance | Statement matrix/signature references | Proof matrix/signature references |",
        "|---|---|---|---|",
    ]
    for claim in report["claims"]:
        statement, proof = set(), set()
        for theorem in claim["theorems"]:
            statement.update(rows[theorem]["statement"]["transitive_inventory_references"])
            proof.update(rows[theorem]["proof"]["transitive_inventory_references"])
        provenance = claim["certified_origins"]
        declared = ", ".join(f"`{x}`" for x in provenance) if provenance is not None else "no Certified tag list"
        lines.append(
            f"| `{claim['id']}` | {declared} | {render(sorted(statement & matrix))} "
            f"| {render(sorted(proof & matrix))} |"
        )
    lines += ["", "## Per-theorem inventory references", ""]
    for row in report["theorems"]:
        lines += [
            f"### `{row['theorem']}`", "",
            f"**Statement:** {render(row['statement']['transitive_inventory_references'])}.", "",
            f"**Proof:** {render(row['proof']['transitive_inventory_references'])}.", "",
            "**Additional inductive-family references (statement / proof):** "
            + render(row["statement"]["additional_inductive_family_references"])
            + " / " + render(row["proof"]["additional_inductive_family_references"]) + ".", "",
        ]
    lines += ["## Inventory", "", report["inventory_policy"], "",
              "| Definition | Category | Source |", "|---|---|---|"]
    for entry in report["root_inventory"]:
        lines.append(f"| `{entry['name']}` | {entry['category']} | `{entry['source']}` |")
    return "\n".join(lines) + "\n"


def self_check() -> None:
    def node(name: str, ty: list[str], value: list[str], extra: list[str] = []) -> dict:
        return {"name": name, "moduleName": "fixture", "kind": "theorem" if name == "T" else "definition",
                "typeConstants": ty, "valueConstants": value,
                "dependencies": sorted(set(ty + value + extra))}
    graph = {n["name"]: n for n in [
        node("T", ["A"], ["P"]), node("A", [], ["R", "A"]),
        node("P", [], ["S"], ["F"]), node("R", [], []),
        node("S", [], []), node("F", [], []),
    ]}
    result = theorem_report("T", graph, {"R", "S", "F"})
    assert result["statement"]["transitive_inventory_references"] == ["R"]
    assert result["proof"]["transitive_inventory_references"] == ["S"]
    assert result["proof"]["additional_inductive_family_references"] == ["F"]
    assert result["statement"]["shortest_paths"]["R"] == ["T", "A", "R"]
    for graph_in, target in (({}, "T"), ({"T": graph["T"]}, "T")):
        try:
            theorem_report(target, graph_in, {"R"})
        except ValueError:
            pass
        else:
            raise AssertionError("an incomplete graph was accepted")
    print("ROOT-USAGE SELF-CHECK PASS: cycles, statement/proof separation, family edges, missing-node rejection")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-check", action="store_true")
    args = parser.parse_args()
    if args.self_check:
        self_check()
        return 0

    PREFIX.parent.mkdir(parents=True, exist_ok=True)
    log = PREFIX.with_suffix(".log")
    receipt_path = Path(str(PREFIX) + "-receipt.json")
    receipt = {
        "schema": "CoppaliniArchitecture.RootUsageReceipt/v1",
        "started_at_utc": datetime.now(timezone.utc).isoformat(),
        "status": "RUNNING", "exit_code": None,
        "run_id": os.environ.get("GITHUB_RUN_ID"),
        "run_attempt": os.environ.get("GITHUB_RUN_ATTEMPT"),
    }
    log.write_text("", encoding="utf-8")
    for stale in (PREFIX.with_suffix(".json"), PREFIX.with_suffix(".md"),
                  Path(str(PREFIX) + "-graph.json")):
        stale.unlink(missing_ok=True)
    # A killed process must leave RUNNING, never an earlier PASS receipt.
    dump(receipt_path, receipt)
    try:
        manifest = json.loads(TARGETS.read_text(encoding="utf-8"))
        for path, expected in manifest["source_pins"].items():
            if sha256(ROOT / path) != expected:
                raise ValueError(f"source differs from checker target manifest: {path}")
        target_names = sorted({t for c in manifest["claims"] for t in c["theorems"]})
        root_names = sorted(entry["name"] for entry in manifest["root_inventory"])
        if not target_names or len(root_names) != len(set(root_names)):
            raise ValueError("empty target set or duplicate root inventory")
        graph_path = Path(str(PREFIX) + "-graph.json")
        input_path = Path(str(PREFIX) + "-input.json")
        dump(input_path, {"moduleName": manifest["target_module"], "targets": target_names, "roots": root_names})
        # Delete an old output before running the inspector so failure cannot
        # promote a stale graph or receipt.
        graph_path.unlink(missing_ok=True)
        environment = os.environ.copy()
        environment["LEAN_PATH"] = "build:proofs" + (
            ":" + environment["LEAN_PATH"] if environment.get("LEAN_PATH") else ""
        )
        command = ["lake", "env", "lean", "--run", str(INSPECTOR.relative_to(ROOT)),
                   str(input_path.relative_to(ROOT)), str(graph_path.relative_to(ROOT))]
        olean_pins = compiled_inputs()
        expected_target = "build/" + manifest["target_module"].replace(".", "/") + ".olean"
        if expected_target not in olean_pins:
            raise ValueError(f"compiled target is missing: {expected_target}")
        receipt.update({
            "command": command, "commit": run_text(["git", "rev-parse", "HEAD"]),
            "checker_source_commit": manifest["checker_source_commit"],
            "toolchain": (ROOT / "lean-toolchain").read_text().strip(),
            "lean_version": run_text(["lean", "--version"]),
            "target_manifest_sha256": sha256(TARGETS),
            "inspector_sha256": sha256(INSPECTOR),
            "compiled_project_oleans": olean_pins,
            "worktree_dirty": bool(run_text(["git", "status", "--porcelain"])),
        })
        dump(receipt_path, receipt)
        with log.open("w", encoding="utf-8") as stream:
            result = subprocess.run(command, cwd=ROOT, env=environment, stdout=stream, stderr=subprocess.STDOUT)
        if result.returncode:
            raise ValueError(f"Lean dependency inspection exited {result.returncode}; see {log.relative_to(ROOT)}")
        raw = json.loads(graph_path.read_text(encoding="utf-8"))
        if raw.get("schema") != "CoppaliniArchitecture.RootUsageGraph/v1" or raw.get("target_module") != manifest["target_module"]:
            raise ValueError("unexpected compiled dependency graph schema or module")
        graph = {node["name"]: node for node in raw["nodes"]}
        if len(graph) != len(raw["nodes"]):
            raise ValueError("duplicate declaration in dependency graph")
        rows = [theorem_report(name, graph, set(root_names)) for name in target_names]
        for name in root_names:
            if graph.get(name, {}).get("kind") != "definition":
                raise ValueError(f"root inventory is missing a compiled definition: {name}")
        if compiled_inputs() != olean_pins:
            raise ValueError("compiled project inputs changed during inspection")
        for path, expected in manifest["source_pins"].items():
            if sha256(ROOT / path) != expected:
                raise ValueError(f"proof source changed during inspection: {path}")
        if sha256(TARGETS) != receipt["target_manifest_sha256"] or sha256(INSPECTOR) != receipt["inspector_sha256"]:
            raise ValueError("inspection tool or target manifest changed during inspection")
        report = {
            "schema": "CoppaliniArchitecture.RootUsage/v1", "status": "PASS",
            "checker_source_commit": manifest["checker_source_commit"],
            "report_commit": receipt["commit"],
            "target_manifest_sha256": receipt["target_manifest_sha256"],
            "graph_sha256": sha256(graph_path), "graph_declarations": len(graph),
            "claims_source_url": manifest["claims_source_url"],
            "claims_source_sha256": manifest["claims_source_sha256"],
            "inventory_policy": manifest["inventory_policy"],
            "method": {
                "expression_edges": "Actual constants in ConstantInfo.type and value? (allowOpaque := true); no normalisation or tactic-text search.",
                "family_edges": "Additional ConstantInfo.getUsedConstantsAsSet edges for inductive constructors and recursor families.",
                "statement_seed": "Constants in the compiled theorem type.",
                "proof_seed": "Constants in the compiled theorem proof value; includes type annotations.",
                "graph_seed": "Headline theorems plus inventoried definitions, to verify their presence. Each theorem row uses only that theorem's statement or proof seeds.",
                "boundary": "Syntactic reachability; no minimality, indispensability, counterfactual root necessity or physical derivation claim.",
                "source_object_correspondence": "Receipt pins stable source and compiled object hashes. The preceding clean compile step supplies their build correspondence; this report does not establish it independently.",
            },
            "root_inventory": manifest["root_inventory"], "claims": manifest["claims"],
            "theorems": rows,
        }
        dump(PREFIX.with_suffix(".json"), report)
        PREFIX.with_suffix(".md").write_text(markdown(report), encoding="utf-8")
        receipt.update({
            "status": "PASS", "exit_code": 0,
            "headline_claims": len(manifest["claims"]), "headline_theorems": len(rows),
            "inventory_definitions": len(root_names), "graph_declarations": len(graph),
            "source_pins_verified": len(manifest["source_pins"]),
            "inputs_stable": True,
            "artifacts": {
                str(path.relative_to(ROOT)): sha256(path)
                for path in [PREFIX.with_suffix(".json"), PREFIX.with_suffix(".md"), graph_path, input_path]
            },
        })
        print(f"ROOT-USAGE PASS: {len(rows)} theorems across {len(manifest['claims'])} claims; {len(root_names)} inventory definitions")
        return 0
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        receipt["status"] = "FAIL"
        receipt["exit_code"] = 1
        receipt["error"] = str(error)
        with log.open("a", encoding="utf-8") as stream:
            stream.write(f"ROOT-USAGE FAIL: {error}\n")
        print(f"ROOT-USAGE FAIL: {error}", file=sys.stderr)
        return 1
    finally:
        receipt["finished_at_utc"] = datetime.now(timezone.utc).isoformat()
        if log.is_file():
            receipt["log_sha256"] = sha256(log)
        dump(receipt_path, receipt)


if __name__ == "__main__":
    raise SystemExit(main())
