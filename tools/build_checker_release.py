#!/usr/bin/env python3
"""Build /proofs/checker/ from a release bundle, a git-archive tarball and a CI run.

Proof inputs are bytes produced from one commit: sources, ledgers and scripts
are taken from the tarball, and every cross-check
(archive commit id, bundle HEAD, CI head SHA, CI-printed SHA) must agree.
An existing audit follow-up is retained only for that same checker-source commit.
"""
from __future__ import annotations

import argparse, hashlib, html, io, json, re, subprocess, sys, tarfile, tempfile
from pathlib import Path

BASE = "https://eulershiddenl.ink/proofs/checker/"
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
HANDLE_DOCS = ("HANDLE.md", "EXTERNAL_AUDIT_2026-11-29.md")
SUPPORT = [
    "lakefile.lean", "lake-manifest.json", "lean-toolchain", "SHA256SUMS", "ALIASES.json",
    "scripts/compile_lean_011.py", "scripts/compile_lean_010u.py",
    "scripts/verify_lean_011.py", "scripts/verify_lean_010s.py", "scripts/verify_archive.py",
    ".github/workflows/lean-root-to-physics-011.yml", "proofs/011_ROOT_TO_PHYSICS_INDEX.md",
]


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def fail(msg: str):
    raise SystemExit("FAIL: " + msg)


def git(*args, cwd=None) -> str:
    return subprocess.check_output(["git", *args], cwd=cwd, text=True).strip()


def parse_ci_log(raw: str):
    """Return {step: [text lines]} with the runner prefix removed."""
    steps: dict[str, list[str]] = {}
    for line in raw.lstrip("﻿").splitlines():
        parts = line.split("\t", 2)
        if len(parts) < 3:
            continue
        _job, step, rest = parts
        rest = rest.lstrip("﻿")
        m = re.match(r"\d{4}-\d\d-\d\dT[\d:.]+Z ?(.*)", rest)
        steps.setdefault(step, []).append(m.group(1) if m else rest)
    return steps


def parse_axioms(steps: dict[str, list[str]]):
    out = {}
    for lines in steps.values():
        text = "\n".join(lines)
        for name, tail in re.findall(r"'([A-Za-z0-9_.']+)' (does not depend on any axioms|depends on axioms: \[[^\]]*\])", text):
            if tail.startswith("does not"):
                out[name] = []
            else:
                body = tail.split("[", 1)[1].rstrip("]")
                out[name] = [a.strip() for a in re.split(r",\s*", re.sub(r"\s+", " ", body)) if a.strip()]
    return out


def statement_of(sources: dict[str, bytes], qualified: str):
    module, short = qualified.split(".", 1)
    data = sources.get(module + ".lean")
    if data is None:
        fail(f"no source for module {module}")
    text = data.decode("utf-8")
    m = re.search(r"^(?:@\[[^\]]*\]\s*)?(?:noncomputable\s+)?(theorem|def|lemma)\s+" + re.escape(short) + r"\b", text, re.M)
    if not m:
        fail(f"declaration not found: {qualified}")
    line = text.count("\n", 0, m.start()) + 1
    end = text.find(":=", m.start())
    decl = text[m.start(): end if end > 0 else m.start() + 600].strip()
    return decl[:1800], line


