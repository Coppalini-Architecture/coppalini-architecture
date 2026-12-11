# 010ad · Retinal-hemisphere exact-read audit

## Difference from 010ac

1. Replaced Cartesian `getGrid()` positions with a viewport-keyed upper-S² normal field and cached surface/limb read. Boundary `u²+v²=1` is the orthographic sphere's equator. Rendering evaluates only pixels with `u²+v²≤1`; there is no separate `ctx.clip()` over a flat field.
2. One declared vertex arrangement places eight addresses of P¹(F₇) on S², reoriented by the existing receipted `θ`. Each of the 28 original `K.match(ell)[slot]` edges is carried to its **shortest great-circle path**. Screen-space coordinates do not replace source vectors.
3. RGB field reads the signed K₈ weights and live overlap through intra-band complex display amplitudes; source `〈m,q〉²+Σ₇||Pℓ(m∧q)||²=1` is unchanged. Six Δ gains remain display-side, with projector weights frozen from 28 through 34.
4. Replaced the arbitrary text input box with six selected, named UTF-8 seeds. `sourcePacket()` remains unmodified; the selection event injects the string through the existing source receipt path. The numeric operators represented by those labels remain distinct.

## Regression evidence

All six previous Node suites pass without source edits. New `test_core_010ad.cjs` passes **22,689** checks, including unit normals, 8 unique vertices, 28 geodesic endpoints/units, 28 source-edge amplitudes, mirror moments, source/phase variation, deterministic pixels, 2π return, six distinct Δ reads, and retained 34 contacts. Chromium `test_browser_010ad.py` passes at desktop and mobile sizes and in the sandboxed laboratory iframe; it checks source option changes, first contact, held-frame identity, inside/outside signs, 28 return, six Δ, export.

Local performance comparison (same Linux Node 22 runner and 1320×550 chart, seven warmed samples): baseline 010ac **44.2ms**, candidate 010ad **29.0ms** average. No hardware-independent performance theorem is inferred.

## Exact typing

The mathematical 28-edge/7-band partition and the Lorentzian coframe/mirror remain source-owned. **S² is a three-coordinate screen chart, not a physical identification of the source Hilbert-space phase or a solution of the classical field dynamics.** Vertex latitude, coloring, limb shading, geodesic overlay, and screen interference are declared render policies. `SU(3)` in the selector is a named UTF-8 packet; native gauge transport remains the separate v0.5.9 lab model. 

Source signs and carrier types remain: 23 Jump, 24 Glue, 34 Drift; `U(π)=-I` on its named 2-plane; Δ contacts maintain `θ=2π`; fixed `Π=I₄`, `g` mirror-even, `f` mirror-odd. The seven classical `C∞` SmoothCompletion premises and six Poisson brackets and pending Lean 010v kernel replay are retained in their native jurisdictions.
