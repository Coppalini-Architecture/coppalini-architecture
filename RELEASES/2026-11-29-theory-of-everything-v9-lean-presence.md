# The Theory of Everything v9 · Lean presence addendum

**Date:** 29 November 2026
**Selected edition:** v9, rev c. Unchanged: the PDF and tar, and their hashes, are those of [`2026-11-28-theory-of-everything-v9.md`](./2026-11-28-theory-of-everything-v9.md).
**Office:** presence of the Lean chain beside the paper; routing of an outside cold audit

## Entry

| Field | Value |
|---|---|
| Lean source commit | `7737212b27eb4d1d36d2bd6644a7541a3ebe0883` (`main` at the time of this record) |
| CI replay | run 46281928019, Lean 4.33.0, clean checkout, success |
| Bundle sha256 | `21e00200fa5f2dd58a8a8ca782180aa04762855d22d4e82eecaaa12f15b05725` |
| Archive sha256 | `cc2620c4636d18e876ee69a5ef18488c4f357a0cc996a821a9843bad3bd445b9` |
| Direct downloads | <https://eulershiddenl.ink/proofs/checker/> (bundle, archive, receipt, CI log, 72 sources) |
| One-file handle | [`2026-11-29-theory-of-everything-v9-lean-presence/HANDLE.md`](./2026-11-29-theory-of-everything-v9-lean-presence/HANDLE.md) · sha256 `911dfb3a2b028e0a77c3717d474d13f9a3f836ee58c86b4a60555a0cfb1fad7b` |
| External audit, verbatim | [`2026-11-29-theory-of-everything-v9-lean-presence/EXTERNAL_AUDIT_2026-11-29.md`](./2026-11-29-theory-of-everything-v9-lean-presence/EXTERNAL_AUDIT_2026-11-29.md) · sha256 `8d67951e74176422fe23071dce4a9b14943f911e583a7da28e2c64a18ed8f0c7` |

## Relation to the paper's Lean pin

The tar's `lean/PIN.txt` names commit `b9e939d514a63fb021592f79a316f70cbc70ed8a` and 14 files. All 14 are byte-identical at `7737212b27eb…`. The pin's "not done" line (no local replay; CI log not retained) is superseded for those files by the replay above, whose log is retained. The replay elaborates the 010 files; per-theorem axiom reports in the receipt are for the 011 theorems only.

## Observation

`receipt/check_hamiltonian.py` imports `sympy` and `mpmath`; the v9 README and the 2026-11-28 record describe the readers as standard-library only. With both installed, `check.py` (89 PASS, 0 FAIL) and `check_hamiltonian.py` (9 PASS, 0 FAIL) reproduce their shipped transcripts byte for byte under `PYTHONHASHSEED` 0, 1 and 12345. The shipped artifacts are not changed by this record.

## Boundary

This record adds access and routing. It does not alter the paper, any Lean source, the paper's register verdict, or the Lean release's boundary (§7 of the handle). The external audit's statements about the paper are carried, not adjudicated.
