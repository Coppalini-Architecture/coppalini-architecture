# The Theory of Everything — v9

Selected edition: 28 November 2026, rev c.

## Scope

The manuscript is an auditable formal register of named requirements,
certificates, falsifiers, and retained open burdens. Its register-level
verdict is **Closed and Complete** under the stated scope; **Derived** is
explicitly false. Internally constructed finite relations are derived or
replayed. Imported premises, declared placements, and conditional adapters
remain identified in the paper's Bound.

No native physical theory is claimed as derived from the root. The eight
non-closed entries retain their stated premise, burden, or falsifier.

## Reproduction

The readers require Python 3 and only the standard library. From the archive
root, run:

```sh
PYTHONHASHSEED=0 python3 receipt/check.py
PYTHONHASHSEED=0 python3 receipt/check_hamiltonian.py
```

Expected results:

- `receipt/check.py`: 89 PASS, 0 FAIL
- `receipt/check_hamiltonian.py`: 9 PASS, 0 FAIL

The supplied transcripts are `receipt/RESULTS.txt` and
`receipt/RESULTS-hamiltonian.txt`. The archive's inner `SHA256SUMS` validates
its own listed contents. The PDF here is byte-identical to the PDF embedded in
the archive.

## Contents

- `the_theory_of_everything_v9.pdf` — release manuscript
- `the_theory_of_everything_v9.tar` — source, readers, transcripts, inner
  integrity manifest, and Lean source-pin manifest
- `SHA256SUMS` — integrity manifest for the two release artifacts

## Rights

Copyright remains with Anthony Vito Coppa. No public reuse license is asserted
for this edition. Public availability does not itself grant permission to
reproduce, adapt, redistribute, or create derivative works; scholarly citation
and ordinary quotation remain governed by applicable law and academic practice.
