# The Theory of Everything — v9 release receipt

**Date:** 28 November 2026
**Selected edition:** v9, rev c
**Path:** [`papers/theory-of-everything/v9/`](../papers/theory-of-everything/v9/)

## Artifacts

| Artifact | SHA-256 |
|---|---|
| `the_theory_of_everything_v9.pdf` | `50d498f41807d868949bc526995f4160f37f31cf6c4df770a558d7e8bbbfafc8` |
| `the_theory_of_everything_v9.tar` | `b3e5c07d687106e9981a6d0ae096ea8dccbe63137ada53c646e9ddfdbadd90d4` |

The release PDF is byte-identical to the PDF carried inside the tar archive.

## Reproduction receipt

The archive's deterministic readers use only Python 3 standard-library
facilities. They replayed transcript-identically under `PYTHONHASHSEED=0`,
`1`, and `12345`:

- `receipt/check.py`: 89 PASS, 0 FAIL;
- `receipt/check_hamiltonian.py`: 9 PASS, 0 FAIL.

## Scope receipt

The register is Closed and Complete at its stated scope; `Derived=false`.
The eight non-closed entries retain their declared placement, condition, or
unbuilt status. The historical Noether and Einstein attributions are
provenance, not new certificates or derivations. The Lean material remains an
external source-pin manifest, not a register certificate.

This edition supersedes R27 as the selected edition while retaining R27 and
the earlier formal edition at their original paths.
