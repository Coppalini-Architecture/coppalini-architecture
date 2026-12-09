#!/usr/bin/env python3
"""Static publication contract: source provenance, links, route and copy checks.

No external dependencies. Run at the static-site repository root:
    python3 tools/verify_r59_publication.py
"""
from __future__ import annotations
import hashlib
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote
import json
import re
import subprocess
import sys
import zipfile

ROOT = Path(".")
STAGE_SENTINEL = ".coppalini-public-stage"
CURRENT = ("index.html","orientation/index.html","unified-field-theory/index.html","continuum-dynamics/index.html","theory-of-everything/index.html","roster/index.html","notice/index.html","about.html","library.html","publication-records.html","verify.html",
           "architecture.html","architecture/index.html","formalism.html",
           "language-mechanics.html","external-formalization/index.html",
           "archive/index.html","proofs/minimum-mechanics/index.html",
           "proofs/smooth-completion/index.html","formal-correspondence/index.html","moonlight/index.html",
           "moonlight/manual/index.html","moonlight/dome/index.html","moonlight/receipts/index.html",
           "papers/symmetric-minimum/index.html","development/index.html")
HISTORY = ("archive/r59-home.html","archive/r59-library.html",
           "archive/r58-home.html","archive/r58-library.html",
           "archive/r58-verify.html","archive/r58-constructions.html",
           "archive/r58-basis.html")
REQUIRED_PAPERS = (
 "papers/suture-field/05_suture_field.pdf",
 "papers/suture-field/05a_suture_field_dynamics.pdf",
 "papers/the_structure_of_survival_v66.pdf",
 "papers/contact_recognition_continuum.pdf",
 "assets/authors/anthony-vito-coppa-camera-self-portrait.jpeg",
 "papers/four-dual-forms/pdf/01_gravity_light.pdf",
 "models/view/clear-onyx-gauge-laboratory-v0.5.4.html",
 "papers/eternity-time-mirror-zeta.pdf",
)
PROOF_PIN = "b9e939d514a63fb021592f79a316f70cbc70ed8a"
UFT_DIR = "papers/unified-field-theory/v5.1"
UFT_TITLE = "<title>Exact-Read Physical Field Theory</title>"
UFT_PAPER = "Unified_Field_Theory_v5_1_Canonical_Edition_R7"
UFT_PACKET = "UFT_v5_1_Canonical_Edition_R7"
UFT_DOI_URL = "https://doi.org/10.5281/zenodo.24912516"
# Seven published Zenodo files, then the separately served Git and proof-packet receipts.
UFT_FILES = {
 f"{UFT_PAPER}.pdf": "732ea55ab86c7bddb92bd4dbc0f04cb67c8ccfb0768d3b7f684524f62c1623ff",
 f"{UFT_PAPER}.tex": "5b7ea40a61a2107e1f14a3c07f812da9a7898021756ccf9a6fba7b061fbbc209",
 f"{UFT_PACKET}_Proof_Packet.zip": "b63225d89c95073f36d1cbd7d6aae87f720b65bb724944cc02535f356d80026f",
 f"{UFT_PACKET}_STIX_Offline_Cache.zip": "d3d35f8478b535237c90a876e6d0a16c6124507abc357705942c681bacdf4481",
 f"{UFT_PACKET}_RELEASE.md": "5e9ac94e7ea2b11b2734d786547ba3a869df0cdb1c641e326c0d9f4c84e1df06",
 f"{UFT_PACKET}_Packet_SHA256SUMS": "70c03233c81ba9a3d119877be3222b0f81e603986c3d4c51bd4f7d371aa93020",
 f"{UFT_PACKET}_Publication_SHA256SUMS": "09abdfcdd3f4e711d0a03ffbce43acd233556453bfae6fc49d007a2a8647ec16",
}
UFT_RECEIPTS = {
 "R7_FINAL_VERIFICATION.json": "45eca5e593913d6bad3badcc870ee17af75587da8f9754d9c1345f3bfad30da0",
 "R7_PUBLICATION_RECEIPT.json": "5ceeaa3e9aad52cafe78327386389d578eb8a98dddba66db8375b078a9d3f31a",
 "R7_READING_GUIDE_RECEIPT.json": "c730823a794cace0b96b64a1515cb96115e5b664d5cbadcdaf1b79b8d52546b0",
 "TYPESETTING_RECEIPT.json": "5307a99e2acd8813a855cbb13eb5b7a68cbab994a59693745067c2d1688ebdfc",
 "RLR01_READER_QUOTIENT.json": "db41bcb74987b47ec988cd2e680381e7fefb2e9065faa903c7d322c3f0bc7ba4",
 "current_replays/REPLAY_RECEIPT.json": "955d078c27f4a4ae2e90f5fa5c913d455bbb79995e3d512c8bc24c3ddd7b5a2f",
}

