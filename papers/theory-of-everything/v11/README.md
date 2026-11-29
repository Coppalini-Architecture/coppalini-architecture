# The Theory of Everything - v11 candidate (rev a)

**Candidate pending publication.** Prepared 29 November 2026 as the proposed
successor to v10 (rev a), <https://doi.org/10.5281/zenodo.24658632>, within the
existing version series <https://doi.org/10.5281/zenodo.24637231>. This candidate
has no version DOI and makes no claim of publication.

## Contents

- `the_theory_of_everything_v11_candidate.pdf` - candidate manuscript.
- `source/the_theory_of_everything.tex` - editable LaTeX source.
- `the_theory_of_everything_v11_candidate.tar` - the complete `toe/` source
  package, including the same PDF, unmodified readers and transcripts, original
  Lean source pin, follow-up verification records, and an inner checksum manifest.
- `CHANGELOG.md` - the scoped editorial changes from v10.
- `REVISION_RECEIPT.json` - source identities, preserved mathematical text,
  reader replay, build and visual-review record.
- `SHA256SUMS` - integrity manifest for every file in this candidate directory
  other than the manifest itself.

The register's definitions, twenty-two entries, nine demands and verdicts are
retained. Its stated result remains Closed and Complete over its declared
jurisdiction, with Derived false. The revision identifies the author-selected
jurisdiction and the Euler adapter's normalization, then records the completed
Lean verification follow-up. Details and unchanged boundaries are in Appendix B.

## Verify and reproduce

From this directory:

```sh
sha256sum -c SHA256SUMS
tar -xf the_theory_of_everything_v11_candidate.tar
cd toe
sha256sum -c SHA256SUMS
PYTHONHASHSEED=0 python3 receipt/check.py
PYTHONHASHSEED=0 python3 receipt/check_hamiltonian.py
```

The first reader requires Python's standard library. The second also requires
`sympy` and `mpmath` (`python3 -m pip install sympy mpmath`). Expected results:
89 PASS, 0 FAIL and 9 PASS, 0 FAIL. Both replays reproduced the shipped
transcripts byte for byte; the two scripts and two transcripts are unchanged
from v10.

The document retains the existing LaTeX article layout. With a complete LaTeX
installation, run `pdflatex the_theory_of_everything.tex` twice from the archive
root. The candidate was compiled with pdfTeX 1.40.26 (TeX Live 2025/dev/Debian),
LaTeX2e 2024-11-01 patch level 2. The exact build receipt identifies the local
engine, format setup and PDF.

The Lean follow-up is CI run
<https://github.com/Coppalini-Architecture/coppalini-architecture/actions/runs/46295340324>
at commit `1967ba1d71e05eaedf7fd88a0dbe689746fbc1cd`, retaining the proof-source
bytes of the original checker commit
`7737212b27eb4d1d36d2bd6644a7541a3ebe0883`. This package retains the kernel-replay
receipt, compiled root-usage report and provenance-name mapping under
`source/verification/` (under `verification/` after archive extraction).

Copyright and reuse status are retained in `source/LICENSE-STATUS.md`.
