# 010aa · Exact-read correction receipt

**Reference:** v0.6.3, source branch `codex/clear-onyx-cmmm-clear-field-010z`, head `000d570143e3bc1cc37e57348ec209b37a731919`.

## Witnessed failure and repair

1. **Unreceipted animation:** the old `phaseTime` advanced on `requestAnimationFrame` while the contact counter remained unchanged; a `-1.3 × phase` renderer harmonic also prevented a pixel-perfect return at 2π. The new renderer depends only on `{source, contact θ, side, v, lens}`. It uses integer-harmonic phase coefficients. The run loop calls a single `next(1)` per tick. `0/34`, held `1/34`, and paused states have bitwise-repeatable RGB output at the same canvas size.
2. **Band authority:** the existing source recomputation `R₈(θ) -> 28 signed edges -> seven K₈ orthogonal matching projectors` was already present. The source remains unchanged. The visual uses these actual values with a disclosed nonlinear sRGB camera transfer. The extra visual clock was removed; no synthetic SU(3) or complex wavefunction operator was introduced.
3. **Metric/flux ownership:** previous GUI read `g=±f=v²/2` on a source-independent prepared transverse sample. The revised explicit adapter injects the first real two-plane of `m₀`, obeying `P₁₂R₈(θ)=U₂(θ)P₁₂`, with an unchanged `Π=I₄`. The metric/flux magnitude is `(v²/2)‖P₁₂m₀‖²`; the mirror reverses f while preserving g. The original `punctureRead()` is retained as the earlier fixed source-independent witness.
4. **Receipt:** every contact includes source hash, exact station order, θ address, seven weights, g/f sample, first-plane projection norm and FNV32 state checksum. Source/config changes retain separate append-only entries.

## Verified checks

- `node test_core.cjs`: previous aperture 109/109 and root 46/46.
- `node test_core_010y.cjs`: previous π-site 2024 and camera 28.
- `node test_core_010z.cjs`: previous RGB 105.
- `node test_core_010aa.cjs`: **325 additional finite assertions**.
- `python3 test_browser_010aa.py`: desktop and mobile held image determinism; first contact image change; pause; source magnitude change; g mirror retention/f sign reversal; 28 phase return; six Δ non-motion; full receipt export. Sandboxed Gauge & Matter Laboratory study test passes.
- `python3 verify_packet.py`: checks source SHA-256 manifest and ZIP members.

## Boundaries

Bitwise frame identity is tested at a fixed viewport, GPU/browser and configuration; aspect ratio, camera lens, window size, semantic office and source edits are separately typed state changes. The displayed RGB field is a deterministic numerical read, not a physical wavefunction measurement or SU(3) gauge-color solver. The `R₈` four-plane clock and the `Q` Hermitian projector clock retain separate source offices. No full cross-carrier intertwiner or real field-theory closure is promoted. Classical smooth Einstein–Maxwell bracket closure stays in its published analytic jurisdiction; Lean 010v kernel replay remains pending.