# Current R8 release pins, alongside the retained R7 publication and receipts.
UFT_CURRENT_PAPER = "Unified_Field_Theory_v5_1_Canonical_Edition_R8"
UFT_CURRENT_PACKET = "UFT_v5_1_Canonical_Edition_R8"
UFT_CURRENT_DOI_URL = "https://doi.org/10.5281/zenodo.24954049"
UFT_CURRENT_FILES = {
 "Unified_Field_Theory_v5_1_Canonical_Edition_R8.tex": "5230f08bc01a5954c22115ee209d71205416dd10afbc3a85b4dd2f409261aa25",
 "Unified_Field_Theory_v5_1_Canonical_Edition_R8.pdf": "02d9d3972902b59bcb6cd765dcdac19785ce7b25e01f094b810ffc1150eb6f3c",
 "UFT_v5_1_Canonical_Edition_R8_RELEASE.md": "5971ed53909b52a5c46a0d2c5e81441f620f57a898276b6a52fa5f4148c0341d",
 "R8_VERIFICATION.json": "2d2d8a582e7f9c4f17bbd5ce5809a8d03811f71b3eb6a2572af2e03658890428",
 "UFT_v5_1_Canonical_Edition_R8_Proof_Packet.zip": "a7e3a9f723334fb43eb6ada573004a2701448bfa5616c37f41cfe2963783e384",
 "UFT_v5_1_Canonical_Edition_R8_Packet_SHA256SUMS": "29771997eca98ea375ec567da52de4fb15d65c0d2b66d2fd6fed615fa5e72720",
 "R8_Publication_SHA256SUMS": "f534c6b5782b82fda2daa6875a4b917e64543b0dfb34d6b9d42995dead5ca2c0"
}
UFT_ORIENTATION_DIR = "papers/unified-field-theory/orientation"
UFT_ORIENTATION_FILES = {
 "UFT_Preface_Realistic_Unification.md": "0b97176abdf0154a97fa51d17b6e8218d3d63ce80256dce9fd0212272dda028d",
 "UFT_Preface_Realistic_Unification.pdf": "6baee3de2b04dc494e77a4f44d65967479699ad4f62f24c544fa26f496c86bc5",
 "UFT_Preface_SHA256SUMS": "87722b0fd5ddcb44dbbf44d423d68d648c755cc8f61a71d468dd9035692ebd21"
}
UFT_40_DIR = "papers/unified-field-theory/v4.0"
UFT_40_PAPER = "Unified_Field_Theory_v4_0_2026-12-04"
UFT_40_FILES = {
 f"{UFT_40_PAPER}.md": "ee0f8615701f84aa16f0b4235c0ee0684a7a3b17d84f85b658324649a530901f",
 f"{UFT_40_PAPER}.tex": "b99b1cb5ed1d8330e25b82ed32dd466bfb6c62ddb2ef65ebe0d7302a0e768744",
 f"{UFT_40_PAPER}.pdf": "e6e58dc4a75966c534724e1a6f05a34030d9039efdfad42c866e407db33d6130",
 "UFT_Receipt_Bundle_v4_0.zip": "0b773787ecd04aa2b4b4bca7a6083b28d9b548fa381b2c66e2f6c542cc45b352",
 "UFT_Publication_Manifest_v4_0.sha256": "5d8367e07537bb8d829e23b7b2224f690533d03b7692d3372d66d555fcbb43d5",
}
UFT_034_DIR = "papers/unified-field-theory/v0.3.4"
UFT_034_PAPER = "Unified_Field_Theory_v0_3_4_2026-12-04"
UFT_034_DOI_URL = "https://doi.org/10.5281/zenodo.24842498"
UFT_034_FILES = {
 f"{UFT_034_PAPER}.md": "f38f252c449e14b3b0b3aa1faac3106aa98998d083b8332083fc790514e3e2bf",
 f"{UFT_034_PAPER}.tex": "1bf5dd07d8753c15a79607a2798431ee70a756372bb88a06c65d4580818dce75",
 f"{UFT_034_PAPER}.pdf": "3821b42c9d7fd43d39f96a560f99cb8770edc4517137951af5ad13f395c8d9e1",
 "UFT_Receipt_Bundle_v0_3_4.zip": "4ec5fcd5918e290905cac54bbfc2fb2f5f0abedfcc40085f7b7de2f4a28a5250",
 "UFT_Publication_Manifest_v0_3_4.sha256": "c83f9a62eaaeed1e4ef1d1802cc31ab4147c1a8445edac606b667899ed9d409f",
}
CD_DIR = "papers/continuum-dynamics/v0.5.5"
CD_PAPER = "Continuum_Dynamics_v0_5_5_2026-12-04"
CD_FILES = {
 f"{CD_PAPER}.md": "c06a75291843207b1c04aeee0c7d2a1d6a57ea1d1af93794307337fdcb26dfc1",
 f"{CD_PAPER}.tex": "1ff73cc05c764e67c7368094dddb2f6dd3869ed7b4ec849f03faa9cdb9c90da8",
 f"{CD_PAPER}.pdf": "e7830a288879cf922e85f905c712a822b6b412263555132aa69f2eb29d8dceb9",
 "CD_Receipt_Bundle_v0_5_5.zip": "6b4c2e3cdba4a72a3644ee51ef965f5c3d5fd0c88aaaa722edb880c80c8e986f",
 "CD_Publication_Manifest_v0_5_5.sha256": "ed7d610f6fe052fe7d555bc45b1ee07b8bd99790296d7771c6f15c3dcee64457",
}
SYMMETRIC_MINIMUM_VERSION = "1.7.16"
SYMMETRIC_MINIMUM_FILES = {
 "papers/symmetric-minimum/symmetric_minimum_v1_7_16.pdf": "74af9c4df7221853594c6290df261950d5294b5e9f88c9be015ab72457ae22c1",
 "papers/symmetric-minimum/symmetric_minimum_v1_7_16.tex": "1b180213be067ebeec79d083ce0776e52e544c5bfc537bf6f099761c3511d965",
 "verification/symmetric-minimum-v1.7.16/check_symmetric_minimum_independent.py": "a6d6464d5026647c0e788b4be638f8d9fab5e156078d403a8931c5d13af27330",
 "verification/symmetric-minimum-v1.7.16/repair_ledger_v1_7_16.pdf": "b9f178c2ccee7c8333543d542ee584fbb2da731225a6e158c80674bb0f0fcef4",
 "verification/symmetric-minimum-v1.7.16/repair_ledger_v1_7_16.tex": "758f4aa49c23e6a653c5fc5a8a6d343b072f30898c3f0d84677d557e0992f481",
}
SYMMETRIC_MINIMUM_MANIFEST = "verification/symmetric-minimum-v1.7.16/SHA256SUMS"
SYMMETRIC_MINIMUM_BUNDLE = "downloads/symmetric-minimum-v1.7.16-source-and-verification.zip"
SYMMETRIC_MINIMUM_BUNDLE_SHA256 = "3960f7a78edc21805f31672ec126d26c9e474702b6b0d641c0ba5aa2a8e5b4e2"
CIVIC_NOTICE_MARKERS = (
 "Notice:",
 "We operate inside a readable condition called reality.",
    "Public declaration / local language rule",
    "In this notice, each term is used as a declared reference.",
 "A frame admits a reference. A reference admits a center coordinate.",
 "1 + 1 = 2",
 "Keep 4. Turn 2. Fold 1. Return 0.",
)
# Keep the edition, replay links, lineage deck, and supporting releases reachable.
HOMEPAGE_RESULT_SCOPE_MARKERS = (
 UFT_TITLE,
 'id="minimum-trust-protocol"',
 'id="realistic-unification"',
 'href="/orientation/"',
 'href="/exact/condition-of-trust-001/"',
 'href="/papers/ca_01_tool_and_technique_the_condition_of_enough_final.pdf"',
 'href="/unified-field-theory/"',
 'href="/continuum-dynamics/"',
 'href="/papers/exact-read-physical-field-theory/Exact_Read_Physical_Field_Theory.pdf"',
 'href="/papers/exact-read-physical-field-theory/Exact_Read_Physical_Field_Theory_Source_and_Checks.zip"',
 'href="/papers/exact-read-physical-field-theory/SHA256SUMS"',
 'href="https://doi.org/10.5281/zenodo.24771231"',
 'href="/proofs/uft-v1/START_HERE.html"',
 'id="formal-lineage"',
 'data-source="/assets/lineage-1028/lineage-data.json"',
 'id="lineage-dialog"',
 'href="/roster/"',
 'id="gauge-matter"',
 'href="/models/view/clear-onyx-gauge-laboratory-v0.5.9"',
 'id="tools"',
 'href="/downloads/llm-diaper-1.2.0.zip"',
 'href="/downloads/mirror-audit-v1.0.0.zip"',
 'href="/downloads/moneyroot-v0.3-lean.zip"',
 'href="/downloads/clear-onyx-gauge-laboratory-v0.5.9-source.zip"',
 'href="/theory-of-everything/"',
 'href="/archive/"',
 'href="/notice/"',
 'href="/library"',
)
CAPSTONE_DIR = "papers/theory-of-everything/v10"
CAPSTONE_PDF_SHA256 = "60c40fba61371a781c778849fc58901805cc8148dfcf80520a3e55d2ebe99033"
CAPSTONE_TAR_SHA256 = "df4480adaaf644fb95dba5560fdfd36f8f87da40a8ba2860e17cb83c4f41ff1e"
# Earlier edition, retained and cited by v10 as the DOI-bearing record.
CAPSTONE_V9_DIR = "papers/theory-of-everything/v9"
CAPSTONE_V9_PDF_SHA256 = "50d498f41807d868949bc526995f4160f37f31cf6c4df770a558d7e8bbbfafc8"
CAPSTONE_V9_TAR_SHA256 = "b3e5c07d687106e9981a6d0ae096ea8dccbe63137ada53c646e9ddfdbadd90d4"
CAPSTONE_V9_DOI = "10.5281/zenodo.24637232"
CAPSTONE_V10_DOI = "10.5281/zenodo.24658632"
CAPSTONE_ALL_VERSIONS_DOI = "10.5281/zenodo.24637231"
CAPSTONE_PAGE_MARKERS = (
 "Closed and Complete over J₀. Derived is refused",
 "<strong>22</strong><span>register entries</span>",
 "<strong>8</strong><span>non-closed entries, each with burden and falsifier</span>",
 "no public reuse license is asserted",
 "b9e939d514a63fb021592f79a316f70cbc70ed8a",
 "7737212b27eb4d1d36d2bd6644a7541a3ebe0883",
 "Independent kernel replay",
 'id="forward-claim"',
 'Meaning of the RH proof in common-sense terms',
 "no Lean source in the checker release defines or uses the Riemann zeta function",
 'href="https://leanprover-community.github.io/blog/posts/riemann-hypothesis/"',
 'href="/proofs/checker/HANDLE.md"',
 'href="/proofs/checker/EXTERNAL_AUDIT_2026-11-29.md"',
 'href="/proofs/checker/START_HERE.html"',
)
SMOOTH_COMPLETION_RECORD = "research/smooth-completion-cinf-t3-v0.1.json"
SMOOTH_COMPLETION_PREMISES = (
 "hDensityCovariance",
 "gaugeHamiltonianVariationZero",
 "gaussSmearingCovariance",
 "boundaryH",
 "sourceNormalGradient",
 "sourceMomentumAddress",
 "boundaryNormal",
)
ROOT28_MANIFEST = "research/metric-minimum-root28-v0.1.json"
CLOSURE_STATUS_RECORD = "research/closure-status-v0.1.json"
CLOSURE_STATUS_CHECK = "verification/closure-status-v0.1/check_closure_status.py"
MOONLIGHT_ARTIFACT = "models/view/moonlight-phase-reader-v0.8.4.html"
MOONLIGHT_RECORD = "verification/receipts/MOONLIGHT-MC-001-P.public-recheck.json"
MOONLIGHT_MANUAL = "moonlight/manual/index.html"
MOONLIGHT_DOME = "moonlight/dome/index.html"
MOONLIGHT_LAMBDA_SCHEMA = "verification/receipts/MOONLIGHT-LAMBDA-001.schema.json"
MOONLIGHT_SHA256 = "70adec4bc28bf55590920cd3f402d469bbc592e2dbadd2409e69e6ea2ca080cb"
MOONLIGHT_LEGACY_ARTIFACT = "/models/view/moonlight-phase-reader-v0.8.3.html"

