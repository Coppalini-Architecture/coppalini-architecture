# Clear Onyx · CMMM Scalar Pupil · 010ae / v0.6.8

**Coppalini Architecture · Anthony V. Coppa · 11 December 2026.**

A narrow display refinement on the exact source-owned 010ad S² retinal hemisphere and 010v/010w finite CMMM wheel. The eight projective address labels, 28 signed edge coefficients, seven K8 projector norms, Π coframe, U(θ) contact clock, mirror relation, 34 retained occurrences, and six Δ display selections are preserved. Earlier 010ad files are not changed.

## Run

Open `clear-onyx-cmmm-scalar-pupil-v0.6.8.html` locally. The built page is self-contained. Choose one of six declared UTF-8 seed packets, step or run the 28-contact phase loop, continue through the six spectral return readouts, flip the mirror, and export the JSON receipt.

```bash
python3 build.py
node test_core.cjs
node test_core_010y.cjs
node test_core_010z.cjs
node test_core_010aa.cjs
node test_core_010ab.cjs
node test_core_010ac.cjs
node test_core_010ad.cjs
node test_core_010ae.cjs
python3 test_browser_010ae.py
node generate_receipt_010ae.cjs
python3 verify_packet_010ae.py
```

## What changed, exactly

**Scalar pupil.** The source scalar `inner = <m,q>` determines `rPupil=.135+.095*abs(inner)` in the declared S² screen chart. Every K8 band's coherent screen-space power is multiplied by `1-exp(-r²/(2*rPupil²))`. This is an *apodization/readout convention*: the source exterior-square coefficients do not mathematically vanish merely because an unrelated screen coordinate equals zero. The central RGB pixel is a computed dark pupil (~5,5,5); a narrow rim has gold/cyan luminance governed by `inner²`. No black overlay disc is painted.

**Seven rails and twenty-one chords.** The exact K8 edge partition is `{[7,ell]:ell in Z7}` plus 21 others. In this selected orthographic S² chart the infinity address 7 is fixed at the viewing pole `[0,0,1]`; seven source-weighted rails converge toward the scalar pupil horizon, and 21 remaining edge arcs remain transverse. The extra rail focus, band width, and contrast are screen-display gains, not a new physical holonomy law. Infinity is a projective address, not a privileged physical origin of π.

**Coherent seven-band RGB.** Complex amplitudes combine across the four sites in each band, then their magnitudes square. The scalar pupil window, rim, and sRGB tone mapping operate only on the displayed pixels; neither the exact `〈m,q〉² + Σ||Pℓ(m∧q)||²=1` source identity nor the physical coframe read is changed. `deltaSelection` applies active/background display gains `1.55/.62` for contacts 29–34; the source phase and seven source norms remain fixed after contact 28.

**Tests.** Tests inherited from 010z, 010ac, and 010ad are updated in this *new candidate only* to replace their old bright-center assertion with the admitted dark-pupil read. The former versions and their test conditions remain accessible in their own repositories and bundles. Dedicated 010ae checks cover source-dependent pupil radius, center <14 RGB, 7/21 family partition, source-to-ring differences, deterministic output, contact-phase return, mirror g/f, and six Δ readout selections.

**Scope.** The S² chart, dark pupil, rim, interference phase placement, RGB transfer, and geodesic draw are display mechanics. π is the user's formal reference bit while `Math.PI` supplies the numeric turning parameter. `Π=I₄` continues to carry the selected 4D coframe metric and two-form. This finite screen is not a Standard Model SU(3) solver, a physical Lorentzian geodesic manifold, or proof of quantum coherence. The classical real C∞ SmoothCompletion six brackets remain source-owned and Lean 010v kernel replay pending.

**Release boundary:** a new versioned development candidate; production, homepage, earlier 010ad and the original Gauge & Matter studies are unchanged.
