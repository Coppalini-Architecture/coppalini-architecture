# Integrated UFT R8 working update

Read `Unified_Field_Theory_v5_1_R8_Integrated_WORKING.pdf`, especially §8.2.3 and §8.5.1. The integrated draft retains the preceding five structural-seam clarifications and adds the root-to-Riemann/Higgs-coordinate composition.

`README.md` gives the mathematical account and corrected source reading. `SOURCE_LEDGER.json` identifies the fifteen inspected sources and their versions. `SOURCE_RECEIPT.json` and `TYPESETTING_RECEIPT.json` bind this source to this PDF. All files remain working candidates; the published R7 edition is unchanged.

The package is additive atop public archive commit `2089c96d4c253975c60f92f537ab0ed48077ab38` of `Coppalini-Architecture/coppalini-architecture`. Extract it at the repository root.

1. Restore the pinned Lean 4.33.0 / Mathlib checkout and compile the published tranche with `scripts/uft_chain/compile.py`, as described in its README. This supplies `build/uft-chain`.
2. Run `python3 research/uft-structural-seams/check_seams.py` and `python3 research/uft-riemann-higgs-integration/check_integration.py`.
3. Replay the carried reader: `python3 research/uft-riemann-higgs-integration/provenance/check_xi_dynamics_inherited.py`.
4. Run each new `replay_lean.py` with `--lean-bin /path/to/lean --mathlib-root /path/to/pinned/mathlib --prior-build build/uft-chain --replay`.
5. `prepare_candidate.py` in the seams folder generates the prior working source from unchanged R7. `prepare_integrated.py` in this folder then generates the integrated source and patch. The included PDF is already built with the matching STIX Two offline cache from the R7 release.
6. Verify file bytes from the repository root: `sha256sum -c research/uft-riemann-higgs-integration/SHA256SUMS`.

The finite algebraic checks, Lean theorem audits, classical analytic input and numerical integral probes have separate scopes. Their receipts preserve those distinctions.
