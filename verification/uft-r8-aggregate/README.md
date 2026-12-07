# UFT R8 aggregate Lean audit

This record covers **100 named algebraic theorem statements** in Lean 4.33.0:

- 87 statements retained from the published UFT continuation;
- seven structural-seam lemmas in `proofs/UFTChain/Seams.lean`;
- six finite charged-Higgs phase/read lemmas in `proofs/UFTChain/HiggsWinding.lean`.

`COMPILATION_RECEIPT.json` names every statement and compilation input, binds source and compiled-object hashes, and records the complete axiom gate and fresh kernel replay. `Audit.log` contains all 100 theorem reports. `KERNEL_REPLAY.log` is the recorded fresh replay. The allowed theorem axioms remain `propext`, `Classical.choice` and `Quot.sound`; `sorryAx`, `Lean.ofReduceBool` and unexpected theorem axioms are rejected. The standard fresh checker skips unsafe/partial implementation declarations; the theorem-axiom gate is checked separately.

`MUTATION_RECEIPT.json` and `controls/` retain the eight existing altered-claim controls and their compiler rejection logs. `PRESERVATION_RECEIPT.json` checks that all 87 prior theorem names remain in order and that the twelve inherited compilation inputs remain byte-identical. The generated `Audit.lean` inventory is expanded to import and report the two new modules; no inherited theorem definition is changed.

The added seam results cover the stated hypercharge constraint system, two-amplitude electromagnetic reference, metric-sector variation right inverse, and a general projection obstruction. The phase results are finite realified charged-coordinate identities and weighted-read identities. The Riemann theta integral remains an attributed analytic input; its integral identity, physical optical calibration, general source update, full coframe converse, smooth/global completion and instrument construction retain their separately stated proof scopes. This inventory does not certify a complete physical theory or fill absent construction obligations.

Reproduce with the pinned Mathlib commit in `lake-manifest.json`:

```sh
python3 scripts/uft_chain/compile.py --lean-bin "$(elan which lean)" --mathlib-root .lake/packages/mathlib --replay
python3 scripts/uft_chain/controls.py --lean-bin "$(elan which lean)" --mathlib-root .lake/packages/mathlib
```

The CI workflow uses the same two commands. Current runner artifacts are written under `build/uft-chain`; the retained release record here is a separate completed local event. Older `verification/uft-chain` receipts preserve the original 87-statement run.
