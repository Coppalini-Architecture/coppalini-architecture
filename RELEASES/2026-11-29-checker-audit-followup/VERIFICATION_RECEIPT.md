# Completed checker audit follow-up

Original proof-source commit: `7737212b27eb4d1d36d2bd6644a7541a3ebe0883`.
Verification-tooling commit: `1967ba1d71e05eaedf7fd88a0dbe689746fbc1cd`.
All 72 original proof-source files retain their bytes.

## Clean CI and kernel replay

[Run 46295340324, attempt 1](https://github.com/Coppalini-Architecture/coppalini-architecture/actions/runs/46295340324)
completed successfully on 29 November 2026 at 18:38:28 UTC. The run compiled
the existing chain, passed the source/axiom/hash gate, generated the compiled
root-usage report, and completed the fresh-environment replay:

```sh
LEAN_PATH=build:proofs lake env leanchecker --fresh --verbose proofs.RootToPhysicsManifest011j
```

The replay is a separate pass using Lean 4.33.0's own kernel. Its receipt
records safe-declaration scope, axiom limits, unchanged inputs, a clean
checkout, command, toolchain, Mathlib revision and compiled-input hashes.

Replay log SHA-256:
`f090f40651f87452f63ba8d7fb7aec113752d0e2b26fc6866dd468b3fc546691`.

## Root usage and naming

The report covers 20 headline claims, 68 distinct theorems and 99 declared
definitions. It separates statement, proof-value and inductive-family
references and records a shortest dependency path for each reachable
inventory definition. It reports syntactic reachability; root necessity under
substitution remains OPEN.

Root-usage JSON SHA-256:
`5a8b9afa500f73cb3ad3b768fe5247e7e682d9212ff7a531b816c8b3d70774c0`.

`rootDerived` is explicitly mapped to **root-certificate provenance**, with
the existing closed `RootCertificate` constructors and full composite origin
lists retained. See the mapping in the v9 Lean-presence release directory.

## Public evidence

- [Current handle](https://eulershiddenl.ink/proofs/checker/HANDLE.md)
- [Consolidated receipt and per-file hashes](https://eulershiddenl.ink/proofs/checker/followup/receipt.json)
- [Replay receipt](https://eulershiddenl.ink/proofs/checker/followup/011-leanchecker-receipt.json)
- [Replay log](https://eulershiddenl.ink/proofs/checker/followup/011-leanchecker.log)
- [Readable root-usage report](https://eulershiddenl.ink/proofs/checker/followup/011-root-usage.md)
- [Root-usage JSON](https://eulershiddenl.ink/proofs/checker/followup/011-root-usage.json)
- [Naming map](https://eulershiddenl.ink/proofs/checker/followup/ROOT_DERIVED_MAPPING.md)
- [Original handle bytes](https://eulershiddenl.ink/proofs/checker/followup/HANDLE_7737212.md)

The complete evidence directory is retained on the site's Git branch and
covered by `proofs/checker/CHECKER_SHA256SUMS`. The downloaded Actions artifact
is `011-verification-46295340324-1`, ID `15324546150`; its ZIP hash was verified
as `428b4b479e6810ecdfe1295d7c07a06608a15ef8f5bb89c8c9e0dd201c8d4232`.

## Download and archive observations

The nine Zenodo files were downloaded; all eight payload entries passed
`sha256sum -c ZENODO_SHA256SUMS`. At the recorded observation, the seven shared
website payloads also matched. `PUBLIC_DOWNLOADS.md` and the JSON/log beside
this file retain the full observation. The original handle is preserved
separately because its live address now carries the later addendum.

Software Heritage save request 2706939 completed a full visit. Its
[snapshot](https://archive.softwareheritage.org/swh:1:snp:813f19685fccf1c342a881eeea16b72a6490c4c4)
contains `main` at `1967ba1d71e05eaedf7fd88a0dbe689746fbc1cd` and the original
checker branch at `7737212b27eb4d1d36d2bd6644a7541a3ebe0883`; these targets were
verified against the snapshot API. Wayback captures remain OPEN: its save
endpoint required sign-in, and its capture page could not be opened in the
available browser.

The paper's register verdict and the 31 remaining construction offices keep
their established scope. The completed replay and dependency report supply
the companion verification evidence requested by the outside audit.

## Published delivery verification

The audit evidence was published by site commit
`591b5862694453af5844cbe0dd093709d2d60424`.
A fresh public check then witnessed Netlify's Pretty URLs rewriting HTML
anchors. The focused configuration correction at
`0ae631ac9bdbd5b6623e348559d569f534e9dc97` disabled that rewriting.
The production deploy completed, and site-integrity run
[46299489104](https://github.com/Coppalini-Architecture/coppalini-architecture/actions/runs/46299489104)
passed. Both checker HTML files now match their checksum-listed source bytes;
extensionless links and the sampled explicit redirects still resolve.

All 33 checked evidence resources also match their source bytes. The
[SITE_PUBLICATION_RECEIPT.json](SITE_PUBLICATION_RECEIPT.json) retains the
production identities, precise check scope, and detailed HTTP observations.
The earlier transformed HTML is retained as a dated observation.

## v11 candidate

The [v11 candidate](../../papers/theory-of-everything/v11/README.md) incorporates
the register's author-declared selection, the Euler adapter clarification,
and the completed Appendix B verification receipts. Its mathematical
statements, displayed equations, proofs, register verdicts and reader programs
retain their v10 bytes. The fresh readers report 89 and 9 passes with unchanged
transcripts. The PDF has 27 pages and the complete source archive includes the
revision and verification records. Version publication remains pending; the
preceding published edition is v10, DOI `10.5281/zenodo.24658632`.
