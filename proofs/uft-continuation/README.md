# UFT algebraic continuation — 7 December 2026

Additive formalization against archive commit `6fc926c3583b237de4f8b2c2b8051c5f79e9619a`.
Lean 4.33.0; Mathlib `db584cd6d46c92f209a44c0f1c829460d327499d`.
The inherited proof files, published UFT R7 edition, and public website are unchanged by this branch.

## Formalized statements

| File | Exact scope |
|---|---|
| `Root.lean` | Q polynomial, quarter-turn, G and D identities, determinant formula, general minimum bound, inverse and recovery identities; direct bindings to inherited G2/C2 entries. |
| `Yukawa.lean` | Declared central signs, full-factor invariance, incidence Q, Higgs projector commutator, exactly two path automorphisms and unique degree-matched identification. |
| `Minimum.lean`, `Infinite.lean` | Exhaustive eight-minimum classification over determinant-minus-one infinite-order integer matrices, including infinite order of every listed matrix, proved through Fibonacci growth and sign transport. |
| `Xi.lean` | Same Xi on all eight roots with trace-centered D_A; characteristic polynomial t²(t−10)(t+10); active plane, kernel plane, complementary decomposition, conjugation and integer centered reflection. |
| `XiEmbedding.lean` | Real comparison tensor bound to the integer tensor, exact EᵀXiE=G embedding, orthogonal basis-change invariance, real centered reflection. |
| `Reader.lean` | Actual complex matrix multiplication for the evolved right projector under the stated normalization; even populations, odd coherence, trace-one and diagonal projector identity; no recovery of two distinct lifted states from their common population read. |
| `Record.lean` | Append-only occurrence addresses, strict growth and injectivity even with repeated payloads; general read-fiber obstruction; finite-list push-forward preserves ensemble count. |
| `Coframe.lean` | R7 4x4 reference, determinant −5(det Pi)², alternating electromagnetic pullback, zero Pfaffian, metric composition/patching, and fixed-amplitude trace contraction with an explicit inverse-frame witness. |
| `Manifest.lean`, `Audit.lean` | Composition of the algebraic results actually proved; complete new-theorem axiom inventory. |

The reader's real coefficients k,c,u satisfy the displayed normalization where it is needed. The code does not silently assume the analytic exponential identity, ensemble selection, an instrument or a state update. The occurrence-record result is a separate theorem.

The electromagnetic invariant is represented as `-trace((gInv*F)*(gInv*F))/2`. The trace-contraction result proves this quantity equals chi² for the supplied inverse-frame witness. The component-index identification with `(1/2) F_mu_nu F^mu_nu` is not silently substituted for a further theorem.

## Remaining proof obligations

1. Full converse of the coframe image theorem: obtain the adapted Lorentzian frame from simplicity and the positive invariant; formalize smooth local choice and the common stabilizer classification.
2. Identify the complete R7 four-dimensional coframe construction with a specified subconstruction of the inherited eight-dimensional Suture carrier. The common G/C block entries are already bound exactly. Full coframe images and actions have not been equated by this continuation.
3. The complete four-component orientation/Pin and companion-vacuum-line package; T0 remains declared input.
4. Analytic identification of the displayed evolution with the matrix exponential, general measure push-forward, and any physical instrument/update/record realization.
5. Smooth Einstein–Maxwell construction instantiating the seven `SmoothCompletion` premises inside Lean, and the displayed coupled Einstein–Maxwell–Dirac solution.
6. Root-to-zeta zero data (R-04) and instrument construction (INST-01) retain their recorded open scopes.

These are absent proofs, not new axioms or placeholder theorems. The finite composition manifest does not certify these obligations.

## Reproduce

With the pinned Lean binary and a checkout of the pinned Mathlib commit with its cache restored:

```bash
python3 scripts/uft_chain/compile.py --lean-bin /path/to/lean --mathlib-root /path/to/mathlib4 --replay
python3 scripts/uft_chain/controls.py --lean-bin /path/to/lean --mathlib-root /path/to/mathlib4
```

The compiler checks the toolchain and Mathlib revision, compiles the two byte-preserved inherited modules and all new modules, generates and checks an axiom report for every new theorem, rejects unexpected axioms, and optionally replays the entire audit import closure in a fresh Lean kernel environment. The standard checker skips unsafe/partial implementation declarations; theorem-axiom auditing is a separate gate. Both gates must pass.

Receipts in `verification/uft-chain/` retain the completed observed runs. They certify the listed theorem statements and their hypotheses, not an empirical theory or an unprovided carrier.