ROOT28_ARTIFACTS = (
 "research/metric-minimum-root28-v0.1.md",
 "proofs/Root28Reader.lean",
 "verification/root28/check_root28.py",
 "verification/root28/ROOT28_RECEIPT_v0.1.md",
)

class Reader(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.anchors = set()
        self.ids = []
        self.top_sections = []
        self.section_stack = []
        self.table_sections = set()
        self.classes = set()
        self.h1 = 0
        self.noindex = False
        self.base = None
        self.missing_alt = []
        self.canonical = False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.classes.update((a.get("class") or "").split())
        if tag == "section":
            if not self.section_stack:
                self.top_sections.append(a.get("id"))
            self.section_stack.append(a.get("id"))
        if tag == "table":
            self.table_sections.update(self.section_stack)
        if tag == "h1": self.h1 += 1
        if tag == "base": self.base = a.get("href")
        if a.get("id"): self.ids.append(a["id"])
        if tag in ("a", "link") and a.get("href"):
            self.links.append(a["href"])
            if tag == "a": self.anchors.add(a["href"])
        if tag in ("img", "script", "iframe") and a.get("src"):
            self.links.append(a["src"])
        if tag == "img" and not a.get("alt"):
            self.missing_alt.append(a.get("src", "<unknown>"))
        if tag == "meta" and a.get("name") == "robots" and "noindex" in a.get("content",""):
            self.noindex = True
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = True

    def handle_endtag(self, tag):
        if tag == "section" and self.section_stack:
            self.section_stack.pop()

class HomepageOpening(HTMLParser):
    """Read the permanent banner/description/entry boundary."""
    VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}

    def __init__(self):
        super().__init__()
        self.in_body = False
        self.depth = 0
        self.children = []
        self.descriptions = []
        self.description_depth = None

    def handle_starttag(self, tag, attrs):
        if tag == "body":
            self.in_body = True
            return
        if not self.in_body:
            return
        attributes = dict(attrs)
        if self.depth == 0:
            self.children.append((tag, attributes))
        if attributes.get("id") == "site-description":
            self.descriptions.append([])
            self.description_depth = self.depth
        if tag not in self.VOID_TAGS:
            self.depth += 1

    def handle_endtag(self, tag):
        if tag == "body":
            self.in_body = False
        elif self.in_body and tag not in self.VOID_TAGS:
            self.depth -= 1
            if self.description_depth == self.depth:
                self.description_depth = None

    def handle_data(self, data):
        if self.description_depth is not None:
            self.descriptions[-1].append(data)


def homepage_opening_errors(markup):
    opening = HomepageOpening()
    opening.feed(markup)
    errors = []
    banners = [i for i, (_, a) in enumerate(opening.children) if "eq-band" in a.get("class", "").split()]
    descriptions = [i for i, (_, a) in enumerate(opening.children) if a.get("id") == "site-description"]
    main = [i for i, (tag, a) in enumerate(opening.children) if tag == "main" and a.get("id") == "main"]
    if len(banners) != 1 or len(descriptions) != 1 or len(main) != 1:
        errors.append("homepage needs one permanent site description between its banner and main entries")
    elif descriptions[0] != banners[0] + 1 or main[0] != descriptions[0] + 1:
        errors.append("homepage site description must remain directly below the banner and before the main entries")
    expected = "ZERO-TRUST FORMAL BOOKKEEPING, EXACT-READ AUDITING & RESULTS"
    if len(opening.descriptions) != 1 or " ".join("".join(opening.descriptions[0]).split()) != expected:
        errors.append("homepage permanent site description text differs from its declared reference")
    entry = re.search(r'<section\b[^>]*\bid="minimum-trust-protocol"[^>]*>(.*?)<h2\b', markup, re.DOTALL)
    if entry is None or entry.group(1).strip():
        errors.append("homepage reader utility must begin with its heading")
    return errors


def redirects():
    entries = {}
    for line in (ROOT/"_redirects").read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"): continue
        terms = line.split()
        if len(terms) >= 3 and terms[2].startswith(("301","302")):
            if terms[0] in entries: raise AssertionError(f"duplicate redirect: {terms[0]}")
            entries[terms[0]] = terms[1]
    for source, target in entries.items():
        source_norm = source.rstrip("/") or "/"
        target_norm = target.split("#", 1)[0].rstrip("/") or "/"
        if source_norm == target_norm:
            raise AssertionError(f"normalized self-redirect: {source} -> {target}")
    normalized_sources = {source.rstrip("/") or "/": source for source in entries}
    for source, target in entries.items():
        target_norm = target.split("#", 1)[0].split("?", 1)[0].rstrip("/") or "/"
        if target_norm in normalized_sources:
            raise AssertionError(f"redirect chain: {source} -> {target} -> {entries[normalized_sources[target_norm]]}")
    return entries

def location(path):
    path=path.split("#",1)[0].split("?",1)[0]
    if path == "/" or not path: return ROOT/"index.html"
    t = ROOT / path.lstrip("/")
    for q in (t, Path(str(t) + ".html"), t/"index.html"):
        if q.is_file(): return q
    return None

def is_staged_subtree(path):
    root = ROOT.resolve()
    current = path.parent
    while current.resolve() != root:
        if (current / STAGE_SENTINEL).is_file():
            return True
        current = current.parent
    return False

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def verify_publication_files(errors, directory, files):
    base = ROOT / directory
    actual_files = {item.relative_to(base).as_posix() for item in base.rglob("*") if item.is_file()}
    if actual_files != set(files):
        errors.append(directory + " must contain exactly the sealed publication files")
    for name, digest in files.items():
        path = base / name
        if not path.is_file() or sha256(path) != digest:
            errors.append(directory + ": file missing or hash mismatch: " + name)

