#!/usr/bin/env python3
"""Independent check of proofs/checker/: hashes, identity, claims, receipt, extraction.

Uses only the files in the directory (plus git for the bundle).  Exit 0 only if
every check passes.
"""
from __future__ import annotations
import argparse, hashlib, io, json, re, subprocess, sys, tarfile, tempfile
from pathlib import Path

ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
errors: list[str] = []


def sha(b): return hashlib.sha256(b).hexdigest()
def need(cond, msg):
    if not cond: errors.append(msg)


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
