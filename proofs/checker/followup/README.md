# Checker audit follow-up — 29 November 2026

This directory retains the evidence produced after the original checker release.
`receipt.json` pins every file here by byte count and SHA-256. The parent
`manifest.json` pins that receipt; `CHECKER_SHA256SUMS` covers the complete
checker surface.

## Identities and results

- Original proof sources: `7737212b27eb4d1d36d2bd6644a7541a3ebe0883`.
- Verification tooling: `1967ba1d71e05eaedf7fd88a0dbe689746fbc1cd`.
- Clean CI: [run 46295340324, attempt 1](https://github.com/Coppalini-Architecture/coppalini-architecture/actions/runs/46295340324), completed successfully.
- Fresh kernel replay: `011-leanchecker-receipt.json`, with the exact command
  and the 157-byte `011-leanchecker.log`. Its SHA-256 is
  `f090f40651f87452f63ba8d7fb7aec113752d0e2b26fc6866dd468b3fc546691`.
- Root usage: `011-root-usage.md` and `011-root-usage.json`; 68 headline
  theorems in 20 claims, inspected against 99 declared definitions.
- Naming: `ROOT_DERIVED_MAPPING.md` records the exact `rootDerived` referents
  and retains the name with the display meaning **root-certificate provenance**.
- Downloads: `PUBLIC_DOWNLOADS.md`, `download-hash-receipt.json`, and the exact
  `sha256sum-check.log` retain the fresh public-host observations.
- Preservation: `archive-save-attempts.json` and its response bodies retain
  Software Heritage's completed snapshot and the Wayback access boundary.

All 72 proof-source hashes agree with the original release. The fresh replay
uses Lean 4.33.0's own kernel in a separate pass and a fresh environment.
Its safe-declaration rules and axiom boundary are recorded in the replay
receipt; the source and theorem-axiom gates remain in the same successful CI
run. The root report records syntactic references, with statement, proof and
inductive-family paths kept separate. Counterfactual root necessity remains
an open theorem obligation. The paper's register and `Derived` predicate keep
their own definitions and receipts.

## Reproduction and retained bytes

At the verification commit, the workflow compiles the existing sources, runs
the source/axiom verifier, runs `python3 scripts/report_root_usage_011.py`, and
runs `python3 scripts/replay_lean_011.py`. The report inspector and its pinned
inventory are committed under `scripts/`; the inventory is also copied here.

The downloaded Actions artifact had ID `15324546150`, name
`011-verification-46295340324-1`, and ZIP SHA-256
`428b4b479e6810ecdfe1295d7c07a06608a15ef8f5bb89c8c9e0dd201c8d4232`.
Its bytes were checked against the Actions API digest before extraction.
`ci-artifacts.json` retains that API record. Every artifact member is retained
here; the 28,957,229-byte graph is stored as a deterministic gzip with timestamp
zero. Decompression recovers the exact JSON hash in the root-usage receipt.
`ci-job.log` is the complete decoded UTF-8 job log obtained through the GitHub
connector, separately pinned in this directory's receipt.

`HANDLE_7737212.md` preserves the original 27,064-byte handle. The seven website
payload matches in the download receipt describe the recorded observation;
the live handle now carries an additional receipt section. The original
checker bundle, archive and proof sources retain their established identities.

On the site branch, run `python3 -I tools/verify_checker_release.py --deep` to
check this follow-up together with the original bundle, archive, source pins,
claim coverage, clean CI identities, replay log, dependency graph, and public
download transcript.
