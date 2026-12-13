# Complete finite eight-address replay

The frozen IMS verifiers and the returned CMMM kernels were executed locally. The original sources remain unchanged. The companion JSON retains every matrix entry and every oriented pair output.

| Executed code | Result | Arithmetic / coverage |
|---|---:|---|
| `verify_ims_k8_root_tt.py` | 24 / 24 | Exact SymPy root, K8, TT/contact and refinement checks |
| `verify_ims_d4_hodge_theta_v018.py` | 28 / 28 | Exact SymPy Hodge, selected color adapter and cyclic-map checks |
| `color_bridge_check.py` | 84 / 84 | Exact sections plus explicitly marked float64 family scans |
| `cmmm_core_010w.js`: `runChecks()` | 46 / 46 | JS combinatorics and tolerance-based matrix/trigonometric checks |
| `cmmm_core_010w.js`: `checkSource(source)` | PASS | Metadata validation of the 34-contact relay |
| `aperture_core.js`: `preflight()` | 109 / 109 | JS sampled aperture checks; includes one aggregate predecessor assertion |

The standalone returned JS files have the same SHA-256 digests as their corresponding raw embedded HTML script bodies. `source-010v.json` and both extracted script modules are retained under `returned-sources/extracted/`.

## Fixed address register and operator offices

IMS §9 / (MC.6) uses the real regular D4 carrier A8, with ordered basis e0,…,e7. Its source-selected group-word order is:

| Address | D4 flag word | Antipode | Scanner label |
|---|---|---|---|
| e0 | I | e7 | 0 |
| e1 | H | e6 | 1 |
| e2 | S | e5 | 2 |
| e3 | HS | e4 | 3 |
| e4 | SH | e3 | 4 |
| e5 | HSH | e2 | 5 |
| e6 | SHS | e1 | 6 |
| e7 | HSHS | e0 | ∞ |

The operators on this carrier are `d0: R8 → R28`, `d1: R28 → R56`, the selected orthogonal `T0: A8 → su(3)`, and `BD = T0ᵀ B (Λ²T0): Λ²A8 → A8`. The metric identification of covariant seams with Λ²A8 is declared in IMS (13.2ab). These functions have their complete source-fixed matrices in the JSON.

The finite IMS code binds indices to square flags and color basis vectors. A semantic eight-office index binding requires its owning source. The CMMM seven-band rainbow and seven semantic cue offices are retained in their separate source registries; CMMM v1.1 §SmoothCompletion explicitly preserves both codebooks. Its recognition address is πoff, its turning operator is U(θ), and its four-dimensional coframe is Π.

## Binary sign base

IMS §2.1 / (1.4) fixes the lepton Yukawa factor signs. With source-fixed row order (spatial turn, weak center), column order (L̄L,eR), and minus→1 / plus→0, A = [[1,1],[1,0]]. The shared-sign count is AAᵀ = [[2,1],[1,1]], with AAᵀ−I=A. The sign graph eR—s—L̄L—w has exactly two automorphisms under exhaustive enumeration of its 24 permutations: identity and reversal. Reversal is its unique side-exchanging automorphism under the fixed bipartition. This reproduces the stated degree identification QY=A.

The Higgs sign mark PH,sign=diag(0,1) gives [Q,PH,sign]=Ω, then [Q,Ω]=G. As an additional diagnostic, Q modulo 2 has order three and permutes the three nonzero vectors of F2²; GL(2,F2) has six matrices. These binary calculations retain the source sign-incidence office. The full real eight-address register and the rank-two alternating read retain their declared carrier dimensions.

## Complete cochain and selected color computation

The ordered edges are every (i,j) with 0≤i<j≤7; triangles are every (i,j,k) with i<j<k. Every edge occurs once in the 28-row register, and every triangle once in the 56-row register.

- d0[i,j] reads sj−si: its row has −1 at i and +1 at j.
- d1[i,j,k] reads uij+ujk−uik: its row has +1 on ij and jk, −1 on ik.
- The full computation gives d1d0=0, d0d0ᵀ+d1ᵀd1=8I28, rank d0=7, rank d1=21 and spec(d1ᵀd1)={0×7,8×21}.
- The native bracket B has rank 8, kernel dimension 20, and BBᵀ=3I8/2. Its three zero native-basis pair columns are (0,7), (1,7), (2,7).
- Direct exterior-square multiplication using the displayed MC.6 adapter agrees entry-for-entry with the independent source-matched BD matrix. Every one of its 28 pair columns is nonzero.
- BD Pgrad BDᵀ=3(I−J)/8 and BD Pcurv BDᵀ=9I/8+3J/8. The curvature-output eigenvalues are 3/2 (four) and 3/4 (four), its output rank is 8, and its curvature-restricted kernel dimension is 13.

