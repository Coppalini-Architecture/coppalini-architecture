# CMMM 010ab / v0.6.5 · signed-source screen interference audit

**Reference:** 010aa / v0.6.4; source commit `22e1818e12082132b7cf2176dee5f1c0ccba6bc4`. The R8 rotating source, 28 exact K8 edges, seven projectors, 4D source-prepared coframe, 34 contact station words and append-only receipts are unchanged.

**Observed before:** `spots()` placed bands at a mostly fixed seven-spoke angle; `sample()` used one hardcoded scalar ripple per spot and then added squared-band colors incoherently. The present `aperture_app.js` already supplies `sourceRead`, `metric`, `flux`, and the active contact to `Clear.draw()`. The required handoff existed; the renderer had not consumed `sourceRead`.

**Correction:** `spots()` consumes the current signed edge, band norm, scalar overlap, and spectral moment. Four distinct display modes (one per matched edge slot) form signed complex screen amplitudes, summed *within* each band before taking `re²+im²`. Seven separate nonnegative screen intensities are combined with declared sRGB display primaries. The source-to-image law is deterministic and 2π-periodic under the existing `R8` clock. No auxiliary `requestAnimationFrame` phase is introduced.

**Delta:** 29–34 select `P_{Δ}` and apply the mirror index to the reader/receipt. Their source phase remains `2π`, and base RGB pixels at 28 and 34 match. This retains the earlier 010aa return invariant. Pixel-level Δ emphasis is intentionally deferred: it would require a separately declared display-selection layer and regression change.

**Tests:** `test_core.cjs` PASS 109, `test_core_010y.cjs` PASS 2,024/28, `test_core_010z.cjs` PASS 105, `test_core_010aa.cjs` PASS 325, `test_core_010ab.cjs` PASS 222. Browser: desktop/mobile held frame, admitted step, mirrored source, direct RGB, 28/34 return, JSON export, and sandboxed iframe PASS. Source and package SHA256 verify with `verify_packet_010ab.py`.

**Strength:** The complex amplitude is a *declared mathematical screen synthesis* of the exact signed K8 coefficients. Frequencies and wavevectors are a display calibration, not measured field propagation or a formal identification of the physical quantum state. The coframe and classical SmoothCompletion equations retain their own source authority; kernel Lean replay remains open. No existing physical or provenance claims are promoted.
