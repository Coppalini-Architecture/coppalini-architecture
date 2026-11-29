# The Theory of Everything - v11 candidate (rev a)

**Pending publication.** This is the proposed successor to v10 (rev a),
<https://doi.org/10.5281/zenodo.24658632>, in the existing version series
<https://doi.org/10.5281/zenodo.24637231>. No version DOI is assigned to this
candidate. Appendix B and `CHANGELOG.md` give the scoped editorial changes.

The source package contains the candidate PDF and LaTeX source, the unchanged
v10 readers and transcripts, `lean/PIN.txt`, follow-up verification receipts and
reports, `REVISION_RECEIPT.json`, and an inner `SHA256SUMS`.

## Reproduction

From this directory:

```sh
sha256sum -c SHA256SUMS
PYTHONHASHSEED=0 python3 receipt/check.py
PYTHONHASHSEED=0 python3 receipt/check_hamiltonian.py
```

The first reader uses Python's standard library; the second also requires
`sympy` and `mpmath`. Expected results are 89 PASS, 0 FAIL and 9 PASS, 0 FAIL.
The candidate's verification runs reproduced both shipped transcripts byte for
byte. The two scripts and transcripts retain their v10 hashes.

The original LaTeX article class, margins, fonts and mathematical packages are
retained. With a complete LaTeX installation, run
`pdflatex the_theory_of_everything.tex` twice. The recorded candidate build uses
pdfTeX 1.40.26 (TeX Live 2025/dev/Debian), LaTeX2e 2024-11-01 patch level 2.
The revision receipt records the scratch-local format setup used in that build.

The register's definitions, entries and verdicts retain their stated scope.
The completed Lean follow-up is a companion verification record and remains
separate from the Python entry certificates. `verification/` contains the
fresh-kernel replay receipt, compiled root-usage report, naming map and Python
reader-replay receipt. The exact source, object and log pins of that follow-up
remain in its receipts; this archive does not contain a Lean installation.

The retained copyright and reuse boundary is in `LICENSE-STATUS.md`.
