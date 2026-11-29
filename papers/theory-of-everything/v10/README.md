# The Theory of Everything — v10

Selected edition: 29 November 2026, rev a. Supersedes v9 (rev c, 28 November 2026), <https://doi.org/10.5281/zenodo.24637232>.

## Scope

The manuscript is an auditable formal register of named requirements,
certificates, falsifiers, and retained open burdens. Its register-level
verdict is **Closed and Complete** under the stated scope; **Derived** is
explicitly false. No native physical theory is claimed as derived from the
root. The eight non-closed entries retain their stated premise, burden, or
falsifier.

## Changes from v9

No entry, certificate, reader or verdict has changed. The register, `check.py`
(89 PASS) and `check_hamiltonian.py` (9 PASS) are identical to v9, and the v9
transcripts reproduce byte for byte. Edition changes, listed in Appendix B.1:
the edition line and the v9 DOI; Appendix A.12 and Disclosure item 6 state the
identity of the 14 pinned Lean files at the Lean checker release commit
`7737212b27eb4d1d36d2bd6644a7541a3ebe0883`; a new Appendix B connects the
register to the checker release, the 011 chain and the outside audit; the
proof of Theorem 4.2 states that mutation M14 fails the two clauses E3a and E4
(wording only).

## Reproduction

`receipt/check.py` needs Python 3 and only the standard library.
`receipt/check_hamiltonian.py` also imports `sympy` and `mpmath`
(`pip install sympy mpmath`). From the archive root:

```sh
PYTHONHASHSEED=0 python3 receipt/check.py
PYTHONHASHSEED=0 python3 receipt/check_hamiltonian.py
```

Expected: 89 PASS, 0 FAIL; and 9 PASS, 0 FAIL. The transcripts are
`receipt/RESULTS.txt` and `receipt/RESULTS-hamiltonian.txt`. The archive's inner
`SHA256SUMS` validates its own contents. The PDF here is byte-identical to the
PDF in the archive.

## Contents

- `the_theory_of_everything_v10.pdf` — release manuscript
- `the_theory_of_everything_v10.tar` — source, readers, transcripts, inner manifest, Lean pin with addendum
- `SHA256SUMS` — integrity manifest for the two release artifacts

## Lean presence

The Lean checker release (commit `7737212b27eb4d1d36d2bd6644a7541a3ebe0883`, CI run 46281928019) is at <https://eulershiddenl.ink/proofs/checker/>; one file holds the identifiers, downloads, verify commands and audit dispositions: [`HANDLE.md`](../../../RELEASES/2026-11-29-theory-of-everything-v9-lean-presence/HANDLE.md). Capstone page: <https://eulershiddenl.ink/theory-of-everything/>.

## Rights

Copyright remains with Anthony Vito Coppa. No public reuse license is asserted
for this edition. Public availability does not itself grant permission to
reproduce, adapt, redistribute, or create derivative works; scholarly citation
and ordinary quotation remain governed by applicable law and academic practice.
