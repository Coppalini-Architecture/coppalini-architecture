# Clear Onyx — CMMM SmoothCompletion 010y · v0.6.2

**Coppalini Architecture · Anthony V. Coppa · 11 December 2026**

Source-preserving first-person axial puncture refinement of the finite **010x / v0.6.1** Clear Onyx signal-frame prototype. It keeps the 010x fixed coframe, source reader, integer root, signed mirror, neutral Higgs *adapter*, 34-contact state machine, and source-owned SmoothCompletion boundaries. The display frame is rotated into a depth-directed camera with a 28-address π-lattice; the former lateral view remains under the **Flat** button.

## Open / run

Open `clear-onyx-cmmm-axial-puncture-v0.6.2.html` in a browser. It is offline and self-contained. Enter a nonempty UTF-8 signal, **Inject signal**, and use **⊥ Axial** or **— Flat**. The phase processor has Run/Pause, +1 contact, Complete 28, Complete 34, and Reset. The two mirror sides, selected neutral vacuum scale, and **Display lens / post-π** are visible controls. **Export receipt** writes JSON with the full source machine record plus the current 28-site read and projection configuration.

```
python3 build.py
node test_core.cjs
node test_core_010y.cjs
python3 test_browser_010y.py
python3 verify_packet.py
```

Chromium is required for browser tests. No external runtime dependency is required to view the standalone HTML.

## Kernel and projection roles

**π** is one author-registered bitwise recognition operator, represented at each logical site. The lattice is the address set `Z7 × Z4` (seven K8 perfect matchings and four sorted edge slots each), not 28 independent original centers. The physical pixel array rasterizes these logical sites and interpolation changes only their display presentation. `Math.PI` is a real numerical constant used to evaluate the phase angle; it is typed separately from the author-registered π office.

**Π = I₄** is the fixed coframe at the inside/outside puncture; it is neither a pixel grid nor the skew operator. The skew data are `Ω`, `C₁=-Ω`, and the oriented transverse two-form `f`. The coframe reads `g=Πᵀ(G⊕I₂)Π` and `f=Πᵀ(0₂⊕C₁)Π`, where `G=[Q,Ω]` and `G²=5I`. The original finite mirror `M=H⊕H` satisfies `MᵀgM=g`, `MᵀfM=−f`, `MU₄(θ)M=U₄(−θ)` within its declared carrier.

**Signal:** the 010x UTF-8 input reader supplies normalized `m,q ∈ R⁸`, rotated through the existing `rotate8`. For the `j`th sorted edge `{a,b}` of matching `M_ell`, the new lattice module computes the actual oriented coefficient

```
d[ell,j] = m[a]*q[b] − m[b]*q[a]
weight[ell,j] = d[ell,j]^2
```

The seven old band weights are recovered by `sum_j weight[ell,j]`. The full retained identity is `<m,q>²+Σ_ell,j d[ell,j]²=1`, within floating-point tolerance. Under the exact vertex mirror `μ(∞)=∞, μ(a)=−a (mod 7)`, the logical site maps `(ell,j)→(−ell,j)`, and its **signed coefficient** receives the orientation induced by sorting the mirrored endpoints. The squared weight remains equal. This is checked for every site, for five phases, over four UTF-8 sources.

**Camera:** `axial_projection.js` receives only each site's phase, slot, and coordinates, with an explicit virtual camera and depth. `project(X,Y,Z)=(cx+fX/Z,cy−fY/Z)` is a perspective display adapter with positive `Z`, independent of Lorentzian spacetime coordinates. The lens slider modifies `f` after site evaluation. No pixel or camera state feeds backward into the K8 projector or the coframe field read. `axial_renderer.js` draws source-driven filaments, axial depth rings, 28 finite site markers, and the virtual receiving-plane reference. **Flat** still draws the former scope for direct comparison.

**Higgs:** `H0=(0,v/√2)` with `Q_em H0=0` and the declared transverse sample amplitude `a=v/√2` remain exactly those of 010x. They are display-carried finite reads, not a numerical dynamical electroweak field solution.

**Phase:** `U(θ)` remains the silence clock. The first 28 contacts close phase at `2π`; contacts 29–34 carry the six further Δ reads and end at **34 · Drift**. **23 · Jump** and **24 · Glue** are unchanged. `28+6Δ=Φ²` is the declared canonical structural form; the exact finite count theorem is `28+6=34`, separately typed from scalar `φ²`. The prior root/spectral source retains its own proof authorities.

## Source structure

- `cmmm_core_010w.js`, `aperture_core.js`, and `source_010v_receipt.json`: unchanged 010x source carriers.
- `pi_site_lattice.js`: exact 7×4 edge addresses, signed comparisons, mirror orientation, Lagrange checks.
- `axial_projection.js`: pure camera-space coordinates, perspective projection and geometry tests.
- `axial_renderer.js`: source-driven 28-path frame and virtual iris; display only.
- `aperture_app.js`: unchanged 010x state machine commands with Axial/Flat and lens adapters and retained display-camera receipts.
- `template.html` + `build.py`: deterministic, self-contained HTML construction.
- `test_core_010y.cjs`, `test_browser_010y.py`: finite, UI, mobile, canvas-difference, contact, export, sandbox checks.

## Test result / boundary

- Root predecessor **46/46**, 010x signal checks **109/109**, π-site mirror/identity **2024/2024**, camera **28/28**, eight source-relay checks **PASS**.
- Chromium desktop and mobile pass axial/flat display, source changes, lens, inside/outside, 28/34 return, Run/Pause, and JSON export.
- The sandboxed Gauge & Matter Laboratory `iframe srcdoc` version passes controls and download.
- Original 010x source fields and analytic contracts remain untouched. The classical real-smooth Einstein–Maxwell `SmoothCompletion` has seven premises and six brackets in its native source, and 010v Lean kernel replay remains separately pending. This is a finite registered-signal instrument; its camera, lattice, and colors are explicit mathematical *renderings*, not measured QFT or gravitational field dynamics.

**Release status:** development candidate. Production branch `site-r57`, primary homepage, original Gauge & Matter Laboratory v0.5.9, and all prior 010v–010x versions remain unchanged.
