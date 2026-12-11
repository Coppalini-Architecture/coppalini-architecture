# Clear Onyx · CMMM Retinal Hemisphere · 010ad / v0.6.7

**Anthony V. Coppa · Coppalini Architecture · 11 December 2026.**

This versioned candidate replaces 010ac's flat Cartesian iris chart with an orthographic **upper-hemisphere S² display** of the existing exact eight-address, 28-edge K₈ register. An admitted contact is still the only phase advancement. The six Δ contacts select readout bands while the 28-contact source phase and projector weights remain returned. No original source file or production site is overwritten.

## Launch

Open `clear-onyx-cmmm-retinal-hemisphere-v0.6.7.html` locally. The self-contained HTML works without external requests. Use the six named **source-seed** options; selecting one prepares its UTF-8 packet and records the change, while **Read into field** repeats the chosen read. Run, step, return, mirror, and export retain their prior functions. In Reader tuning, compare Axial and Flat or select the Higgs scale and lens.

```bash
python3 build.py
node test_core.cjs
node test_core_010y.cjs
node test_core_010z.cjs
node test_core_010aa.cjs
node test_core_010ab.cjs
node test_core_010ac.cjs
node test_core_010ad.cjs
python3 test_browser_010ad.py
node generate_receipt_010ad.cjs
python3 verify_packet_010ad.py
```

The `build.py` source order is `template.html`, `cmmm_core_010w.js`, `aperture_core.js`, `pi_site_lattice.js`, `axial_projection.js`, `axial_renderer.js`, `clear_field_renderer.js`, `aperture_app.js`, plus `source_010v_receipt.json`.

## Fixed mathematical offices

- **π**: the author's declared recognition bit/address across all 28 sites; JavaScript's `Math.PI` is the scalar angle for numerical turns.
- **U(θ)**: the real rotation in the existing **R8 finite signal carrier**; phase `θₙ = 2π min(n,28)/28`, with n=0 initially held; contacts 29–34 return spectral readouts while `θ` and source projector weights stay fixed.
- **Π = I₄**: fixed four-dimensional coframe. `g=Πᵀ(G⊕I₂)Π` and `f=Πᵀ(0₂⊕C₁)Π` retain their source and mirror sign contracts, independently of screen position.
- **Eight labels / K₈**: P¹(F₇) address labels `{0,1,2,3,4,5,6,∞}` and `\binom82=28` exact unordered edges. The seven four-edge matchings partition the K₈ exterior-square coefficients and obey `〈m,q〉² + Σ||Pℓ(m∧q)||²=1` for the normalized real source pair.
- **S² retina**: a deliberately chosen *screen-space embedding* of those eight addresses. For normalized screen coordinates `u²+v²≤1`, `n=(u,v,√(1-u²-v²))` is unit. Vertex positions are display-chart choices; connections use shortest great-circle arcs. Screen RGB uses signed coefficients in a declared interference synthesis. The sphere's unit norm does not assert a new SU(2), SU(3), physical Bloch-sphere, or spacetime field identification.
- **Δ band readout**: `29..34 → P1..P6` on the inside, mirror-correct on the outside. Gains 1.42 / 0.76 alter *display amplitudes*, not the exact mathematical source vector or its seven weights. Contact 34 remains **Drift**. The canonical typed closing label remains `28+6Δ=Φ²`; finite count is `28+6=34`.

## Source selector

The six labels — π · Central Silence, Φ · Golden eigenline, Q · Fibonacci advance, 548 · Phase-iris wheel, SU(3) · Color-lift cue, and m∧q · 28-edge wedge — are **declared source seed strings passed to the existing UTF-8→R8 reader**. Selecting `SU(3)` does not run the v0.5.9 SU(3) color-link field engine; selecting `Φ` does not calculate a golden eigenvalue. That source/kernel correspondence remains a separately typed adapter.

## What is checked

- Previous finite source and geometry tests: 46 root, 109 aperture, 2024 π-lattice, 28 camera, 105 RGB, 325 source/coframe, 228 interference and 87 depth/Δ assertions.
- New 010ad unit hemisphere and K₈ geodesic regression: **22,689 assertions pass**.
- Chromium desktop/mobile and sandboxed iframe tests pass, including selector change and append-only receipt export.
- One machine's Node benchmark at 1320×550, seven warmed renders: old 010ac **44.2 ms** mean; 010ad **29.0 ms** mean. Timing is an environment-specific observation.

**Publication boundary:** candidate only. Earlier 010ac and Gauge & Matter v0.5.9 remain available. Production is unchanged. The classical SmoothCompletion Einstein–Maxwell analytic brackets and Lean 010v replay retain their independently recorded statuses.
