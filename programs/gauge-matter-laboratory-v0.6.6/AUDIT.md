# 010ac · Depth iris source and contact audit

**Reference fixed:** 010ab head `f550487823da9bdb9b4f2a14f109f989c37e7d15`.
The source operators (`cmmm_core_010w`, `aperture_core`, `pi_site_lattice`,
`axial_projection`) retain their old mathematical offices and code bytes.

**Witnessed difference:** 010ab emitted unchanged RGB pixels for 28–34 because
`selectedDelta` was carried in spots but not applied to color. Its full-viewport
pixel synthesizer also recalculated radial coordinates and expensive wave
functions even at pixels outside the virtual iris.

**Correction:** Cache chart geometry keyed to actual viewport; skip outside
radius 1.04; evaluate incoming and emerging two-path complex screen interference
across three virtual depth stations (pre/gate/post); retain the luminous center.
Select six Δ bands by their receipted station addresses without changing θ=2π
or the seven exact K8 band weights. This selection is a screen gain, 1.42/0.76.

**Invariants:** 28+6=34; first 28 contacts return θ to 2π; stations 23 Jump,
24 Glue, 34 Drift; `||m||=||q||=1`, Lagrange identity, inside/outside spectral
mirror weights; fixed Π=I4 with metric-preserving U4 and mirror-odd f; Higgs
neutral vacuum; append-only turn/source/config/camera receipts.

**Testing:** prior 46,109,2024,28,105 and 325 finite suites pass; inherited
010ab suite 228 in its updated display contract; new 010ac test 87 assertions;
desktop, mobile and sandboxed iframe PASS. The old 010ab test's claim of RGB
identity at 28 and 34 is superseded in this candidate *only*. The returned
source projector weights remain equal. Source-bounded checks, not a field PDE.

**Performance:** local Node 1320×550 3-run means: predecessor 92.3ms, new
43.9ms (~2.10×), 21,852/33,600 pixel sample sites skipped (65.0%).
The display site count is distinct from the source's 28 π-sites.

**Technical residual:** the screen wavevectors, depth chart, amplitude gains,
RGB transfer function and camera coordinates are declared display parameters;
this establishes a computational model, not physical SU(3) holonomy, quantum
wavefunction interference, retinal transparency, or a global real-spacetime
coframe theorem. Classical SmoothCompletion remains analytically source-owned
and Lean 010v kernel replay is pending.