def symmetric_minimum_release(errors):
    manifest_path = ROOT / SYMMETRIC_MINIMUM_MANIFEST
    if not manifest_path.is_file():
        errors.append("Symmetric Minimum release manifest missing")
        return
    manifest = {}
    for line in manifest_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, name = line.split(maxsplit=1)
        manifest[name.strip()] = digest
    for relative, expected in SYMMETRIC_MINIMUM_FILES.items():
        artifact = ROOT / relative
        if not artifact.is_file():
            errors.append("Symmetric Minimum artifact missing: " + relative)
            continue
        if sha256(artifact) != expected:
            errors.append("Symmetric Minimum hash mismatch: " + relative)
        if manifest.get(artifact.name) != expected:
            errors.append("Symmetric Minimum manifest mismatch: " + artifact.name)
    bundle = ROOT / SYMMETRIC_MINIMUM_BUNDLE
    if not bundle.is_file():
        errors.append("Symmetric Minimum source bundle missing")
        return
    if sha256(bundle) != SYMMETRIC_MINIMUM_BUNDLE_SHA256:
        errors.append("Symmetric Minimum source bundle hash mismatch")
    try:
        with zipfile.ZipFile(bundle) as release:
            names = set(release.namelist())
            expected_names = set(manifest) | {"SHA256SUMS"}
            if names != expected_names:
                errors.append("Symmetric Minimum bundle membership mismatch")
            for relative, expected in SYMMETRIC_MINIMUM_FILES.items():
                name = Path(relative).name
                if name in names and hashlib.sha256(release.read(name)).hexdigest() != expected:
                    errors.append("Symmetric Minimum bundle artifact mismatch: " + name)
    except zipfile.BadZipFile:
        errors.append("Symmetric Minimum source bundle is not a readable ZIP")

def capstone_edition_files(errors, base, tag, pdf_sha, tar_sha):
    """One edition's PDF, tar, manifest and unpacked copies. Returns the PDF path, or None if unusable."""
    import tarfile
    pdf, tar, sums = base / f"the_theory_of_everything_{tag}.pdf", base / f"the_theory_of_everything_{tag}.tar", base / "SHA256SUMS"
    for artifact, expected in ((pdf, pdf_sha), (tar, tar_sha)):
        if not artifact.is_file():
            errors.append("capstone artifact missing: " + artifact.name)
        elif sha256(artifact) != expected:
            errors.append("capstone artifact hash mismatch: " + artifact.name)
    if not sums.is_file():
        errors.append(f"capstone {tag} SHA256SUMS missing")
        return None
    listed = dict((n.strip(), d) for d, n in (l.split(maxsplit=1) for l in sums.read_text(encoding="utf-8").splitlines() if l.strip()))
    if listed != {pdf.name: pdf_sha, tar.name: tar_sha}:
        errors.append("capstone SHA256SUMS does not list exactly the PDF and tar at their pinned hashes")
    if not tar.is_file() or not pdf.is_file():
        return None
    inner_pdf = None
    with tarfile.open(tar) as archive:
        members = {m.name: archive.extractfile(m).read() for m in archive.getmembers() if m.isfile()}
    for name, data in members.items():
        relative = name.split("/", 1)[1] if "/" in name else name
        if relative == "the_theory_of_everything.pdf":
            inner_pdf = data
            continue
        served = base / "extracted" / ("INNER_SHA256SUMS" if relative == "SHA256SUMS" else relative)
        if not served.is_file():
            errors.append("capstone extracted file missing: " + relative)
        elif served.read_bytes() != data:
            errors.append("capstone extracted file differs from the tar: " + relative)
    if inner_pdf is None or inner_pdf != pdf.read_bytes():
        errors.append("capstone PDF is not byte-identical to the PDF inside the tar")
    inner_sums = base / "extracted/INNER_SHA256SUMS"
    if inner_sums.is_file():
        for line in inner_sums.read_text(encoding="utf-8").splitlines():
            digest, name = line.split(maxsplit=1)
            name = name.strip()
            target = pdf if name.endswith(".pdf") else base / "extracted" / name
            if not target.is_file() or sha256(target) != digest:
                errors.append("capstone inner manifest mismatch: " + name)
    return pdf

def capstone_release(errors):
    """Paper files, their unpacked copies, the A.12 pin table and the capstone page."""
    base = ROOT / CAPSTONE_DIR
    if capstone_edition_files(errors, base, "v10", CAPSTONE_PDF_SHA256, CAPSTONE_TAR_SHA256) is None:
        return
    capstone_edition_files(errors, ROOT / CAPSTONE_V9_DIR, "v9", CAPSTONE_V9_PDF_SHA256, CAPSTONE_V9_TAR_SHA256)
    pin = base / "extracted/lean/PIN.txt"
    pinned = []
    if pin.is_file():
        for line in pin.read_text(encoding="utf-8").splitlines():
            m = re.fullmatch(r"([0-9a-f]{64})  proofs/(\S+\.lean)", line)
            if m:
                pinned.append((m.group(2), m.group(1)))
    if len(pinned) != 14:
        errors.append("capstone Lean pin does not list 14 files")
    page = (ROOT / "theory-of-everything/index.html").read_text(encoding="utf-8")
    for name, digest in pinned:
        served = ROOT / "proofs/checker/sources" / name
        if not served.is_file() or sha256(served) != digest:
            errors.append("capstone Lean pin file differs in the checker release: " + name)
        if digest not in page or "/proofs/checker/sources/" + name not in page:
            errors.append("capstone page missing pin row: " + name)
    for marker in CAPSTONE_PAGE_MARKERS:
        if marker not in page:
            errors.append("capstone page missing marker: " + marker)
    for digest in (CAPSTONE_PDF_SHA256, CAPSTONE_TAR_SHA256, CAPSTONE_V9_PDF_SHA256, CAPSTONE_V9_TAR_SHA256):
        if digest not in page:
            errors.append("capstone page missing paper hash " + digest)
    for overclaim in ("Derived holds", "is Derived.", "proves the theory", "open license", "CC BY", "MIT License"):
        if overclaim in page:
            errors.append("capstone page carries an overclaim or license marker: " + overclaim)
    for needle in ("Derived is refused",):
        if needle not in page:
            errors.append("verdict wording missing from capstone page: " + needle)
    headers = (ROOT / "_headers").read_text(encoding="utf-8")
    if "doi:" + CAPSTONE_V9_DOI not in page or "https://doi.org/" + CAPSTONE_V9_DOI not in page:
        errors.append("capstone page does not carry the v9 DOI")
    for doi in (CAPSTONE_V10_DOI, CAPSTONE_ALL_VERSIONS_DOI):
        if "https://doi.org/" + doi not in page:
            errors.append("capstone page does not carry the Zenodo DOI " + doi)
    for route in ("/papers/theory-of-everything/v9/extracted/*", "/papers/theory-of-everything/v9/SHA256SUMS", "/papers/theory-of-everything/v10/extracted/*", "/papers/theory-of-everything/v10/SHA256SUMS"):
        if route + "\n  Content-Type: text/plain" not in headers:
            errors.append("capstone plain-text header missing: " + route)

def smooth_completion_receipt(errors):
    path = ROOT / SMOOTH_COMPLETION_RECORD
    if not path.is_file():
        errors.append("smooth-completion source record missing")
        return
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append("smooth-completion source record is invalid JSON: " + str(exc))
        return
    if record.get("status") != "source-documented classical mathematics":
        errors.append("smooth-completion record status mismatch")
    if record.get("reader_handles", {}).get("sequence") != ["Φ", "Ψ", "i", "g", "e", "θ", "Λ"]:
        errors.append("smooth-completion reader handle sequence mismatch")
    premises = record.get("premises", [])
    if [entry.get("name") for entry in premises] != list(SMOOTH_COMPLETION_PREMISES):
        errors.append("smooth-completion seven-premise order mismatch")
    for entry in premises:
        if not all(entry.get(field) for field in ("classical_counterpart", "condition", "source")):
            errors.append("smooth-completion premise lacks counterpart, condition, or source: " + entry.get("name", "<unnamed>"))
    if len(record.get("six_secondary_brackets", [])) != 6:
        errors.append("smooth-completion bracket count mismatch")
    namespace = record.get("presentation_namespace", {})
    for key in ("gauss_generator", "finite_root_boundary"):
        if key not in namespace:
            errors.append("smooth-completion namespace record missing: " + key)
    lean = record.get("lean_boundary", {})
    if "Conditional Lean theorem" not in lean.get("theorem_status", "") or "open" not in lean.get("open", "").lower():
        errors.append("smooth-completion Lean boundary missing")
    if "P14" not in record.get("separate_open_obligation", ""):
        errors.append("smooth-completion P14 boundary missing")