def load_audit_followup(out: Path, commit: str):
    """Retain the separately recorded addendum without rewriting its bytes."""
    path = out / "followup" / "receipt.json"
    if not path.is_file():
        return None
    raw = path.read_bytes()
    doc = json.loads(raw)
    if doc.get("schema") != "CoppaliniArchitecture.CheckerAuditFollowup/v1":
        fail("unrecognized audit follow-up receipt schema")
    if doc.get("checker_source_commit") != commit:
        fail("audit follow-up receipt belongs to a different checker-source commit")
    ci = doc.get("ci_run", {})
    if not all(k in ci for k in ("id", "url", "head_sha", "status", "conclusion")):
        fail("audit follow-up receipt lacks its CI identity and status")
    if ci["head_sha"] != doc.get("verification_commit"):
        fail("audit follow-up CI head differs from its verification commit")
    return ({"url": BASE + "followup/receipt.json", "sha256": sha(raw), "bytes": len(raw)}, doc)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bundle", required=True)
    ap.add_argument("--archive", required=True)
    ap.add_argument("--ci-log", required=True)
    ap.add_argument("--ci-run", required=True)
    ap.add_argument("--claims", default="tools/checker_claims_v9.json")
    ap.add_argument("--out", default="proofs/checker")
    ap.add_argument("--handle-dir", default="tools/checker_handle_v9",
                    help="directory holding HANDLE.md and the verbatim external audit, served beside the release")
    ap.add_argument("--ledger-only", action="store_true",
                    help="rewrite CHECKER_SHA256SUMS after tools/render_site_topology.py has rewritten page navigation")
    a = ap.parse_args()
    if a.ledger_only:
        write_ledger(Path(a.out))
        return

    bundle, archive = Path(a.bundle), Path(a.archive)
    abytes, bbytes = archive.read_bytes(), bundle.read_bytes()
    ci_raw = Path(a.ci_log).read_text(encoding="utf-8")
    run = json.loads(Path(a.ci_run).read_text())

    # ---- identity cross-checks
    with tarfile.open(fileobj=io.BytesIO(abytes), mode="r:gz") as tf:
        commit = tf.pax_headers.get("comment", "")
        if not re.fullmatch(r"[0-9a-f]{40}", commit):
            fail("archive carries no git commit id")
        members = {m.name: tf.extractfile(m).read() for m in tf.getmembers() if m.isfile()}
        prefix = tf.getmembers()[0].name.split("/")[0] + "/"
    files = {n[len(prefix):]: b for n, b in members.items() if n.startswith(prefix)}
    with tempfile.TemporaryDirectory() as td:
        git("init", "-q", td)
        verify = subprocess.run(["git", "bundle", "verify", str(bundle.resolve())], cwd=td, capture_output=True, text=True)
        if verify.returncode:
            fail("bundle does not verify: " + verify.stderr)
        heads = {ref: sha1 for sha1, ref in (l.split(" ", 1) for l in git("bundle", "list-heads", str(bundle.resolve()), cwd=td).splitlines())}
    if heads.get("HEAD") != commit or heads.get("refs/heads/main") != commit:
        fail(f"bundle heads {heads} differ from archive commit {commit}")
    if run["headSha"] != commit or run["conclusion"] != "success":
        fail("CI run is not a success on the archive commit")
    steps = parse_ci_log(ci_raw)
    printed = [l.strip() for l in steps.get("Report S-01/S-02 axioms and provenance", []) if re.fullmatch(r"[0-9a-f]{40}", l.strip())]
    if printed != [commit]:
        fail(f"CI-printed SHA {printed} differs from {commit}")
    if not any(re.search(r"PASS: 426 tracked files match SHA256SUMS", l) for l in steps.get("Verify archive before elaboration", [])):
        fail("CI archive verification line missing")
    verify_line = [l for l in steps.get("Verify 011 source, axiom, and hash receipts", []) if l.startswith("011 PASS")]
    compile_line = [l for l in steps.get("Elaborate root, 010a--010u, and 011 composition sources", []) if "compilation PASSED" in l]
    if len(verify_line) != 1 or len(compile_line) != 1:
        fail("CI verifier/compile lines missing")
    axioms = parse_axioms(steps)
    for n, ax in axioms.items():
        if set(ax) - ALLOWED_AXIOMS:
            fail(f"foreign axiom for {n}: {ax}")

    # ---- sources
    lean = {n.split("/", 1)[1]: b for n, b in files.items() if n.startswith("proofs/") and n.endswith(".lean") and n.count("/") == 1}
    closure = json.loads(subprocess.check_output(
        [sys.executable, "-c",
         "import sys,json;sys.path.insert(0,'scripts');import verify_lean_011 as v;print(json.dumps(sorted({p.rsplit('/',1)[1] for p in v.sources()})))"],
        cwd=_extract(files)))
    for c in closure:
        if c not in lean:
            fail("closure source missing from archive: " + c)

    # ---- claims
    claims_in = json.loads(Path(a.claims).read_text())
    claims = []
    for c in claims_in["claims"]:
        stm = []
        for t in c["theorems"]:
            if t not in axioms:
                fail(f"claim {c['id']}: theorem {t} has no CI axiom report")
            decl, line = statement_of(lean, t)
            mod = t.split(".", 1)[0]
            stm.append({"theorem": t, "source": f"sources/{mod}.lean", "line": line,
                        "lean_declaration": decl, "axioms": axioms[t]})
        for term in c["certificate_terms"]:
            statement_of(lean, term)
        claims.append({**c, "theorem_records": stm})
    claims_doc = {"schema": "CoppaliniArchitecture.Checker-Claims/v9", "commit": commit,
                  "global_does_not_claim": claims_in["global_does_not_claim"],
                  "claims": claims}

    # ---- emit
    out = Path(a.out)
    audit_followup = load_audit_followup(out, commit)
    (out / "sources").mkdir(parents=True, exist_ok=True)
    (out / "support").mkdir(parents=True, exist_ok=True)
    stem = f"Coppalini_Lean_Checker_v9_{commit}"
    (out / f"{stem}.bundle").write_bytes(bbytes)
    (out / f"{stem}.tar.gz").write_bytes(abytes)
    (out / "ci-log.txt").write_text(ci_raw.lstrip("﻿"), encoding="utf-8")
    (out / "ci-run.json").write_text(json.dumps(run, indent=2) + "\n")
    for n, b in sorted(lean.items()):
        (out / "sources" / n).write_bytes(b)
    for s in SUPPORT:
        flat = s.replace("/", "__")
        (out / "support" / (flat if s != "SHA256SUMS" else "repo-SHA256SUMS.txt")).write_bytes(files[s])

    role = lambda n: ("011-closure" if n in closure else "other-proof-source")
    src_entries = [{"name": n, "url": BASE + "sources/" + n, "sha256": sha(b), "bytes": len(b), "role": role(n)} for n, b in sorted(lean.items())]
    sup_entries = [{"path": s, "url": BASE + "support/" + (s.replace("/", "__") if s != "SHA256SUMS" else "repo-SHA256SUMS.txt"),
                    "sha256": sha(files[s]), "bytes": len(files[s])} for s in SUPPORT]
    hdir = Path(a.handle_dir)
    handle_entries = {}
    for hn in HANDLE_DOCS:
        if not (hdir / hn).is_file():
            fail(f"handle document missing: {hdir / hn}")
        hb = (hdir / hn).read_bytes()
        (out / hn).write_bytes(hb)
        handle_entries[hn] = {"url": BASE + hn, "sha256": sha(hb), "bytes": len(hb)}
    lock = json.loads(files["lake-manifest.json"])
    mathlib = next(p for p in lock["packages"] if p["name"] == "mathlib")
    manifest = {
        "schema": "CoppaliniArchitecture.Checker-Manifest/v9",
        "entry": BASE + "START_HERE.html",
        "commit": commit,
        "repository": "https://github.com/Coppalini-Architecture/coppalini-architecture",
        "bundle": {"url": BASE + f"{stem}.bundle", "sha256": sha(bbytes), "bytes": len(bbytes),
                   "heads": heads, "built_with": "git bundle create <bundle> HEAD main"},
        "archive": {"url": BASE + f"{stem}.tar.gz", "sha256": sha(abytes), "bytes": len(abytes),
                    "commit_id_header": commit, "prefix": prefix,
                    "built_with": "git archive --format=tar --prefix=<prefix> <commit> | gzip -n -9",
                    "tracked_files": len(files)},
        "toolchain": files["lean-toolchain"].decode().strip(),
        "mathlib": {"rev": mathlib["rev"], "url": mathlib["url"]},
        "documents": {n: BASE + n for n in ("claims.json", "receipt.json", "statements.html", "ci-log.txt", "ci-run.json")},
        "handle": handle_entries,
        "lean_sources": src_entries,
        "lean_source_count": len(src_entries),
        "closure_source_count": len(closure),
        "support_files": sup_entries,
    }
    if audit_followup is not None:
        manifest["audit_followup"] = audit_followup[0]
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    (out / "claims.json").write_text(json.dumps(claims_doc, indent=2, ensure_ascii=False) + "\n")

    job = run["jobs"][0]
    image = {}
    section = None
    for l in steps.get("Set up job", []):
        if l.startswith("##[group]"):
            section = l[len("##[group]"):]
            continue
        m = re.match(r"(Image|Version|Image Release): (.*)", l)
        if m and section in ("Runner Image", "Runner Image Provisioner"):
            key = {"Runner Image Provisioner": "provisioner_", "Runner Image": "image_"}[section] + m.group(1).lower().replace(" ", "_")
            image[key.replace("image_image_release", "image_release").replace("image_image", "image_name")] = m.group(2).strip()
    receipt = {
        "schema": "CoppaliniArchitecture.Checker-Receipt/v9",
        "commit": commit,
        "bundle_sha256": sha(bbytes),
        "archive_sha256": sha(abytes),
        "tracked_file_ledger": {"file": "support/repo-SHA256SUMS.txt", "sha256": sha(files["SHA256SUMS"]),
                                "entries": sum(1 for l in files["SHA256SUMS"].decode().splitlines() if re.match(r"[0-9a-f]{64}\s", l)),
                                "tracked_files_in_archive": len(files),
                                "note": "ledger covers every tracked file except itself"},
        "toolchain": manifest["toolchain"], "mathlib_rev": mathlib["rev"],
        "ci": {"workflow": run["workflowName"], "run_url": run["url"], "run_id": run["databaseId"],
               "head_sha": run["headSha"], "event": run["event"], "conclusion": run["conclusion"],
               "started": job["startedAt"], "completed": job["completedAt"],
               "steps": [{"n": s["number"], "name": s["name"], "conclusion": s["conclusion"]} for s in job["steps"]],
               "log": "ci-log.txt", "log_sha256": sha((out / "ci-log.txt").read_bytes()),
               "archive_verifier": "PASS: 426 tracked files match SHA256SUMS (before elaboration)",
               "compile": compile_line[0], "verifier": verify_line[0]},
        "build_environment": {"runner_image": image, "provisioned_by": "GitHub Actions hosted runner",
                              "lean_install": "elan, toolchain leanprover/lean4:v4.33.0 (pinned by lean-toolchain)",
                              "dependencies": "lake update + Mathlib cache; lake-manifest.json restored to tracked bytes before the hash receipt",
                              "attestation": "environment is as printed in ci-log.txt; no separate signed image attestation is claimed"},
        "clean_checkout_verdict": {"verdict": "PASS", "basis": "actions/checkout at the commit; git rev-parse HEAD printed in the log equals the commit; archive verifier passed before elaboration"},
        "axiom_report": {"allowed": sorted(ALLOWED_AXIOMS), "reported_theorems": len(axioms),
                         "note": "the verifier step additionally checked every #print axioms line in build/011-lean.log against the allowlist; that build log is not retained in this release",
                         "per_theorem": dict(sorted(axioms.items()))},
        "claims": {"count": len(claims), "file": "claims.json"},
        "boundary": claims_in["global_does_not_claim"],
    }
    (out / "receipt.json").write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n")

    (out / "statements.html").write_text(render_statements(claims_doc, commit), encoding="utf-8")
    (out / "START_HERE.html").write_text(
        render_start(manifest, receipt, claims_doc,
                     audit_followup[1] if audit_followup is not None else None), encoding="utf-8")

    write_ledger(out)
    print(f"PASS: built {out} for {commit}: {len(src_entries)} sources, {len(claims)} claims, {len(axioms)} axiom reports")