The complete d0 (28×8), d1 (56×28), T0 (8×8), Λ²T0 (28×28), B and BD (8×28), both Hodge projectors, every D4 multiplication entry and source hash are retained in `k8_computation_extract.json`.

For the table, a=√2/8, b=(√6−√2)/16, c=(√6+√2)/16, d=(√6+5√2)/16. Each BD tuple is in the ordered e0,…,e7 output basis. Each signed triangle entry records the complete nonzero column of d1 for that pair. A scanner band contains four edges.

| Pair | Band | Complete d1 column | Native B output | Selected BD output |
|---|---:|---|---|---|
| 01 | 4 | +012 +013 +014 +015 +016 +017 | (1)e2 | (0, 0, d, −d, b, −b, −a, a) |
| 02 | 1 | −012 +023 +024 +025 +026 +027 | (-1)e1 | (0, −d, 0, −b, d, a, b, −a) |
| 03 | 5 | −013 −023 +034 +035 +036 +037 | (1/2)e6 | (0, d, b, 0, 2b, b, c, 2b) |
| 04 | 2 | −014 −024 −034 +045 +046 +047 | (-1/2)e5 | (0, −b, −d, −2b, 0, −c, −b, −2b) |
| 05 | 6 | −015 −025 −035 −045 +056 +057 | (1/2)e4 | (0, b, −a, −b, c, 0, −c, a) |
| 06 | 3 | −016 −026 −036 −046 −056 +067 | (-1/2)e3 | (0, a, −b, −c, b, c, 0, −a) |
| 07 | 0 | −017 −027 −037 −047 −057 −067 | 0 | (0, −a, a, −2b, 2b, −a, a, 0) |
| 12 | 5 | +012 +123 +124 +125 +126 +127 | (1)e0 | (d, 0, 0, b, b, 2b, 2b, c) |
| 13 | 2 | +013 −123 +134 +135 +136 +137 | (1/2)e5 | (−d, 0, −b, 0, a, d, −a, b) |
| 14 | 6 | +014 −124 −134 +145 +146 +147 | (1/2)e6 | (b, 0, −b, −a, 0, c, a, −c) |
| 15 | 3 | +015 −125 −135 −145 +156 +157 | (-1/2)e3 | (−b, 0, −2b, −d, −c, 0, −2b, −b) |
| 16 | 0 | +016 −126 −136 −146 −156 +167 | (-1/2)e4 | (−a, 0, −2b, a, −a, 2b, 0, a) |
| 17 | 1 | +017 −127 −137 −147 −157 −167 | 0 | (a, 0, −c, −b, c, b, −a, 0) |
| 23 | 6 | +023 +123 +234 +235 +236 +237 | (1/2)e4 | (−b, b, 0, 0, a, −a, −c, c) |
| 24 | 3 | +024 +124 −234 +245 +246 +247 | (-1/2)e3 | (d, b, 0, −a, 0, a, −d, −b) |
| 25 | 0 | +025 +125 −235 −245 +256 +257 | (-1/2)e6 | (a, 2b, 0, a, −a, 0, −2b, −a) |
| 26 | 4 | +026 +126 −236 −246 −256 +267 | (1/2)e5 | (b, 2b, 0, c, d, 2b, 0, b) |
| 27 | 2 | +027 +127 −237 −247 −257 −267 | 0 | (−a, c, 0, −c, b, a, −b, 0) |
| 34 | 0 | +034 +134 +234 +345 +346 +347 | (1/2)e2 + (sqrt(3)/2)e7 | (2b, a, a, 0, 0, −a, −a, −2b) |
| 35 | 4 | +035 +135 +235 −345 +356 +357 | (1/2)e1 | (b, d, −a, 0, a, 0, −b, −d) |
| 36 | 1 | +036 +136 +236 −346 −356 +367 | (1/2)e0 | (c, −a, −c, 0, a, b, 0, −b) |
| 37 | 3 | +037 +137 +237 −347 −357 −367 | (-sqrt(3)/2)e4 | (2b, b, c, 0, 2b, d, b, 0) |
| 45 | 1 | +045 +145 +245 +345 +456 +457 | (-1/2)e0 | (−c, c, a, −a, 0, 0, −b, b) |
| 46 | 5 | +046 +146 +246 +346 −456 +467 | (1/2)e1 | (−b, a, −d, −a, 0, b, 0, d) |
| 47 | 4 | +047 +147 +247 +347 −457 −467 | (sqrt(3)/2)e3 | (−2b, −c, −b, −2b, 0, −b, −d, 0) |
| 56 | 2 | +056 +156 +256 +356 +456 +567 | (-1/2)e2 + (sqrt(3)/2)e7 | (−c, −2b, −2b, −b, −b, 0, 0, −d) |
| 57 | 5 | +057 +157 +257 +357 +457 −567 | (-sqrt(3)/2)e6 | (a, −b, −a, −d, b, 0, d, 0) |
| 67 | 6 | +067 +167 +267 +367 +467 +567 | (sqrt(3)/2)e5 | (−a, a, b, −b, d, −d, 0, 0) |

