# Clear Onyx CMMM 010ab · Coherent Screen Aperture · v0.6.5

**Coppalini Architecture · Anthony V. Coppa · 11 December 2026 · development candidate**

Source predecessor: `010aa` (`codex/clear-onyx-cmmm-contact-locked-010aa`, commit `22e1818e12082132b7cf2176dee5f1c0ccba6bc4`). This edition replaces the *screen-space sampling* in `clear_field_renderer.js` while retaining the state machine, coframe, 28-site source reader, and 34-contact record. Previous versions remain fixed.

## Run / verify

Open `clear-onyx-cmmm-coherent-screen-v0.6.5.html` locally. To reproduce:

```sh
python3 build.py
node test_core.cjs
node test_core_010y.cjs
node test_core_010z.cjs
node test_core_010aa.cjs
node test_core_010ab.cjs
python3 test_browser_010ab.py
node generate_receipt_010ab.cjs
python3 verify_packet_010ab.py
```

## Exact input and visual adapter

A UTF-8 source supplies two normalized real vectors `m0,q0 ∈ R8`. At admitted contact `n`, `θ_n=2πmin(n,28)/28` on the first 34 contacts, and the existing four-plane `R8(θ_n)` carries the vectors. Every band `ℓ` has four edge differences `d_{ℓ,j}=m_a q_b−m_b q_a` and exact source weights `w_ℓ=Σ_j d_{ℓ,j}²`. The Lagrange identity remains

`⟨m,q⟩² + Σ_ℓ w_ℓ = 1`.

The 010ab *screen-space complex envelope* now uses all 28 signed `d_{ℓ,j}`, its projector-band weight, `⟨m,q⟩`, the signed spectral moment `Σ_ℓ ν_ℓ w_ℓ`, and the single contact-owned angle `θ_n`. Four declared display modes `j+1∈{1,2,3,4}` carry periodic phases into each band, producing a composite

`Ψ^screen_ℓ(x,y;n)=Σ_{j=0}^3 a_{ℓ,j}(x,y;n)·exp(iφ^screen_{ℓ,j}(x,y;n))`.

Its intensity `|Ψ^screen_ℓ|²` is then mixed with the declared seven-color sRGB palette in the screen-emission adapter. The harmonic screen wavevectors, response curve and virtual camera are stated **display choices**. The screen envelope is **not** a Dirac/Schrödinger wavefunction, a derivation of SU(3) color gauge transport, or a physical wavelength measurement. The equality `Σ=1` is the certified exterior-square **source** identity, never an assertion that RGB brightness sums to one.

The source-prepared first R8 plane intertwines with the fixed 4D coframe transverse rotation: `P12 R8(θ)=U2(θ) P12`. Its source-selected metric norm stays fixed under this rotation, and the mirror reverses the alternating two-form sign. This proof has a selected 2D source-plane domain; it is not an R8-to-full-Dirac-spinor identification.

## Δ selection / return

The returned screen field at contact 28 is preserved through contacts 29–34. The final six Δ contacts each retain a distinct **band-selection read and receipt**, whose mirror address maps `ℓ↔−ℓ`. The screen emitter does not invent an additional phase or change pixel values merely because a Δ office is selected. The existing bottom-panel color/receipt record identifies the selected office. `23 Jump`, `24 Glue`, and `34 Drift` remain fixed. The canonical typed label `28+6Δ=Φ²` remains the SmoothCompletion register, distinct from scalar golden-ratio arithmetic.

## Tests

- Inherited source checks: 46 root, 109 aperture, 2,024 π-site lattice, 28 camera, 105 earlier RGB, and 325 contact/coframe assertions, all passed.
- New `test_core_010ab.cjs`: 222 assertions including source-coupled signed site shifts, nonzero coherent intra-band interference cross terms, mirror-correct Δ read address, held RGB determinism, and returned source pixels at `θ=2π`.
- Desktop, mobile and sandboxed Gauge & Matter Laboratory iframe browser checks passed, including 34-contact JSON export.

**Scope:** finite screen representation; the classical real `C∞` Einstein–Maxwell SmoothCompletion six Poisson brackets stay in their analytic source jurisdiction; Lean 010v kernel replay remains pending. No change to production or homepage.