def write_ledger(out: Path):
    lines = []
    for p in sorted(out.rglob("*")):
        if p.is_file() and p.name != "CHECKER_SHA256SUMS":
            lines.append(f"{sha(p.read_bytes())}  {p.relative_to(out).as_posix()}")
    (out / "CHECKER_SHA256SUMS").write_text("\n".join(lines) + "\n")


_tmp = []
def _extract(files):
    d = tempfile.mkdtemp(prefix="checker-extract-")
    _tmp.append(d)
    for n, b in files.items():
        if n.startswith(("scripts/", "proofs/")):
            p = Path(d) / n
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(b)
    return d


HEAD = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="author" content="Anthony Vito Coppa">
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{url}">
  <title>{title} — Coppalini Architecture</title>
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/svg+xml" href="/coppalini-seam-matrix-favicon.svg">
  <link rel="stylesheet" href="/assets/site.css">
  <link rel="stylesheet" href="/assets/proof-led-r59.css">
</head>
<body class="r59 disclosure-page">
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header"><div class="header-inner"><a class="brand" href="/">Coppalini Architecture</a>
  <nav class="primary-nav" aria-label="Primary"><a href="/">Home</a><a href="/proofs/minimum-mechanics/">Proofs</a><a href="/verify">Verify</a><a href="/library">Library</a></nav></div></header>
  <main id="main">
