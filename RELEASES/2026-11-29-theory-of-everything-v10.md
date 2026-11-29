# The Theory of Everything — v10 release receipt

**Date:** 29 November 2026
**Selected edition:** v10, rev a (supersedes v9, rev c)
**Path:** [`papers/theory-of-everything/v10/`](../papers/theory-of-everything/v10/)
**v9 record:** <https://doi.org/10.5281/zenodo.24637232>
**v10 Zenodo record:** <https://doi.org/10.5281/zenodo.24658632> (a new version of the v9 record; nine files, md5 shown by Zenodo matches the staged files)
**All versions:** <https://doi.org/10.5281/zenodo.24637231>

## Artifacts

| Artifact | SHA-256 |
|---|---|
| `the_theory_of_everything_v10.pdf` | `60c40fba61371a781c778849fc58901805cc8148dfcf80520a3e55d2ebe99033` |
| `the_theory_of_everything_v10.tar` | `df4480adaaf644fb95dba5560fdfd36f8f87da40a8ba2860e17cb83c4f41ff1e` |

The release PDF is byte-identical to the PDF inside the tar archive (26 pages).

## What changed from v9

No entry, certificate, reader or verdict changed. The edition line prints the v9
DOI. Appendix A.12 and Disclosure item 6 state that the 14 pinned Lean files are
byte-identical at the Lean checker release commit
`7737212b27eb4d1d36d2bd6644a7541a3ebe0883`. New Appendix B: changes from v9,
the artifacts, the 011 chain and the register, the outside audit, and replay.
The proof of Theorem 4.2 states that mutation M14 fails exactly E3a and E4
(wording only).

## Reproduction receipt

Both readers' transcripts reproduce byte for byte under `PYTHONHASHSEED=0`:
`receipt/check.py` 89 PASS, 0 FAIL; `receipt/check_hamiltonian.py` 9 PASS, 0 FAIL
(needs `sympy` and `mpmath`).

## Scope receipt

Closed and Complete at the stated scope; `Derived=false`. The Lean checker
release is an adjacent record: the paper cites the 010 stages only, and neither
record is an input to the other's verdict. Rights are unchanged from v9:
copyright retained, no public reuse license asserted.

Public page: <https://eulershiddenl.ink/theory-of-everything/>