def closure_status_receipt(errors):
    record_path = ROOT / CLOSURE_STATUS_RECORD
    check_path = ROOT / CLOSURE_STATUS_CHECK
    if not record_path.is_file():
        errors.append("closure-status record missing")
        return
    if not check_path.is_file():
        errors.append("closure-status checker missing")
        return
    try:
        record = json.loads(record_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append("closure-status record is invalid JSON: " + str(exc))
        return
    if record.get("record_type") != "CoppaliniArchitecture.CrossCarrierClosureStatus":
        errors.append("closure-status record type mismatch")
    expected = {
        "finite_prime_address_interface": "CLOSED_FINITE_PRIME_RATIONAL_FLOOR",
        "classical_t3_field_scope": "CLOSED_CLASSICAL_FIELD_SCOPE",
        "functional_closure_010o": "CONDITIONAL_LEAN_THEOREM",
        "regular_gc_to_suture_segment": "CERTIFIED_REGULAR_GC_TO_SUTURE_SEGMENT",
        "jurisdiction_generic_interface": "LEAN_CHECKED_GENERIC_INTERFACE",
        "archival_tt_local_reader": "SOURCE_REPORTED_ARCHIVAL_SCOPE",
    }
    actual = {entry.get("id"): entry.get("status") for entry in record.get("segments", [])}
    if actual != expected:
        errors.append("closure-status segment split mismatch")
    bridge = actual and next((entry for entry in record.get("segments", []) if entry.get("id") == "regular_gc_to_suture_segment"), {})
    commits = [entry.get("commit") for entry in bridge.get("evidence", [])]
    for commit in (
        "ce044a915108da2bcdd33766efd71765c12d6824",
        "7235356c867ca5469dea607131b762083e74b127",
        "9121e1b468e26566b1ed7ebcd197fa9e373b7e4c",
    ):
        if commit not in commits:
            errors.append("closure-status bridge pin missing: " + commit)
    result = subprocess.run(
        [sys.executable, "-I", "-B", str(check_path)],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if result.returncode:
        detail = (result.stdout + result.stderr).strip().replace("\n", " | ")
        errors.append("closure-status checker failed: " + detail)

def current_status_copy(errors):
    current_pages = (
        "index.html",
        "library.html",
        "verify.html",
        "formal-correspondence/index.html",
        "proofs/minimum-mechanics/index.html",
        "proofs/smooth-completion/index.html",
        "papers/symmetric-minimum/index.html",
        "llms-full.txt",
    )
    stale_blankets = (
        "original <code>Int</code>-valued <code>SmoothCompletion</code> constructor",
        "P14’s finite-root-to-variational/Hamiltonian adapter",
        "selected spin-two TT readout remain open",
        "two formal adapters remain open",
    )
    for relative in current_pages:
        text = (ROOT / relative).read_text(encoding="utf-8")
        if "/research/closure-status-v0.1" not in text:
            errors.append(relative + ": missing current closure-status link")
        for stale in stale_blankets:
            if stale in text:
                errors.append(relative + ": retains stale blanket boundary: " + stale)
    headers = (ROOT / "_headers").read_text(encoding="utf-8")
    for route in (
        "/research/smooth-completion-cinf-t3-v0.1.json",
        "/research/formal-correspondence-v0.2.json",
        "/research/metric-minimum-root28-v0.1.json",
        "/verification/receipts/RESIDUAL_LEDGER_v0_2.md",
        "/library-archive",
    ):
        marker = route + "\n  X-Robots-Tag: noindex, follow"
        if marker not in headers:
            errors.append("superseded raw record lacks noindex header: " + route)

def root28_reader_candidate(errors):
    manifest_path = ROOT / ROOT28_MANIFEST
    if not manifest_path.is_file():
        errors.append("Root28 manifest missing")
        return
    for relative in ROOT28_ARTIFACTS:
        if not (ROOT / relative).is_file():
            errors.append("Root28 artifact missing: " + relative)
    try:
        record = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append("Root28 manifest is invalid JSON: " + str(exc))
        return
    if record.get("schema") != "CoppaliniArchitecture.Root28/v0.1":
        errors.append("Root28 schema mismatch")
    if record.get("status") != "LOCAL_CANDIDATE":
        errors.append("Root28 candidate status mismatch")
    scan = record.get("scan", {})
    if scan.get("rows") != ["Q", "J_rot", "Omega_root", "G_root", "H", "L_s", "F_esc_Lambda_ax"]:
        errors.append("Root28 row sequence mismatch")
    if scan.get("slots") != ["carrier", "relation", "read", "boundary"]:
        errors.append("Root28 slot sequence mismatch")
    if scan.get("row_count") != 7 or scan.get("slot_count") != 4 or len(record.get("cards", [])) != 28:
        errors.append("Root28 7x4 card count mismatch")
    projection = record.get("display_projection", {})
    if projection.get("id") != "pi_color" or projection.get("status") != "DECLARED_DISPLAY":
        errors.append("Root28 display projection status mismatch")
    if len(projection.get("codomain", [])) != 7 or len(set(projection.get("codomain", []))) != 7:
        errors.append("Root28 display projection cardinality mismatch")
    boundaries = "\n".join(record.get("global_boundaries", []))
    for marker in ("SmoothCompletion", "P14", "zeta", "RH", "external proof"):
        if marker.lower() not in boundaries.lower():
            errors.append("Root28 boundary missing: " + marker)
    page = (ROOT / "papers/symmetric-minimum/index.html").read_text(encoding="utf-8")
    for marker in (
        'id="root28-reader"',
        "Root28 is a local candidate",
        "28/28 reader obligations; 8/8 refusal controls.",
        "The seven-colour order is a declared display legend",
        "Root28 v0.1 remains its byte-pinned historical local candidate.",
        "/research/closure-status-v0.1.md",
        "/research/metric-minimum-root28-v0.1.md",
        "/research/metric-minimum-root28-v0.1.json",
        "/proofs/Root28Reader.lean",
        "/verification/root28/check_root28.py",
        "/verification/root28/ROOT28_RECEIPT_v0.1.md",
    ):
        if marker not in page:
            errors.append("Symmetric Minimum page missing Root28 marker: " + marker)

def external_reader_release_boundary(errors):
    page = (ROOT / "external-formalization/index.html").read_text(encoding="utf-8")
    required = (
        "EXTERNALLY CERTIFIED",
        "Lean and Mathlib communities · 21 November 2026",
        "40e56bab026552e089d7afcfeff08d2defb9c005",
        "Not performed by this site",
        "LOCAL_REPLAYED · self-attested",
        "semantic adapter schema is not declared",
        "This page does not publish, link, or distribute the EARR-001 packet.",
    )
    for marker in required:
        if marker not in page:
            errors.append("external reader missing release-boundary marker: " + marker)
    packet_paths = (
        "/verification/external-anchor-receipt/",
        "/proofs/ExternalAnchorReceipt.lean",
        "EXTERNAL_ANCHOR_SHA256SUMS",
        "EARR-001_Review_Packet",
    )
    for marker in packet_paths:
        if marker in page:
            errors.append("external reader publishes or links a gated EARR packet path: " + marker)
    semantic_adapter_markers = (
        "A_clock_to_occurrence",
        "A_clock_to_measurement",
        "A_CA_to_zeta",
        "A_zeta_to_RH",
        "OPEN adapter",
    )
    for marker in semantic_adapter_markers:
        if marker in page:
            errors.append("external reader promotes a retained adapter name into page semantics: " + marker)
    for stale in ("SOURCE_REPORTED", "PENDING_REPLAY"):
        if stale in page:
            errors.append("external reader retains stale global external status: " + stale)
    for name in ("llms.txt", "llms-full.txt"):
        text = (ROOT / name).read_text(encoding="utf-8")
        if "does not publish, link, or distribute the EARR-001 packet" not in text:
            errors.append(name + ": missing packet-withheld declaration")
        for marker in packet_paths:
            if marker in text:
                errors.append(name + ": exposes a gated EARR packet path: " + marker)

def verify():
    errors = []
    aliases = redirects()
    checked = 0
    repairs = 0
    for page in CURRENT + HISTORY:
        p = ROOT/page
        if not p.is_file(): errors.append("missing page: "+page); continue
        parser=Reader()
        markup = p.read_text(encoding="utf-8")
        parser.feed(markup)
        if page == "index.html":
            errors.extend(homepage_opening_errors(markup))
            if parser.top_sections[:5] != ["minimum-trust-protocol", "unified-field-theory", "formal-lineage", "gauge-matter", "roster-tease"]:
                errors.append("homepage must open with the reader utility, Unified Field Theory, the Formal Lineage Deck, Gauge & Matter Laboratory, and the roster")
            if "roster-tease" not in parser.table_sections:
                errors.append("homepage roster is missing its table")
            for retired in {"chain-path", "lqg-feature"}.intersection(parser.classes):
                errors.append("homepage retains retired feature: " + retired)
        if page == "unified-field-theory/index.html":
            if UFT_TITLE not in markup:
                errors.append("Field Theory landing must use the paper title")
            required_links = {f"/{UFT_DIR}/{name}" for name in UFT_FILES | UFT_RECEIPTS | UFT_CURRENT_FILES}
            required_links.update((
                UFT_DOI_URL,
                UFT_CURRENT_DOI_URL,
                f"/{UFT_40_DIR}/{UFT_40_PAPER}.pdf",
                UFT_034_DOI_URL,
                "/continuum-dynamics/",
                "/papers/unified-field-theory/v1/",
                "/papers/unified-field-theory/Unified_Field_Theory_v1.0.tar.gz",
                "/proofs/uft-v1/START_HERE.html",
            ))
            for missing in sorted(required_links.difference(parser.anchors)):
                errors.append("Field Theory landing missing release link: " + missing)
        if page == "continuum-dynamics/index.html":
            required_links = {f"/{CD_DIR}/{name}" for name in CD_FILES}
            required_links.add("/unified-field-theory/")
            for missing in sorted(required_links.difference(parser.anchors)):
                errors.append("Continuum Dynamics landing missing release link: " + missing)
        if parser.h1 != 1: errors.append(f"{page}: expected one h1, found {parser.h1}")
        if len(set(parser.ids)) != len(parser.ids): errors.append(page+": duplicate IDs")
        if not parser.canonical: errors.append(page+": missing canonical")
        if parser.missing_alt: errors.append(f"{page}: missing image alt {parser.missing_alt}")
        if page in HISTORY and not parser.noindex: errors.append(page+": historic page must be noindex")
        if page == "moonlight/receipts/index.html" and not parser.noindex:
            errors.append(page+": draft receipt page must be noindex")
        if page in CURRENT and page not in ("archive/index.html", "moonlight/receipts/index.html", "development/index.html") and parser.noindex:
            errors.append(page+": current page unexpectedly noindex")
        for href in parser.links:
            if href.startswith(("https://","http://","mailto:","tel:","data:","//")): continue
            if href.startswith("#"):
                if href[1:] not in parser.ids: errors.append(f"{page}: missing anchor {href}")
                continue
            url = urlparse(href)
            loc = unquote(url.path)
            if not loc: continue
            if loc.startswith("/"): local=loc
            else:
                prefix = "/" if parser.base == "/" else "/"+str(p.parent).replace(".","").strip("/")+"/"
                local=prefix+loc
            if not location(local):
                if local in aliases and location(aliases[local]): repairs+=1
                else: errors.append(f"{page}: broken local link {href}")
            checked+=1
    for paper in REQUIRED_PAPERS:
        if not (ROOT/paper).is_file(): errors.append("required source missing: "+paper)
    moonlight = ROOT / MOONLIGHT_ARTIFACT
    if not moonlight.is_file():
        errors.append("MOONLIGHT v0.8.4 artifact missing")
    elif sha256(moonlight) != MOONLIGHT_SHA256:
        errors.append("MOONLIGHT v0.8.4 artifact hash mismatch")
    moonlight_record = ROOT / MOONLIGHT_RECORD
    if not moonlight_record.is_file():
        errors.append("MOONLIGHT MC-001-P record missing")
    else:
        try:
            record = json.loads(moonlight_record.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append("MOONLIGHT MC-001-P record is invalid JSON: " + str(exc))
        else:
            if record.get("carrier", {}).get("sha256") != MOONLIGHT_SHA256:
                errors.append("MOONLIGHT MC-001-P carrier hash mismatch")
    lambda_schema = ROOT / MOONLIGHT_LAMBDA_SCHEMA
    if not lambda_schema.is_file():
        errors.append("MOONLIGHT Lambda schema missing")
    else:
        try:
            lambda_record = json.loads(lambda_schema.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append("MOONLIGHT Lambda schema is invalid JSON: " + str(exc))
        else:
            if lambda_record.get("sources", {}).get("moonlight_reader", {}).get("sha256") != MOONLIGHT_SHA256:
                errors.append("MOONLIGHT Lambda schema carrier hash mismatch")
            if lambda_record.get("axial_lift", {}).get("period_T") != "2 log Phi":
                errors.append("MOONLIGHT Lambda schema period mismatch")
            dome_adapter = lambda_record.get("display_adapter", {}).get("iris_dome", {})
            if dome_adapter.get("path") != "/moonlight/dome/":
                errors.append("MOONLIGHT Iris Dome adapter path mismatch")
            if dome_adapter.get("law") != "a mod 4 = q; a mod 137 = s":
                errors.append("MOONLIGHT Iris Dome adapter law mismatch")
    moonlight_page = (ROOT/"moonlight/index.html").read_text(encoding="utf-8")
    for marker in (
        "MOONLIGHT · Minimum Wheel v0.8.4",
        MOONLIGHT_SHA256,
        "/models/view/moonlight-phase-reader-v0.8.4.html",
        "/verification/receipts/MOONLIGHT-MC-001-P.public-recheck.json",
        "no clock, time-standard, or UTC claim",
        "Gate and Survival are inherited interfaces",
        "evaluators remain uninstantiated",
    ):
        if marker not in moonlight_page:
            errors.append("MOONLIGHT public page missing marker: " + marker)
    for public_ref in ("moonlight/index.html", "library.html", "llms.txt", "llms-full.txt"):
        public_text = (ROOT / public_ref).read_text(encoding="utf-8")
        if MOONLIGHT_LEGACY_ARTIFACT in public_text:
            errors.append(public_ref + ": retains legacy MOONLIGHT reader path")
    manual = (ROOT / MOONLIGHT_MANUAL).read_text(encoding="utf-8")
    for marker in (
        "MOONLIGHT / user manual",
        "Four phase · 137 iris · 548 address",
        "Λ = (k + u)T",
        "Riemann’s i machine",
        "D4 retained",
    ):
        if marker not in manual:
            errors.append("MOONLIGHT manual missing marker: " + marker)
    dome = (ROOT / MOONLIGHT_DOME).read_text(encoding="utf-8")
    for marker in (
        "Iris Dome · 548 Address Surface",
        "four phase bands, 137 sectors per band, 548 visible addresses",
        "const sectors=137",
        "const addressFor=(phase,iris)=>iris+sectors*mod(phase-iris,4)",
        "Rendering this address never updates the MOONLIGHT phase mirror.",
    ):
        if marker not in dome:
            errors.append("MOONLIGHT dome missing marker: " + marker)
    receipt_page = (ROOT / "moonlight/receipts/index.html").read_text(encoding="utf-8")
    for marker in (
        "MOONLIGHT Draft Receipt Verifier — Verification Pending",
        "DRAFT, local",
        "not released, pinned, or gated",
        "not a closed receipt endpoint",
        "Known admitted-input boundary cases remain under correction.",
        "Verification status and known gaps",
    ):
        if marker not in receipt_page:
            errors.append("MOONLIGHT draft receipt page missing status marker: " + marker)
    try:
        receipt_manifest = json.loads((ROOT / "moonlight/receipts/release.json").read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append("MOONLIGHT draft receipt manifest is invalid JSON: " + str(exc))
    else:
        if receipt_manifest.get("promotion_status") != "DRAFT_LOCAL_VERIFICATION_PENDING":
            errors.append("MOONLIGHT draft receipt promotion status mismatch")
        if len(receipt_manifest.get("known_implementation_gaps", [])) != 4:
            errors.append("MOONLIGHT draft receipt gap ledger mismatch")
    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    if "/moonlight/receipts/" in sitemap:
        errors.append("MOONLIGHT draft receipt route must not be sitemap-indexed")
    if "/development/" in sitemap:
        errors.append("development route must not be sitemap-indexed")
    proof = json.loads((ROOT/"research/minimum-mechanics-010u.json").read_text())
    if proof.get("pinned_commit") != PROOF_PIN: errors.append("proof pin mismatch")
    if proof.get("modules") != 45 or len(proof.get("stages",[])) != 21:
        errors.append("proof index count mismatch")
    proof_files = [n for stage in proof["stages"] for n in stage["sources"]]
    if len(proof_files) != 45 or len(set(proof_files)) != 45:
        errors.append("proof source list not 45 unique files")
    correspondence_v1 = json.loads((ROOT/"research/formal-correspondence-v0.1.json").read_text())
    correspondence = json.loads((ROOT/"research/formal-correspondence-v0.2.json").read_text())
    if correspondence_v1.get("version") != "0.1" or len(correspondence_v1.get("records", [])) != 7:
        errors.append("formal correspondence v0.1 preservation mismatch")
    if correspondence.get("version") != "0.2" or len(correspondence.get("records", [])) != 7:
        errors.append("formal correspondence v0.2 count or version mismatch")
    namespace = correspondence.get("namespace_ledger", {})
    for key in ("finite_root", "finite_axial_coordinate", "centered_rail_coordinate", "einstein_maxwell_field_record", "jurisdiction"):
        if key not in namespace:
            errors.append("formal correspondence v0.2 missing namespace record: " + key)
    notice=(ROOT/"notice/index.html").read_text()
    for marker in CIVIC_NOTICE_MARKERS:
        if marker not in notice: errors.append("notice missing required marker: "+marker)
    for marker in ("LOCAL_CANDIDATE", "SOURCE_REPORTED", "PENDING_REPLAY", "External Formalization Reader", "EARR-001_Review_Packet", "EXTERNAL_ANCHOR_SHA256SUMS", "ExternalAnchorReceipt.lean"):
        if marker in notice:
            errors.append("notice carries a removed internal-record marker: " + marker)
    landing=(ROOT/"index.html").read_text()
    for marker in HOMEPAGE_RESULT_SCOPE_MARKERS:
        if marker not in landing: errors.append("landing page missing result/scope marker: "+marker)
    # Tool shelf: every downloadable named on the landing page is served, and its listed SHA-256 is the file's.
    for rel in re.findall(r'<a href="(/(?:downloads|code)/[^"]+\.zip)">download</a>', landing):
        served = ROOT / rel.lstrip("/")
        if not served.is_file():
            errors.append("landing page tool download missing: " + rel)
        elif sha256(served) not in landing:
            errors.append("landing page lists a different SHA-256 for: " + rel)
    if len(re.findall(r'<a href="/(?:downloads|code)/[^"]+\.zip">download</a>', landing)) < 8:
        errors.append("landing page tool shelf lists fewer than eight downloads")
    lineage_json = ROOT / "assets/lineage-1028/lineage-data.json"
    if not lineage_json.is_file() or len(json.loads(lineage_json.read_text(encoding="utf-8")).get("cards", json.loads(lineage_json.read_text(encoding="utf-8")))) != 24:
        errors.append("formal lineage deck data missing or not 24 cards")
    if "It is not a Riemann-hypothesis proof." in landing:
        errors.append("landing page retains withdrawn Riemann-hypothesis disclaimer")
    if "Read the relation before extending the claim." in landing:
        errors.append("landing page retains withdrawn method-first closure heading")
    for stale in (
        "Source-Indexed Proof Ledger",
        "Exact finite records, conditional theorems, stated field conditions, and open adapters.",
        "Four homepage status groups; no transfer across them.",
    ):
        if stale in landing:
            errors.append("landing page retains superseded process-first marker: "+stale)
    verify_publication_files(errors, UFT_DIR, UFT_FILES | UFT_RECEIPTS | UFT_CURRENT_FILES)
    verify_publication_files(errors, UFT_ORIENTATION_DIR, UFT_ORIENTATION_FILES)
    verify_publication_files(errors, UFT_40_DIR, UFT_40_FILES)
    verify_publication_files(errors, UFT_034_DIR, UFT_034_FILES)
    verify_publication_files(errors, CD_DIR, CD_FILES)
    symmetric_minimum_release(errors)
    capstone_release(errors)
    smooth_completion_receipt(errors)
    closure_status_receipt(errors)
    current_status_copy(errors)
    root28_reader_candidate(errors)
    external_reader_release_boundary(errors)
    symmetric_page = (ROOT/"papers/symmetric-minimum/index.html").read_text(encoding="utf-8")
    for marker in (
        "Symmetric Minimum", "reference edition v1.7.16", "140/140 exact checks",
        "33 negative controls", "hDensityCovariance", "source-and-verification.zip",
        "Bottom line.", "C(8,2) = 28 pair reads", "word → map → condition → source",
        "Einstein", "Maxwell", "Dirac", "Noether", "Gödel",
        "Π<sup>A</sup><sub>μ</sub>", "F<sub>em</sub>",
        "Coframe field construction", "Conditional Lean theorem",
        "Classical field closure.", "Current carrier and bridge status.",
        "/proofs/smooth-completion/", "Public reader handles (site display)",
        "Ψ · Θ · θ · π · e · Φ · Λ", "id=\"status-lineage\"", "id=\"open-ledger\"",
        "G<sub>root</sub>", "G<sub>EM</sub>", "λ<sub>root</sub>",
    ):
        if marker not in symmetric_page:
            errors.append("Symmetric Minimum page missing marker: " + marker)
    for placeholder in (
        "an exact operational closure",
        "a finite root",
        "field-facing",
    ):
        if placeholder in symmetric_page.lower():
            errors.append("Symmetric Minimum page retains untyped placeholder: " + placeholder)
    home=(ROOT/"index.html").read_text()
    if "Computational Gauge Invariance — Coppalini Architecture</title>" in home:
        errors.append("old home title retained")
    if "<iframe" in home: errors.append("homepage should not auto-start a heavy field engine: the lab landing is injected by assets/home-lab-landing.js when it nears the viewport")
    for marker in ('id="lab-landing"', 'data-lab-src="/models/view/clear-onyx-gauge-laboratory-v0.5.9?embed=1"', 'class="home-lab-cta" href="/models/view/clear-onyx-gauge-laboratory-v0.5.9"', 'src="/assets/home-lab-landing.js"'):
        if marker not in home: errors.append("homepage missing lab landing marker: " + marker)
    landing_js = (ROOT/"assets/home-lab-landing.js").read_text(encoding="utf-8")
    for marker in ("IntersectionObserver", "prefers-reduced-motion"):
        if marker not in landing_js: errors.append("home-lab-landing.js missing: " + marker)
    if "Mathematics and physics papers by Anthony Vito Coppa" in home:
        errors.append("homepage retains withdrawn author-credit copy")
    if 'class="notice-feature"' in home:
        errors.append("homepage retains Notice feature")
    if "Field Investigations</title>" in home:
        errors.append("homepage retains obsolete Field Investigations title")
    for architecture_file in ("architecture.html", "architecture/index.html"):
        architecture = (ROOT/architecture_file).read_text(encoding="utf-8")
        for marker in (
            'class="architecture-lab-landing"',
            'clear-onyx-gauge-laboratory-v0.5.9?embed=1',
            "One 2D signal aperture. Many declared physical models.",
            "The Signal Frame names exactly what every visible quantity means for the selected model.",
        ):
            if marker not in architecture:
                errors.append(architecture_file + ": missing lab-first marker: " + marker)
    lab = (ROOT/"models/view/clear-onyx-gauge-laboratory-v0.5.9.html").read_text(encoding="utf-8")
    for marker in ("body.lab-embed", "location.search).has('embed')", "requestAnimationFrame(frame)", "ONE VISUAL LANGUAGE · MANY EQUATIONS", "signal-carrier", "rgb-basis", "modeEquationResidual", "exact harmonic step"):
        if marker not in lab:
            errors.append("Gauge & Matter Laboratory missing embed or autostart marker: " + marker)
    source_zip = ROOT / "downloads/clear-onyx-gauge-laboratory-v0.5.9-source.zip"
    if not source_zip.is_file():
        errors.append("Gauge & Matter v0.5.9 source package missing")
    else:
        try:
            with zipfile.ZipFile(source_zip) as package:
                required = {
                    "clear-onyx-gauge-laboratory-v0.5.9/clear-onyx-gauge-laboratory-v0.5.9.html",
                    "clear-onyx-gauge-laboratory-v0.5.9/source-manifest.json",
                    "clear-onyx-gauge-laboratory-v0.5.9/AUDIT.md",
                    "clear-onyx-gauge-laboratory-v0.5.9/tests/check-water-normal-mode.cjs",
                    "clear-onyx-gauge-laboratory-v0.5.9/tests/check-model-launches.py",
                }
                if not required <= set(package.namelist()):
                    errors.append("Gauge & Matter v0.5.9 source package membership mismatch")
                else:
                    prefix = "clear-onyx-gauge-laboratory-v0.5.9/"
                    bundled = package.read(prefix + "clear-onyx-gauge-laboratory-v0.5.9.html")
                    if hashlib.sha256(bundled).hexdigest() != sha256(ROOT / "models/view/clear-onyx-gauge-laboratory-v0.5.9.html"):
                        errors.append("Gauge & Matter v0.5.9 source package entry differs from live laboratory")
                    manifest = json.loads(package.read(prefix + "source-manifest.json"))
                    files = {entry.get("path"): entry.get("sha256") for entry in manifest.get("files", [])}
                    for test in ("tests/check-water-normal-mode.cjs", "tests/check-model-launches.py"):
                        if files.get(test) != hashlib.sha256(package.read(prefix + test)).hexdigest():
                            errors.append("Gauge & Matter v0.5.9 source manifest lacks the correct hash for " + test)
                    audit = package.read(prefix + "AUDIT.md").decode("utf-8")
                    if "Water normal-mode receipt" not in audit:
                        errors.append("Gauge & Matter v0.5.9 source package omits water normal-mode receipt")
        except zipfile.BadZipFile:
            errors.append("Gauge & Matter v0.5.9 source package is not a readable ZIP")
    about = (ROOT/"about.html").read_text(encoding="utf-8")
    for marker in (
        "Field investigations, read from their records.",
        "The record has two sources.",
        "material-source records for constrained structural response",
        "not derivational premises for the later finite root or its theorems",
        "What is closed in the stated record.",
        "An exact inverse, with its quartic boundary visible.",
        "Reality, imagination, and form keep distinct offices.",
    ):
        if marker not in about:
            errors.append("About page missing stated scope marker: " + marker)
    for overstatement in ("global linearization", "global linear straightening"):
        if overstatement in about:
            errors.append("About page overstates the local three-body boundary: " + overstatement)
    if "verified, audited closure" in about:
        errors.append("About page conflates verified and conditional/source-declared components")
    correspondence_page = (ROOT/"formal-correspondence/index.html").read_text()
    for marker in ("Formal Correspondence Ledger", "Public form", "Minimum Mechanics", "Suture", "Ω<sub>root</sub>", "G<sub>EM</sub>", "λ<sub>root</sub>", "P14"):
        if marker not in correspondence_page:
            errors.append("formal correspondence page missing marker: "+marker)
    for page in ROOT.rglob("*.html"):
        relative = page.relative_to(ROOT).as_posix()
        if relative == "404.html" or relative.startswith("archive/") or is_staged_subtree(page):
            continue
        text = page.read_text(encoding="utf-8")
        if '<nav class="primary-nav"' in text and 'href="/notice/"' not in text:
            errors.append(relative+": current primary navigation lacks Notice route")
    for page in CURRENT:
        if page.startswith("archive/"): continue
        if page=="proofs/minimum-mechanics/index.html": continue
        body=(ROOT/page).read_text()
        if "proofs/minimum-mechanics" not in body and "proofs/checker/" not in body and "proofs/uft-v1/" not in body:
            errors.append(page+": missing proof route (atlas or Lean checker)")
    for page in ("archive/r59-home.html","archive/r59-library.html","archive/r58-home.html","archive/r58-library.html","archive/r58-verify.html",
                 "archive/r58-constructions.html","archive/r58-basis.html"):
        if "<base href=\"/\">" not in (ROOT/page).read_text():
            errors.append(page+": missing archival base correction")
    area_register = subprocess.run(
        [sys.executable, "-I", "-B", str(ROOT / "tools/verify_site_area_register.py")],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if area_register.returncode:
        detail = (area_register.stdout + area_register.stderr).strip().replace("\n", " | ")
        errors.append("site-area register validation failed: " + detail)
    topology = subprocess.run(
        [
            sys.executable,
            "-I",
            "-B",
            str(ROOT / "tools/verify_site_topology.py"),
            "--root",
            str(ROOT),
            "--mode",
            "source",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if topology.returncode:
        detail = (topology.stdout + topology.stderr).strip().replace("\n", " | ")
        errors.append("site topology validation failed: " + detail)
    print(f"Static candidate checked {len(CURRENT)} current pages, {len(HISTORY)} archived pages, "
          f"{checked} local references, {repairs} backward-compatible redirects, "
          f"{len(proof_files)} pinned proof source addresses, and Symmetric Minimum v{SYMMETRIC_MINIMUM_VERSION}")
    if errors:
        for e in errors: print("FAIL:",e)
        return 1
    print("PASS: page structure, source preservation, archival links, claim routes, and Symmetric Minimum release hashes")
    return 0

if __name__ == "__main__": raise SystemExit(verify())