"""
FOOT = "  </main>\n</body>\n</html>\n"
e = html.escape


def render_start(m, r, cd, audit_followup=None):
    rows = "".join(f'<tr><td><a href="{e(s["url"])}">{e(s["name"])}</a></td><td>{e(s["role"])}</td><td><code>{s["sha256"]}</code></td></tr>' for s in m["lean_sources"])
    sup = "".join(f'<tr><td><a href="{e(s["url"])}">{e(s["path"])}</a></td><td><code>{s["sha256"]}</code></td></tr>' for s in m["support_files"])
    cl = "".join(f'<li><code>{e(c["id"])}</code> — {e(c["scope"])}</li>' for c in cd["claims"])
    expected_items = [
        "existence of a SmoothCompletion (its seven premise roles stay hypotheses)",
        "action density, imported Einstein-Hilbert/Maxwell terms, physical constants, calibration, or boundary completion",
        "a matter selector, a physical quantum state space, or a Yang-Mills Hamiltonian, Hilbert space, or spectral theorem",
        "any empirical instantiation, measured value, or held-out result",
        "a global (non-local) extension of the regular branch"]
    assert cd["global_does_not_claim"] == expected_items, "claims.json boundary list changed; update the START_HERE placement table"
    placement = (
        ("a SmoothCompletion", "smooth analysis; the <a href=\"/proofs/smooth-completion/\">field-closure record on T³</a>", "The seven premise roles are the stated hypotheses. The theorems quantify over every completion."),
        ("action density, Einstein–Hilbert and Maxwell terms, physical constants, calibration, boundary completion", "classical field theory and its calibration", "Imported by name. The release relates the records to those terms and does not restate them."),
        ("a matter selector, a physical quantum state space, a Yang–Mills Hamiltonian, Hilbert space and spectral theorem", "quantum field theory and gauge theory", "Declared placements. Each has a typed home and an open office in the manifest."),
        ("an empirical instantiation, a measured value, a held-out result", "experiment and measurement", "Outside the proof's carrier."),
        ("a global (non-local) extension of the regular branch", "global analysis", "The proof is on the open regular branch."),
    )
    bd = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in placement)
    hd = "".join(f'<tr><td><a href="{e(v["url"])}">{e(k)}</a></td><td>{v["bytes"]}</td><td><code>{v["sha256"]}</code></td></tr>' for k, v in m["handle"].items())
    ci = r["ci"]
    current_receipts = ""
    if audit_followup is not None:
        latest = audit_followup["ci_run"]
        status = " / ".join(str(latest[k]) for k in ("status", "conclusion") if latest[k] is not None)
        current_receipts = f"""    <section id="current-receipts"><h2>Current verification receipts</h2>
      <p><a href="{e(m["audit_followup"]["url"])}">The follow-up receipt</a> records the source identity and verification artifacts. <a href="{e(latest["url"])}">CI run {e(str(latest["id"]))}</a>: <strong>{e(status)}</strong>.</p>
      <p><a href="HANDLE.md#8-current-receipts--29-november-2026">Scope and findings in the handle</a> · <a href="followup/011-root-usage.md">root-usage report</a> · <a href="followup/ROOT_DERIVED_MAPPING.md">rootDerived mapping</a>. The original checker snapshot remains below.</p>
    </section>
