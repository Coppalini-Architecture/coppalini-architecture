# Clear Onyx · CMMM 010aa / v0.6.4
## Contact-locked signal field and source/coframe preparation

**Coppalini Architecture · 11 December 2026 · development candidate.**

Source predecessor: 010z / v0.6.3, branch `codex/clear-onyx-cmmm-clear-field-010z`, pinned commit `000d570143e3bc1cc37e57348ec209b37a731919`. All prior candidate files remain unchanged. This edition corrects a witnessed display-only animation path that caused RGB pixels to move between admitted contacts, and adds one explicit source-to-four-dimensional-coframe preparation adapter. The established 34-contact source ledger and the 7×4 K₈ projection remain authoritative.

### Run

Open `clear-onyx-cmmm-contact-locked-v0.6.4.html` in a modern browser, or run:

```sh
python3 build.py
node test_core.cjs
node test_core_010y.cjs
node test_core_010z.cjs
node test_core_010aa.cjs
python3 test_browser_010aa.py
python3 verify_packet.py
```

### Corrected dependency

- Source `UTF-8` → two normalized real eight-coordinate vectors `m₀,q₀`, with a non-cryptographic FNV32 source address.
- At admitted contact `n`, use the **existing** wheel angle `θₙ=2πmin(n,28)/28` for `1≤n≤34`, with `θ₀=0`. The six Δ contacts retain `θ=2π`. This is the fixed 010v source station cadence; the separate `2π/√5` Dirac projector period and `π/2` D₄ clock are not silently substituted.
- `R₈(θₙ)` rotates both source vectors through the four selected real two-planes of integer frequencies `1,2,3,4`. `Pℓ(mₙ∧qₙ)` and all **28 signed edge values** are re-evaluated at the same admitted contact. Each seven-band weight is the sum of its four squared signed edges.
- Lagrange's identity remains `⟨mₙ,qₙ⟩²+Σ_{ℓ=0}^6‖Pℓ(mₙ∧qₙ)‖²=1`. The separate scalar overlap office is never mistaken for the green `ℓ=0` band.
- Pixel synthesis is a declared deterministic projection of the 28 site reads and current contact angle, mirror, Higgs amplitude, and display lens. The arbitrary `requestAnimationFrame` phase and the non-periodic `(1.3×θ)` visual harmonic were removed. **No contact → no phase/pixel movement.** Lens and source changes remain separately receipted configuration changes.
- The seven color basis vectors are fixed display sRGB values. They are not a derivation of SU(3) color-charge transport or a physical wavelength calibration; the real v0.5.9 SU(3) gauge engine retains its own source and reader.

### Source-to-Π adapter

Select the first two real coordinates `u=(m₀[0],m₀[1])` from the eight-coordinate packet, with transverse amplitude `a=v/√2`. Define, in the *fixed* coframe `Π=I₄`,

```
x₀=(φ,1,a u₁,a u₂),   t₀=(0,0,a u₂,−a u₁),
xₙ=U₄(θₙ)x₀,           tₙ=U₄(θₙ)t₀.
```

This explicitly declared **selected first-plane intertwiner** satisfies `P₁₂R₈(θ)=U₂(θ)P₁₂`. The first block `(φ,1)` is null for the source metric `G=[Q,Ω]`; the projected two-plane lies in the positive transverse part of `G⊕I₂`. Thus

```
g(xₙ,xₙ) = (v²/2) (u₁²+u₂²),
f(xₙ,tₙ) = +(v²/2) (u₁²+u₂²)  [inside],
f(xₙ,tₙ) = −(v²/2) (u₁²+u₂²)  [outside].
```

The source changes this magnitude; the selected phase preserves it; the mirror reverses the oriented two-form. A formerly fixed `0.50000` sample can now vary with source content without discarding metric invariance. This is **one stated finite preparation**, not a general identification of an eight-component source with a Dirac four-spinor and not an Einstein–Maxwell/Higgs dynamical solution.

### Receipt

Every admitted `n→n+1` appends the inherited station word and source address, phase (`thetaMultiplePi`), seven recomputed weights, spectral moment, prepared metric and two-form reads, first-plane norm, the intertwiner residual and an eight-hex-digit `stateChecksumFNV32`. That checksum records a reproducible finite state at a stated precision; it is **not cryptographic authentication**.

A held first frame is valid as a *prepared read* at `n=0`, with no turn receipt. Pressing Run advances the actual machine every 550 ms, one receipt per step. Pausing or simply leaving the page open cannot mutate source-defined pixels. A source, mirror, lens, or semantic-office change has its own append-only configuration record.

### Status and source boundaries

`010aa` inherits 46 root, 109 aperture, 2,024 lattice, 28 camera and 105 RGB source tests. An additional 325 finite tests check contact/phase/checksum and prepared-coframe laws. Desktop, mobile and sandboxed iframe browser tests passed. The 010v Lean proof-form still lacks a claimed kernel replay; the real `C∞` Einstein–Maxwell SmoothCompletion seven premises/six brackets remain separately owned. Neither a source-to-full-Dirac intertwiner nor an actual SU(3)-to-screen pixel gauge transport is asserted by this candidate.

Production and the current homepage retain their state. The repository candidate preserves v0.6.3 and all earlier Clear Onyx/ CMMM sources.
