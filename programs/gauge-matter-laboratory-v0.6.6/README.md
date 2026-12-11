# Clear Onyx · CMMM Depth Iris · 010ac / v0.6.6

Coppalini Architecture · authorial source: A. V. Coppa · 11 December 2026.

Candidate successor to the source-fixed 010ab / v0.6.5 coherent-screen aperture.
The retained R8 clock, 28 K8 signed edge comparisons, fixed Π coframe,
34-contact relay, Higgs neutral vacuum readout and CMMM semantic/spectral
codebooks have not been replaced. The production website remains unchanged.

## Use

Open `clear-onyx-cmmm-depth-iris-v0.6.6.html` locally. Change UTF-8 source,
select the reader's semantic office, advance one admitted contact or run the
contact clock, and compare inside/outside. The virtual iris receives a three-
section depth projection of the 28 signed K8 reads. A separate drawer retains
flat comparison, display lens and completed-28/34 shortcuts.

## What changed

- `getGrid()` caches the normalized xy/radial/puncture/iris mask arrays, keyed
  by both the sample grid *and* viewport dimensions. It skips pixel evaluation
  outside a radius 1.04 (display chart units); the iris center is luminous.
- `spots()` retains the exact signed edge, squared projector weight, harmonic
  slot, scalar overlap, spectral moment and mirror band. It adds a three-depth
  DISPLAY chart with `zPre > zGate=3.85 > zPost` (existing `axial_projection.js`
  camera); no Lorentzian or Yang–Mills identification of this depth is asserted.
- `complexBands()` combines incoming and outgoing complex screen-space path
  amplitudes for each of seven K8 bands, with an unobstructed direct gate read.
  All spatial phase/shear coefficients belong to the declared *screen adapter*,
  whereas the 28 source coefficients and seven projector norms come from R8.
- Contact `28` returns θ=2π. Contacts `29–34` select P1..P6 respectively;
  the mirror reads corresponding P6..P1. The RGB display applies a declared
  1.42 active-band amplitude gain and 0.76 background-band amplitude gain.
  This alters the display without changing the source state or K8 norms.
  At contact 34 (Drift), P6 remains selected; the next cycle begins from its
  own source-contact read.
- Source/config/phase/camera operations retain their established receipts.
  The exported `visualProjection` now records the chosen display attention,
  virtual depth register, circular mask/pixel count and state/phase checksum.

## Source truth

For normalized real packet vectors m,q, K8 bands retain

`dot(m,q)^2 + sum_ell ||P_ell(m wedge q)||^2 = 1`.

The selected first real R8 plane has an exact 2D intertwiner into the fixed
Π=I4 transverse coframe. Source changes alter the prepared g/f magnitude;
U4 preserves that magnitude and the mirror reverses f. This is the retained
selected domain, not a universal eight-to-four Dirac map. `28+6Δ=Φ²` stays
the author-typed SmoothCompletion form; finite cardinality is 28+6=34.

The visual three-depth interference is a deterministic finite screen chart,
not an experimentally established 3D optical propagation, physical SU(3)
gauge holonomy or a quantum wavefunction. Classical smooth Einstein–Maxwell
brackets remain source-owned; the 010v Lean proof-form remains pending replay.

## Reproduce

```
python3 build.py
node test_core.cjs
node test_core_010y.cjs
node test_core_010z.cjs
node test_core_010aa.cjs
node test_core_010ab.cjs
node test_core_010ac.cjs
python3 test_browser_010ac.py
node generate_receipt_010ac.cjs
python3 verify_packet_010ac.py
```

`test_core_010ab.cjs` in this NEW candidate has one predecessor assertion
retuned: the 28→34 source projector identity is still exact, while a selected
Δ screen read intentionally changes the emitted RGB bytes. Its original
010ab version is retained unchanged under the previous version's path.

Local exploratory Node benchmark at viewport 1320×550 (3 runs) measured the
predecessor renderer at ~92 ms and this masked/cached renderer at ~44 ms,
roughly 2.1× faster on that setup. This is not a cross-device benchmark.