"""
    return HEAD.format(title="Lean checker release v9", url=BASE + "START_HERE.html",
        desc="Direct entry to the 011 root-to-physics Lean checker release: bundle, archive, source URLs and hashes, claims ledger, and receipt for one commit.") + f"""
    <section class="r59-hero"><div>
      <p class="eyebrow">Lean checker release v9 / commit <code>{m["commit"][:12]}</code></p>
      <h1>Lean checker — start here</h1>
      <p class="lead">One commit, four artifacts, every source at its own address. Nothing here needs GitHub traversal, a clone, or a Lean installation to read; a checker with a Lean 4.33.0 toolchain can replay the whole chain from the bundle.</p>
      <p class="r59-note"><strong>Commit</strong> <code>{m["commit"]}</code> (source snapshot in <a href="{e(m["repository"])}">Coppalini-Architecture/coppalini-architecture</a>). The clean CI replay of this exact commit is recorded in <a href="receipt.json">receipt.json</a>: {e(ci["verifier"])}.</p>
    </div></section>
    <section><h2>Read in this order</h2><ol>
      <li><a href="/theory-of-everything/">The current paper</a> — The original checker snapshot and its v9 paper comparison remain in the handle.</li>
      <li><a href="HANDLE.md">HANDLE.md</a> — one file: identifiers, direct download addresses for the whole Lean chain, verify commands, the bridge to the paper's Lean pin, and the disposition of the external audit (<a href="EXTERNAL_AUDIT_2026-11-29.md">carried verbatim</a>).</li>
      <li><a href="manifest.json">manifest.json</a> — every URL, byte count and SHA-256 below, plus the commit, toolchain and Mathlib pin.</li>
      <li><a href="claims.json">claims.json</a> and <a href="statements.html">statements.html</a> — {len(cd["claims"])} typed claims: theorem names, carriers, origin tags, hypotheses, scope, the native content each one places elsewhere.</li>
      <li><a href="receipt.json">receipt.json</a> — commit, archive and bundle hashes, tracked-file ledger, CI run, per-theorem axiom report, build environment, clean-checkout verdict.</li>
      <li>The <a href="sources/">Lean sources</a> (plain text, listed below), then the archive or bundle for a full replay.</li></ol></section>
{current_receipts}    <section><h2>Artifacts</h2><table><thead><tr><th>File</th><th>Bytes</th><th>SHA-256</th></tr></thead><tbody>
      <tr><td><a href="{e(m["bundle"]["url"])}">git bundle</a> (full history; <code>git clone</code> works)</td><td>{m["bundle"]["bytes"]}</td><td><code>{m["bundle"]["sha256"]}</code></td></tr>
      <tr><td><a href="{e(m["archive"]["url"])}">git archive tar.gz</a> (every tracked byte at the commit; commit id in the pax header)</td><td>{m["archive"]["bytes"]}</td><td><code>{m["archive"]["sha256"]}</code></td></tr>
      <tr><td><a href="ci-log.txt">ci-log.txt</a></td><td></td><td><code>{ci["log_sha256"]}</code></td></tr></tbody></table>
      <p>Archive check from a fresh extraction: <code>git init &amp;&amp; git add -Af &amp;&amp; python3 scripts/verify_archive.py</code>. Bundle check: <code>git clone &lt;bundle&gt; repo &amp;&amp; python3 repo/scripts/verify_archive.py</code>. Full replay: <code>python3 scripts/compile_lean_011.py</code> then <code>python3 scripts/verify_lean_011.py --log build/011-lean.log</code>.</p></section>
    <section><h2>Handle documents</h2><table><thead><tr><th>File</th><th>Bytes</th><th>SHA-256</th></tr></thead><tbody>{hd}</tbody></table></section>
    <section><h2>What the proof carries, and where the rest lives</h2>
      <p>The release checks the form, fit and function of the relations among the records: each stated carrier closes from the root under its stated hypotheses. The items below are content of existing theories and of measurement. They are held by that work in its native domain and are placed here by name, not restated or replaced.</p>
      <table><thead><tr><th>Native content</th><th>Held by</th><th>In this release</th></tr></thead><tbody>{bd}</tbody></table>
      <p>Closure here is a reader's act, from any local frame: read the words (<a href="statements.html">statements.html</a>), inspect the proof (the sources, the per-theorem axiom reports, the bundle replay), and diff the result against the public record (the hashes, the CI log, the paper's register). Each step can be done without relying on this page.</p></section>
    <section><h2>Claims</h2><ul>{cl}</ul></section>
    <section><h2>Lean sources ({m["lean_source_count"]}; {m["closure_source_count"]} in the 011 closure)</h2>
      <table><thead><tr><th>Source</th><th>Role</th><th>SHA-256</th></tr></thead><tbody>{rows}</tbody></table></section>
    <section><h2>Support files</h2><table><thead><tr><th>File</th><th>SHA-256</th></tr></thead><tbody>{sup}</tbody></table></section>
