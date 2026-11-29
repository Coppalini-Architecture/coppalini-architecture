# The Theory of Everything — v10 (rev a)

Edition of 29 November 2026. Supersedes v9 (rev c, 28 November 2026), https://doi.org/10.5281/zenodo.24637232 . No entry, certificate, reader or verdict has changed; see Appendix B of the paper for the changes and for the companion Lean checker release.

This archive contains the release PDF, its LaTeX source, and deterministic
readers for the finite certificates stated in the paper.

## Scope

The manuscript is a formal register of named requirements, certificates,
falsifiers, and retained open burdens.  Its register-level verdict is
**Closed and Complete** under the stated scope; **Derived** is explicitly
false.  Internally constructed finite relations are derived or replayed.
Imported premises and non-closed entries remain identified in the paper's
Bound.

## Reproduction

`receipt/check.py` requires Python 3 and only the standard library.
`receipt/check_hamiltonian.py` also imports `sympy` and `mpmath`
(`pip install sympy mpmath`).  From this directory, run:

```sh
PYTHONHASHSEED=0 python3 receipt/check.py
PYTHONHASHSEED=0 python3 receipt/check_hamiltonian.py
```

Expected results:

- `receipt/check.py`: 89 PASS, 0 FAIL
- `receipt/check_hamiltonian.py`: 9 PASS, 0 FAIL

The corresponding expected transcripts are retained as
`receipt/RESULTS.txt` and `receipt/RESULTS-hamiltonian.txt`.

## Contents

- `the_theory_of_everything.pdf` — release manuscript
- `the_theory_of_everything.tex` — LaTeX source
- `receipt/` — readers and expected transcripts
- `lean/PIN.txt` — commit and file hashes of the Lean sources cited in Appendix A.12 (a manifest; no Lean run is part of this archive; its addendum names the later checker release)
- `SHA256SUMS` — file-integrity manifest
- `LICENSE-STATUS.md` — retained copyright and reuse boundary

## Rights

Copyright remains with Anthony Vito Coppa.  This archive does not assert a
public reuse license.  Public availability does not itself grant permission
to reproduce, adapt, redistribute, or create derivative works; scholarly
citation and ordinary quotation remain governed by applicable law and
academic practice.