## Exact uniqueness domains retained

| Constraint / search domain | Executed result |
|---|---|
| Ordered four-vertex Yukawa sign graph, side-exchanging automorphisms | Exactly one: full reversal |
| K=aH+bS, [H,K]=2C1 and tr(K²)=2 | Unique (a,b)=(0,1) in this fixed span and orientation |
| Cyclic homomorphism C18→C548, generator coefficient k∈{0,…,547} | Exactly k=0,274; the nonzero map is unique |
| All pairs / triangles after eight ordered addresses and orientation are fixed | Complete incidence maps: 28 edges and 56 triangles |
| Equivariant orthogonal color adapter | Selected exact MC.6 witness; source family (Z/2)^4×O(2), one continuous parameter and 32 connected components |
| One first-column sign mutation of T0 | Rejected by the central intertwining test |
| CMMM current kernel | Fixed coframe, seven-band cover, sampled phase/mirror/Higgs/aperture checks; no uniqueness scan over coframes or semantic adapters |

The source-matched color checker preserves numerical scope: E4 samples 32 components × four angles; H1/H2 use a 720-angle grid with the stated Lipschitz-bound model; H3/H4 sample 32 components × 18 angles. The replay log retains their float64 residuals and bounds.

IMS (13.2ab–ad) is the exact finite Form–Fit–Function certificate for the selected adapter. The physical continuum obligations remain owned by YM-GAP-01 / REF-YM, including continuum construction, uniform refinement control and the specified observable-sector overlap. Every source-specific operator retains that scope.

## Source pins

| Source | SHA-256 |
|---|---|
| `work\ims-v021\frozen-packet\VERIFICATION\verification\verify_ims_k8_root_tt.py` | `ae934550b24c91987c7f27924275132fed3cd5583721995cfe5e426121da0cb9` |
| `work\ims-v021\frozen-packet\VERIFICATION\verification\verify_ims_d4_hodge_theta_v018.py` | `cedefb10ec0b2d61b2c5af2e76a13d415304e5c52bbd77f0b45e1e9432046ec5` |
| `work\ims-v021\frozen-packet\VERIFICATION\verification\color_source_matched\color_bridge_check.py` | `26fb25d13cb4f5186bc0dd489fdc216cae4023a96b8224976570b46f2e5691fa` |
| `work\ims-v021\frozen-packet\PAPER\Infinity_Mirror_Stick_Standalone_Master_v0_20.md` | `acaa9076ecf5c8640ecd581e208754a7fcf1bcb97bd29a3452db7fceb6c168a0` |
| `work\operator-map\returned-sources\cmmm_core_010w.js` | `28bf14f82a7a2bf1c8395baaa5325d8445efafc380fbb28806494adb11443d28` |
| `work\operator-map\returned-sources\aperture_core.js` | `b614ff72cbe1b464d4effca7eec2186c4f88ddacaadd6f67b003f7d8e18b83ee` |
| `work\operator-map\returned-sources\clear-onyx-cmmm-exponential-aperture-v0.8.0.html` | `9153da65e44942365f293e93164a6f0dd99399c47319cd37234614f03537a4eb` |
| `work\operator-map\returned-sources\Color_Meaning_Memory_Motion_SmoothCompletion_v1_1.tex` | `5841bf6f1f890c7b2d85e600543004b4d668097b7529b5a81ed47765a5c188fb` |

Diagnostic replay files: `results/k8-root-tt-fresh.log`, `results/d4-hodge-theta-fresh.log`, `results/source-matched-color-fresh.log`, `results/cmmm-fresh.json`.
