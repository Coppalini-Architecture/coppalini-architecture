# Clear Onyx — CMMM Signal Frame Aperture · 010x / v0.6.1

**Coppalini Architecture · Anthony V. Coppa · 11 December 2026**

A source-preserving upgrade of the `010w` gauge-and-matter CMMM clock reader into the laboratory's **signal-frame aperture**. The old v0.6.0 standalone and integrated reader remain available. The v0.6.1 study is an experimental browser instrument, intended to be evaluated before public homepage copy or the current production selector is retuned.

## Open and run

Open `clear-onyx-cmmm-signal-aperture-v0.6.1.html` locally. It is a self-contained offline HTML document. Enter any nonempty UTF-8 source (maximum 384 encoded bytes), press **Inject signal**, choose the declared *Meaning* office, and run the signal via the **U(θ)** processor clock. You can advance one contact, complete 28, complete 34, compare the two sides of the coframe puncture, vary the Higgs vacuum scale, and export the ordered receipt. The complete implementation is reproducible with:

```bash
node test_core.cjs
python3 test_browser.py
python3 test_embedded.py
```

`build.py` composes the standalone page from `template.html`, `cmmm_core_010w.js`, `aperture_core.js`, `aperture_app.js`, and the unchanged `source_010v_receipt.json`.

## Exact dynamic ownership

- **π** is the fixed recognition address in this author's declared formal namespace. The browser uses the real `Math.PI` for phase evaluation; the code retains these distinct types.
- **Silence** is the actual real planar turning `U(θ)`, with `C₁²=−I`, `U(π)=−I`, and `U(2π)=I`. The 28-clock phase completes once; six Δ contacts keep the phase returned and extend the occurrence ledger through **34 · Drift**. Addresses **23 · Jump** and **24 · Glue** remain untouched.
- **Π** is the *fixed* coframe `I₄` at the inside/outside puncture, with `η̂=G⊕I₂` and `Ĉ=0₂⊕C₁`. `G=[Q,Ω]`, `G²=5I`; the mirror `M=H⊕H` obeys `MᵀgM=g`, `MᵀfM=−f`, `M U₄(θ) M = U₄(−θ)`.
- **Higgs**: `ℋ₀=(0,v/√2)` is a selected electroweak vacuum, `Qemℋ₀=0`. The displayed transverse sample signal uses a *declared adapter* `a=v/√2`, `x=U₄(θ)(φ,1,a,0)`, `t=U₄(θ)(0,0,0,−a)`. The resulting exact finite read is `g(x,x)=a²`, `f(x,t)=+a²` inside and `−a²` after the full mirror, with the root null contribution retained. These are calculations in the chosen coframe, not simulated Standard Model dynamics.
- **Source-to-rainbow**: Every UTF-8 byte enters two declared eight-real-coordinate Fourier source readers `m₀,q₀`, each normalized to unit length. The four pair rotations have integer frequencies `1,2,3,4`, so the 8D phase transform returns exactly after `2π`. The seven disjoint K₈ matchings project `m∧q` into weights `‖Pℓ(m∧q)‖²`. The visible threads' strengths come from these weights, the selected transverse amplitude, and the current phase. The exact relation is `〈m,q〉²+Σℓ‖Pℓ(m∧q)‖²=1`.
- **Mirror spectrum**: `μ(∞)=∞`, `μ(a)=−a mod 7`. It exchanges the seven signed bands `ν↦−ν` and reverses the signed rainbow moment while preserving each band's transported weight and the total norm. CMMM's earlier semantic cue palette is a different, retained codebook. The Meaning office is chosen by the reader, never inferred from a person's text.
- **Memory**: Source change, selected office change, Higgs/mirror configuration, and each of the 34 wheel contacts retain append-only session receipts. Output is JSON via **Export receipt**. The source hash is FNV-1a 32-bit for reproducible addressing only (not a security digest).

The graphical scope is a **projection of exactly these finite variables**. It is not an independent spectrometer, numerical Einstein–Maxwell or electroweak field solver, nor a measured 3D spacetime. The seven classical SmoothCompletion premises and six Poisson brackets remain attached as source-owned analytic contracts; Lean 010v has no verified kernel replay here.

## Structural result

The finite *count* is `28+6=34`. `28+6Δ=Φ²` remains the canonical author-typed SmoothCompletion closure in its own namespace, distinct from scalar arithmetic involving `φ=(1+√5)/2`. The readout projects the 28-step wheel into a 7×4 band registry and carries the final six spectral station addresses. The selected station's channel receives focus during the six Δ contacts, with no fabricated change to its weight.

## Verification / scope

- The new independent `aperture_core.js` self-test: **109/109 finite checks PASS**, including root predecessor **46/46**.
- Original source-relay checks: **8/8 PASS** for 28/34, Jump/Glue/Drift, band positions, and seven/six analytic record counts.
- Node execution tests cover UTF-8, exact spectral mirror pairing, unit norm, Higgs coframe, signal updates, and 34 retained contacts.
- Chromium browser integration tests cover desktop/mobile screens, source injection, Meaning selection, phase loop, outside sign, v=0, and JSON export.
- A separate sandboxed `iframe srcdoc` test exercises embedding in the existing Gauge & Matter Laboratory study interface.

**Release boundary:** a development branch and a versioned Library source packet are the intended recipients. The existing v0.5.9 production laboratory, all prior versions and the homepage retain their state.
