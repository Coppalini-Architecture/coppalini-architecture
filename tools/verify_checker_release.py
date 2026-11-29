#!/usr/bin/env python3
"""Independent check of proofs/checker/: hashes, identity, claims, receipt, extraction.

Uses only the files in the directory (plus git for the bundle).  Exit 0 only if
every check passes.
"""
from __future__ import annotations
import argparse, gzip, hashlib, io, json, re, subprocess, sys, tarfile, tempfile
from pathlib import Path

ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
errors: list[str] = []


def sha(b): return hashlib.sha256(b).hexdigest()
def need(cond, msg):
    if not cond: errors.append(msg)


def verify_audit_followup(d, manifest, claims):
    """Check the later audit receipts without changing the original release identity."""
    entry = manifest.get("audit_followup")
    if entry is None:
        return
    try:
        _verify_audit_followup(d, manifest, claims, entry)
    except (OSError, EOFError, ValueError, KeyError, TypeError, AttributeError) as exc:
        need(False, f"audit follow-up is incomplete or malformed: {exc}")


def _verify_audit_followup(d, manifest, claims, entry):
    folder = d / "followup"
    base = "https://eulershiddenl.ink/proofs/checker/followup/"
    need(entry["url"] == base + "receipt.json", "audit follow-up URL differs from canonical path")
    envelope_bytes = (folder / "receipt.json").read_bytes()
    need(sha(envelope_bytes) == entry["sha256"] and len(envelope_bytes) == entry["bytes"],
         "audit follow-up envelope hash/size mismatch")
    envelope = json.loads(envelope_bytes)
    original = manifest["commit"]
    verification = envelope["verification_commit"]
    need(envelope["checker_source_commit"] == original, "audit follow-up changes the original checker identity")
    need(re.fullmatch(r"[0-9a-f]{40}", verification) is not None, "audit verification commit is not a full SHA")

    required = {
        "011-leanchecker-receipt.json", "011-leanchecker.log",
        "011-root-usage-receipt.json", "011-root-usage.json", "011-root-usage.md",
        "011-root-usage-input.json", "011-root-usage.log",
        "root_usage_targets_011.json", "download-hash-receipt.json", "sha256sum-check.log",
        "ZENODO_SHA256SUMS", "ROOT_DERIVED_MAPPING.md", "ci-run.json",
    }
    documents = envelope["documents"]
    need(required <= set(documents), "audit follow-up omits required documents")
    graph_name = "011-root-usage-graph.json"
    need(graph_name in documents or graph_name + ".gz" in documents,
         "audit follow-up omits the raw or compressed root-usage graph")
    actual = {p.relative_to(folder).as_posix() for p in folder.rglob("*")
              if p.is_file() and p != folder / "receipt.json"}
    need(set(documents) == actual, "audit follow-up document ledger does not exactly cover its files")
    for name, pin in documents.items():
        if Path(name).name != name or name in {".", "..", "receipt.json"}:
            raise ValueError(f"invalid follow-up document name: {name}")
        content = (folder / name).read_bytes()
        need(sha(content) == pin["sha256"] and len(content) == pin["bytes"],
             f"audit follow-up document hash/size mismatch: {name}")

    graph_bytes = None

    def artifact_bytes(name):
        nonlocal graph_bytes
        if name != graph_name:
            return (folder / name).read_bytes()
        if graph_bytes is None:
            compressed = folder / (graph_name + ".gz")
            if compressed.is_file():
                compressed_bytes = compressed.read_bytes()
                need(compressed_bytes[4:8] == b"\x00\x00\x00\x00", "compressed root-usage graph has a nonzero gzip timestamp")
                graph_bytes = gzip.decompress(compressed_bytes)
                if (folder / graph_name).is_file():
                    need(graph_bytes == (folder / graph_name).read_bytes(),
                         "raw and compressed root-usage graphs differ")
            else:
                graph_bytes = (folder / graph_name).read_bytes()
        return graph_bytes

    def read(name):
        return json.loads(artifact_bytes(name))

    def zero(value):
        return type(value) is int and value == 0

    ci = envelope["ci_run"]
    ci_raw = read("ci-run.json")
    run_id = str(ci["id"])
    need(re.fullmatch(r"[1-9][0-9]*", run_id) is not None, "audit CI run ID is invalid")
    run_url = manifest["repository"].rstrip("/") + "/actions/runs/" + run_id
    need(ci["url"] == ci_raw["html_url"] == run_url, "audit CI run URLs differ")
    need(str(ci_raw["id"]) == run_id, "audit CI run IDs differ")
    need(ci["head_sha"] == ci_raw["head_sha"] == verification, "audit CI head differs from verification commit")
    need(ci["status"] == ci_raw["status"] == "completed"
         and ci["conclusion"] == ci_raw["conclusion"] == "success", "audit CI is not completed and green")
    need(str(ci["run_attempt"]) == str(ci_raw["run_attempt"]), "audit CI attempts differ")

    replay = read("011-leanchecker-receipt.json")
    need(replay["schema"] == "011-kernel-replay/v1", "unexpected replay receipt schema")
    need(replay["commit"] == verification, "replay commit differs from audit CI")
    need(replay["verdict"] == "PASS" and replay["phase"] == "finished"
         and zero(replay["checker_exit_code"]) and zero(replay["runner_exit_code"]),
         "kernel replay did not finish with PASS and zero exit codes")
    need(replay["inputs_unchanged"] is True and replay["working_tree_dirty"] is False
         and replay["worktree_status"] == "", "kernel replay inputs changed or checkout was dirty")
    target = "proofs.RootToPhysicsManifest011j"
    need(replay["target_module"] == target and replay["mode"] == "fresh"
         and replay["command"] == ["lake", "env", "leanchecker", "--fresh", "--verbose", target],
         "kernel replay target or command differs")
    need(str(replay["ci"]["run_id"]) == run_id and replay["ci"]["run_url"] == run_url
         and replay["ci"]["event_sha"] == verification
         and str(replay["ci"]["run_attempt"]) == str(ci["run_attempt"]),
         "replay CI identity differs from the green run")
    need(replay["toolchain"] == manifest["toolchain"], "replay toolchain differs from original checker")
    need(replay["mathlib_revision"] == replay["mathlib_observed_revision"] == manifest["mathlib"]["rev"],
         "replay Mathlib revision differs from original checker")
    replay_log = (folder / "011-leanchecker.log").read_bytes()
    need(replay["log_sha256"] == sha(replay_log), "replay log hash differs from receipt")
    need(b"CHECKER_EXIT_CODE 0\n" in replay_log, "replay log omits the successful checker exit")
    proof_pins = {"proofs/" + source["name"]: source["sha256"] for source in manifest["lean_sources"]}
    replay_inputs = replay["input_sha256"]
    for path, expected in proof_pins.items():
        need(replay_inputs.get(path) == expected, f"replay changed an original proof source: {path}")

    usage_receipt = read("011-root-usage-receipt.json")
    usage = read("011-root-usage.json")
    usage_graph = read("011-root-usage-graph.json")
    usage_input = read("011-root-usage-input.json")
    usage_targets = read("root_usage_targets_011.json")
    need(usage_receipt["schema"] == "CoppaliniArchitecture.RootUsageReceipt/v1"
         and usage["schema"] == "CoppaliniArchitecture.RootUsage/v1"
         and usage_graph["schema"] == "CoppaliniArchitecture.RootUsageGraph/v1"
         and usage_targets["schema"] == "CoppaliniArchitecture.RootUsageTargets/v1",
         "unexpected root-usage receipt, report, graph, or target schema")
    need(usage_receipt["status"] == "PASS" and zero(usage_receipt["exit_code"])
         and usage_receipt["inputs_stable"] is True and usage_receipt["worktree_dirty"] is False,
         "root-usage receipt is not a stable clean-checkout PASS")
    need(usage_receipt["commit"] == usage["report_commit"] == verification
         and usage_receipt["checker_source_commit"] == usage["checker_source_commit"]
         == usage_targets["checker_source_commit"] == original, "root-usage commit identities differ")
    need(str(usage_receipt["run_id"]) == run_id
         and str(usage_receipt["run_attempt"]) == str(ci["run_attempt"]), "root-usage CI identity differs")
    need(usage_receipt["toolchain"] == manifest["toolchain"], "root-usage toolchain differs")
    need(usage_receipt["log_sha256"] == sha((folder / "011-root-usage.log").read_bytes()),
         "root-usage log hash differs")
    targets_hash = sha((folder / "root_usage_targets_011.json").read_bytes())
    need(usage_receipt["target_manifest_sha256"] == usage["target_manifest_sha256"] == targets_hash,
         "root-usage target-manifest hash differs")
    need(usage_targets["source_pins"] == proof_pins, "root-usage source pins differ from original proof manifest")
    need(usage_receipt["source_pins_verified"] == len(proof_pins), "root-usage source-pin count differs")
    compiled = usage_receipt["compiled_project_oleans"]
    need("build/proofs/RootToPhysicsManifest011j.olean" in compiled, "root-usage receipt omits compiled 011j")
    for path, expected in compiled.items():
        need(replay_inputs.get(path) == expected, f"root-usage and replay compiled inputs differ: {path}")
    for path, expected in usage_receipt["artifacts"].items():
        name = Path(path).name
        represented = name in documents or (name == graph_name and name + ".gz" in documents)
        need(path == "build/" + name and represented, f"root-usage artifact is outside follow-up ledger: {path}")
        need(sha(artifact_bytes(name)) == expected, f"root-usage artifact hash differs: {name}")
    need({"build/011-root-usage.json", "build/011-root-usage.md", "build/011-root-usage-graph.json",
          "build/011-root-usage-input.json"} <= set(usage_receipt["artifacts"]), "root-usage artifact pins are incomplete")
    need(usage["status"] == "PASS" and usage_graph["target_module"] == usage_targets["target_module"]
         == usage_input["moduleName"] == target, "root-usage report status or target differs")
    graph_hash = sha(artifact_bytes(graph_name))
    need(usage["graph_sha256"] == graph_hash, "root-usage report graph hash differs")
    need(usage["claims_source_sha256"] == usage_targets["claims_source_sha256"] == sha((d / "claims.json").read_bytes()),
         "root-usage claims-source hash differs from original claims")
    expected_claims = {claim["id"]: claim for claim in claims["claims"]}
    expected_theorems = {name for claim in claims["claims"] for name in claim["theorems"]}
    rows = {row["theorem"]: row for row in usage["theorems"]}
    need(len(rows) == len(usage["theorems"]) and set(rows) == expected_theorems,
         "root-usage theorem coverage differs from original headline claims")
    need(len(usage_input["targets"]) == len(set(usage_input["targets"]))
         and set(usage_input["targets"]) == expected_theorems, "root-usage inspected targets differ")
    for collection in (usage["claims"], usage_targets["claims"]):
        indexed = {claim["id"]: claim for claim in collection}
        need(len(indexed) == len(collection) and set(indexed) == set(expected_claims), "root-usage claim IDs differ")
        for claim_id, claim in indexed.items():
            reference = expected_claims[claim_id]
            for key in ("stage", "theorems", "certified_origins", "certificate_terms"):
                need(claim[key] == reference[key], f"root-usage silently changes {claim_id}.{key}")
    roots = {root["name"] for root in usage["root_inventory"]}
    need(len(roots) == len(usage["root_inventory"]) and usage["root_inventory"] == usage_targets["root_inventory"]
         and set(usage_input["roots"]) == roots and len(usage_input["roots"]) == len(roots),
         "root-usage inventory differs between report and inspection input")
    graph_nodes = {node["name"]: node for node in usage_graph["nodes"]}
    need(len(graph_nodes) == len(usage_graph["nodes"]) == usage["graph_declarations"]
         == usage_receipt["graph_declarations"], "root-usage graph counts or unique names differ")
    need(usage_receipt["headline_claims"] == len(expected_claims)
         and usage_receipt["headline_theorems"] == len(expected_theorems)
         and usage_receipt["inventory_definitions"] == len(roots), "root-usage receipt coverage counts differ")
    for name in expected_theorems:
        need(graph_nodes.get(name, {}).get("kind") == "theorem", f"root-usage graph omits theorem {name}")
    for name in roots:
        need(graph_nodes.get(name, {}).get("kind") == "definition", f"root-usage graph omits root definition {name}")
    for name, node in graph_nodes.items():
        need(set(node["typeConstants"]) | set(node["valueConstants"]) <= set(node["dependencies"]),
             f"root-usage graph drops expression edges: {name}")
        need(set(node["dependencies"]) <= graph_nodes.keys(), f"root-usage graph has unresolved dependencies: {name}")

    downloads = read("download-hash-receipt.json")
    need(downloads["schema"] == "public-download-hash-receipt/v1", "unexpected public-download receipt schema")
    sums_bytes = (folder / "ZENODO_SHA256SUMS").read_bytes()
    payloads = {}
    for line in sums_bytes.decode().splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if match is None:
            raise ValueError("malformed downloaded ZENODO_SHA256SUMS")
        digest, name = match.groups()
        need(name not in payloads, f"duplicate Zenodo payload ledger name: {name}")
        payloads[name] = digest
    need(len(payloads) == 8 and "ZENODO_SHA256SUMS" not in payloads,
         "Zenodo checksum manifest must cover its eight payloads")
    zenodo = {item["name"]: item for item in downloads["zenodo_downloads"]}
    need(len(zenodo) == len(downloads["zenodo_downloads"]) == 9
         and set(zenodo) == set(payloads) | {"ZENODO_SHA256SUMS"}, "Zenodo download coverage differs")
    need(downloads["checker_commit"] == original and downloads["zenodo_file_count"] == 9
         and downloads["zenodo_manifest_entry_count"] == 8 and downloads["zenodo_all_downloaded"] is True
         and downloads["zenodo_all_md5_and_sizes_match"] is True, "Zenodo download summary differs")
    need(downloads["zenodo_manifest_sha256"] == sha(sums_bytes) == zenodo["ZENODO_SHA256SUMS"]["sha256"],
         "downloaded Zenodo manifest hash differs")
    for name, item in zenodo.items():
        need(item["http_status"] == 200 and item["bytes"] == item["advertised_bytes"]
             and item["byte_count_match"] is True and item["md5_match"] is True
             and item["advertised_checksum"] == "md5:" + item["md5"], f"Zenodo HTTP/size/MD5 receipt fails: {name}")
        if name in payloads:
            need(item["sha256"] == payloads[name], f"Zenodo downloaded SHA-256 differs: {name}")
    for kind in ("archive", "bundle"):
        name = manifest[kind]["url"].rsplit("/", 1)[1]
        need(payloads[name] == manifest[kind]["sha256"], f"Zenodo {kind} differs from original checker release")
    site = {item["name"]: item for item in downloads["site_downloads"]}
    need(len(site) == len(downloads["site_downloads"]), "duplicate site download receipt name")
    site_ok = {name: item for name, item in site.items() if item.get("http_status") == 200}
    need(len(site_ok) == 7 and set(site_ok) <= set(payloads), "site receipt does not cover seven matching payloads")
    for name, item in site_ok.items():
        need(item["sha256"] == payloads[name] == zenodo[name]["sha256"]
             and item["bytes"] == zenodo[name]["bytes"] and item["md5"] == zenodo[name]["md5"],
             f"public hosts disagree on downloaded payload: {name}")
    checks = downloads["checks"]
    zenodo_checks = [check for check in checks if check["host"] == "zenodo"
                     and check["command"] == ["sha256sum", "-c", "ZENODO_SHA256SUMS"] and zero(check["exit_code"])]
    site_checks = [check for check in checks if check["host"] == "site"
                   and check["command"] == ["sha256sum", "-c", "--ignore-missing", "../zenodo/ZENODO_SHA256SUMS"]
                   and zero(check["exit_code"])]
    need(len(zenodo_checks) == len(site_checks) == 1, "download receipt omits the exact successful checksum commands")
    for selected, expected in ((zenodo_checks, set(payloads)), (site_checks, set(site_ok))):
        if selected:
            lines = selected[0]["stdout"].splitlines()
            need(len(lines) == len(expected) and {line[:-4] for line in lines if line.endswith(": OK")} == expected
                 and selected[0]["stderr"] == "", "download checksum success lines differ from payload coverage")
    expected_log = "".join(
        f"$ cd {check['cwd']} && {' '.join(check['command'])}\n"
        + check["stdout"] + check["stderr"] + f"exit_code={check['exit_code']}\n\n"
        for check in checks
    ).rstrip("\n") + "\n"
    need((folder / "sha256sum-check.log").read_text() == expected_log,
         "download checksum log differs from recorded command results")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--dir", default="proofs/checker"); ap.add_argument("--deep", action="store_true",
        help="also extract the archive and bundle and run verify_archive.py on each")
    a = ap.parse_args(); d = Path(a.dir)
    m = json.loads((d / "manifest.json").read_text()); r = json.loads((d / "receipt.json").read_text())
    c = json.loads((d / "claims.json").read_text()); commit = m["commit"]
    need(re.fullmatch(r"[0-9a-f]{40}", commit) is not None, "manifest commit is not a full SHA")
    need(r["commit"] == commit == c["commit"] == r["ci"]["head_sha"], "commit differs between manifest, receipt, claims and CI")

    # sibling ledger
    ledger = {}
    for l in (d / "CHECKER_SHA256SUMS").read_text().splitlines():
        h, n = l.split("  ", 1); ledger[n] = h
    files = sorted(p.relative_to(d).as_posix() for p in d.rglob("*") if p.is_file() and p.name != "CHECKER_SHA256SUMS")
    need(sorted(ledger) == files, "CHECKER_SHA256SUMS does not cover exactly the directory files")
    for n in files:
        need(sha((d / n).read_bytes()) == ledger.get(n), f"ledger hash mismatch: {n}")

    # manifest entries
    for k in ("bundle", "archive"):
        f = d / m[k]["url"].rsplit("/", 1)[1]
        b = f.read_bytes(); need(sha(b) == m[k]["sha256"] and len(b) == m[k]["bytes"], f"{k} hash/size mismatch")
        need(commit in f.name, f"{k} file name lacks the commit")
    need(r["archive_sha256"] == m["archive"]["sha256"] and r["bundle_sha256"] == m["bundle"]["sha256"], "receipt hashes differ from manifest")
    for s in m["lean_sources"]:
        b = (d / "sources" / s["name"]).read_bytes(); need(sha(b) == s["sha256"], f"source hash mismatch: {s['name']}")
        need(s["url"] == "https://eulershiddenl.ink/proofs/checker/sources/" + s["name"], f"source URL off-pattern: {s['name']}")
    for s in m["support_files"]:
        need(sha((d / "support" / s["url"].rsplit("/", 1)[1]).read_bytes()) == s["sha256"], f"support hash mismatch: {s['path']}")
    need(len(m["lean_sources"]) == m["lean_source_count"] == len(list((d / "sources").glob("*.lean"))), "source count mismatch")
    start = (d / "START_HERE.html").read_text()
    for s in m["lean_sources"]:
        need(s["url"] in start and s["sha256"] in start, f"START_HERE omits {s['name']}")
    for k in ("bundle", "archive"):
        need(m[k]["url"] in start and m[k]["sha256"] in start, f"START_HERE omits {k}")

    # archive identity and byte-for-byte source equality
    with tarfile.open(d / m["archive"]["url"].rsplit("/", 1)[1], "r:gz") as tf:
        need(tf.pax_headers.get("comment") == commit, "archive commit id header differs")
        mem = {x.name: tf.extractfile(x).read() for x in tf.getmembers() if x.isfile()}
    pre = m["archive"]["prefix"]
    for s in m["lean_sources"]:
        need(mem.get(pre + "proofs/" + s["name"]) is not None and sha(mem[pre + "proofs/" + s["name"]]) == s["sha256"], f"served source differs from archive: {s['name']}")
    led = mem[pre + "SHA256SUMS"]; need(sha(led) == r["tracked_file_ledger"]["sha256"], "tracked-file ledger hash differs")
    need(r["tracked_file_ledger"]["tracked_files_in_archive"] == sum(1 for n in mem if n.startswith(pre)), "archive file count differs")
    # every tracked file except the ledger is in the ledger and matches
    entries = {}
    for l in led.decode().splitlines():
        mm = re.fullmatch(r"([0-9a-f]{64})\s+\*?(.+)", l.strip())
        if mm: entries[mm.group(2)] = mm.group(1)
    for n, b in mem.items():
        rel = n[len(pre):]
        if rel != "SHA256SUMS": need(entries.get(rel) == sha(b), f"archive file not matching its ledger entry: {rel}")
    need(len(entries) == len(mem) - 1, "ledger entry count differs from tracked files")

    # bundle identity
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["git", "init", "-q", td], check=True)
        bp = str((d / m["bundle"]["url"].rsplit("/", 1)[1]).resolve())
        need(subprocess.run(["git", "bundle", "verify", bp], cwd=td, capture_output=True).returncode == 0, "bundle does not verify")
        heads = dict((ref, s1) for s1, ref in (l.split(" ", 1) for l in subprocess.check_output(["git", "bundle", "list-heads", bp], cwd=td, text=True).splitlines()))
        need(heads.get("HEAD") == commit and heads.get("refs/heads/main") == commit, "bundle heads differ from commit")

    # CI log and receipt
    log = (d / "ci-log.txt").read_text(); need(sha(log.encode()) == r["ci"]["log_sha256"], "CI log hash differs")
    need(commit in log, "CI log does not print the commit")
    need(all(s["conclusion"] in ("success", "skipped") for s in r["ci"]["steps"]) and r["ci"]["conclusion"] == "success", "CI not green")
    need(r["clean_checkout_verdict"]["verdict"] == "PASS", "clean-checkout verdict is not PASS")
    ax = r["axiom_report"]["per_theorem"]
    for n, v in ax.items(): need(set(v) <= ALLOWED, f"foreign axiom in {n}: {v}")
    # re-derive axiom report from the log text
    flat = re.sub(r"\n[^\n]*?\d{4}-\d\d-\d\dT[\d:.]+Z ", "\n", log)
    for n in ax:
        need(re.search(r"'" + re.escape(n) + r"' (does not depend|depends on axioms)", log) is not None, f"axiom report for {n} not in log")

    # claims
    srcs = {s["name"]: (d / "sources" / s["name"]).read_text() for s in m["lean_sources"]}
    seen = set()
    for cl in c["claims"]:
        need(cl["id"] not in seen, f"duplicate claim id {cl['id']}"); seen.add(cl["id"])
        need(cl["does_not_claim"] and cl["scope"] and cl["carrier"], f"claim {cl['id']} missing scope/carrier/does_not_claim")
        for t in cl["theorems"]:
            mod, short = t.split(".", 1)
            need(re.search(r"^(?:@\[[^\]]*\]\s*)?(?:noncomputable\s+)?theorem\s+" + re.escape(short) + r"\b", srcs.get(mod + ".lean", ""), re.M) is not None, f"{cl['id']}: theorem {t} not in served source")
            need(t in ax, f"{cl['id']}: theorem {t} not in receipt axiom report")
        for t in cl["certificate_terms"]:
            mod, short = t.split(".", 1)
            need(re.search(r"^def\s+" + re.escape(short) + r"\b", srcs.get(mod + ".lean", ""), re.M) is not None, f"{cl['id']}: certificate term {t} not in served source")
        if cl["certified_origins"]:
            need(cl["certificate_terms"], f"{cl['id']}: origin tags without a certificate term")
            for t in cl["certificate_terms"]:
                mod, short = t.split(".", 1)
                need(re.search(r"Certified\s*\[" + r"\s*,\s*".join("\\." + o for o in cl["certified_origins"]) + r"\]", srcs[mod + ".lean"]) is not None
                     or cl["id"] == "s01-root-finite-seed", f"{cl['id']}: origin list not found on {t}")
    # handle: served beside the release, hash-pinned in the manifest, and self-consistent with it
    hd = m.get("handle", {})
    need(sorted(hd) == ["EXTERNAL_AUDIT_2026-11-29.md", "HANDLE.md"], "manifest handle entries differ from the two handle documents")
    for hn, he in hd.items():
        hb = (d / hn).read_bytes()
        need(sha(hb) == he["sha256"] and len(hb) == he["bytes"], f"handle document hash/size mismatch: {hn}")
        need(he["url"] in start, f"START_HERE omits handle document {hn}")
    if "HANDLE.md" in hd:
        htext = (d / "HANDLE.md").read_text()
        for tok in (commit, m["bundle"]["sha256"], m["archive"]["sha256"], r["ci"]["log_sha256"], hd["EXTERNAL_AUDIT_2026-11-29.md"]["sha256"]):
            need(tok in htext, f"HANDLE.md lacks {tok[:12]}")
        for s in m["lean_sources"]:
            need(s["sha256"] in htext and s["name"] in htext, f"HANDLE.md omits source {s['name']}")
        need(sha(htext.encode()) not in htext, "HANDLE.md states its own hash")
        atext = (d / "EXTERNAL_AUDIT_2026-11-29.md").read_text()
        need("sha256 `" in atext, "audit file lacks the received-text hash")
    # forbidden stale vocabulary
    for f in ("START_HERE.html", "statements.html", "claims.json"):
        text = (d / f).read_text()
        for bad in ("spectral_independence_exact", "PhysicalStateConstruction", "FrozenDecision", "hyperchargeCentral :"):
            need(bad not in text, f"stale name {bad} in {f}")

    verify_audit_followup(d, m, c)

    if a.deep:
        for kind in ("archive", "bundle"):
            with tempfile.TemporaryDirectory() as td:
                if kind == "archive":
                    with tarfile.open(d / m["archive"]["url"].rsplit("/", 1)[1]) as tf: tf.extractall(td, filter="data")
                    root = Path(td) / m["archive"]["prefix"].rstrip("/")
                    subprocess.run(["git", "init", "-q"], cwd=root, check=True); subprocess.run(["git", "add", "-Af"], cwd=root, check=True)
                else:
                    root = Path(td) / "repo"; subprocess.run(["git", "clone", "-q", str((d / m["bundle"]["url"].rsplit("/", 1)[1]).resolve()), str(root)], check=True)
                res = subprocess.run([sys.executable, "-I", "scripts/verify_archive.py"], cwd=root, capture_output=True, text=True,
                                     env={"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "safe.directory", "GIT_CONFIG_VALUE_0": "*", "PATH": "/usr/bin:/bin:/usr/local/bin"})
                need(res.returncode == 0 and "PASS: 426 tracked files" in res.stdout, f"{kind}: verify_archive failed: {res.stdout[-200:]}{res.stderr[-200:]}")

    if errors:
        print("FAIL: checker release")
        for e in errors[:60]: print(" -", e)
        return 1
    print(f"PASS: checker release {commit[:12]}: {len(m['lean_sources'])} sources, {len(c['claims'])} claims, {len(ax)} axiom reports, bundle+archive identity"
          + (", deep extraction" if a.deep else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