""" + FOOT


def render_statements(cd, commit):
    parts = []
    for c in cd["claims"]:
        th = "".join(f'<li><a href="{e(t["source"])}">{e(t["theorem"])}</a> (line {t["line"]}); axioms: {e(", ".join(t["axioms"]) or "none")}<pre>{e(t["lean_declaration"])}</pre></li>' for t in c["theorem_records"])
        origin = ", ".join(c["certified_origins"]) if c["certified_origins"] else "none declared (no Certified wrapper on these theorems)"
        hyp = "".join(f"<li>{e(h)}</li>" for h in c["hypotheses"]) or "<li>none</li>"
        dn = "".join(f"<li>{e(h)}</li>" for h in c["does_not_claim"])
        parts.append(f'<section id="{e(c["id"])}"><h2><code>{e(c["id"])}</code> <small>{e(c["stage"])}</small></h2>'
                     f'<p><strong>Carrier.</strong> {e(c["carrier"])}</p><p><strong>Scope.</strong> {e(c["scope"])}</p>'
                     f'<p><strong>Origin tags.</strong> {e(origin)}</p><p><strong>Hypotheses.</strong></p><ul>{hyp}</ul>'
                     f'<p><strong>Outside this carrier.</strong></p><ul>{dn}</ul><p><strong>Theorems.</strong></p><ul>{th}</ul></section>')
    return HEAD.format(title="Lean checker claims and statements", url=BASE + "statements.html",
        desc="Typed claims for the 011 Lean checker release: theorem statements, carriers, origin tags, hypotheses, scope, and boundaries.") + \
        f'<section class="r59-hero"><div><p class="eyebrow">commit <code>{commit[:12]}</code></p><h1>Claims and statements</h1>' \
        f'<p class="lead">Lean declarations are quoted from the release sources; the machine form is <a href="claims.json">claims.json</a>.</p></div></section>' + "".join(parts) + FOOT


if __name__ == "__main__":
    main()
