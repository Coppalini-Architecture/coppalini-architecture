# The 28 relations — exact comparison closure

Computed 12 December 2026. Fixed offices: **Gravity · Light · Memory · Motion · Color · Meaning · Recognition · Lift**.

## One generating two-form

For retained unit reference \(m\in\mathbb R^8\), compared unit record \(r\in\mathbb R^8\), and \(a=m^{\mathsf T}r\), define

\[P=\begin{pmatrix}m^{\mathsf T}\\r^{\mathsf T}\end{pmatrix},\qquad \Omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad \boxed{D=P^{\mathsf T}\Omega P=mr^{\mathsf T}-rm^{\mathsf T}}.\]

The 28 pair reads are exactly \(D_{ij}=m_i r_j-m_j r_i\), \(i<j\). With the declared Euclidean comparison metric, the read \(P:\mathbb R^8\to\mathbb R^2\), \(x\mapsto(m^{\mathsf T}x,r^{\mathsf T}x)\), pulls the single alternating root form Ω back to the full signed comparison matrix. All entries belong to this same comparison.

\[\boxed{r=a m+D^{\mathsf T}m},\qquad \boxed{a^2+\sum_{i<j}D_{ij}^2=1}.\]

The first identity gives a unique compared record for the retained reference, scalar read and signed pair reads. The second fixes the common norm. This is the precise uniqueness computed here.

The pair entries satisfy all 70 four-index Plücker relations:

\[D_{ij}D_{kl}-D_{ik}D_{jl}+D_{il}D_{jk}=0\quad(i<j<k<l).\]

They therefore carry a decomposable alternating two-form. The 28 addresses share one relational carrier and its consistency equations.

## Seven bands; every pair once

The retained index convention is \(\infty\mapsto\mathrm{Gravity}\), \((0,\ldots,6)\mapsto(\mathrm{Light},\mathrm{Memory},\mathrm{Motion},\mathrm{Color},\mathrm{Meaning},\mathrm{Recognition},\mathrm{Lift})\). Band indices organize incidence; they impose no temporal order.

| Band | Pair 1 | Pair 2 | Pair 3 | Pair 4 |
| --- | --- | --- | --- | --- |
| 0 | Gravity · Light | Memory · Lift | Motion · Recognition | Color · Meaning |
| 1 | Gravity · Memory | Light · Motion | Color · Lift | Meaning · Recognition |
| 2 | Gravity · Motion | Memory · Color | Light · Meaning | Recognition · Lift |
| 3 | Gravity · Color | Motion · Meaning | Memory · Recognition | Light · Lift |
| 4 | Gravity · Meaning | Color · Recognition | Motion · Lift | Light · Memory |
| 5 | Gravity · Recognition | Meaning · Lift | Light · Color | Memory · Motion |
| 6 | Gravity · Lift | Light · Recognition | Memory · Meaning | Motion · Color |

## All 28 computed pair reads

The exact example uses \(m=(1,2,3,4,5,6,7,8)^{\mathsf T}/\sqrt{204}\) and \(r=(8,-7,6,-5,4,-3,2,-1)^{\mathsf T}/\sqrt{204}\). Both have unit norm, \(a=0\), every pair read is nonzero, and reconstruction residual is exactly zero.

| # | Pair | Exact example value |
| --- | --- | --- |
| 1 | Gravity · Light | -23/204 |
| 2 | Gravity · Memory | -3/34 |
| 3 | Gravity · Motion | -37/204 |
| 4 | Gravity · Color | -3/17 |
| 5 | Gravity · Meaning | -1/4 |
| 6 | Gravity · Recognition | -9/34 |
| 7 | Gravity · Lift | -65/204 |
| 8 | Light · Memory | 11/68 |
| 9 | Light · Motion | 3/34 |
| 10 | Light · Color | 43/204 |
| 11 | Light · Meaning | 3/17 |
| 12 | Light · Recognition | 53/204 |
| 13 | Light · Lift | 9/34 |
| 14 | Memory · Motion | -13/68 |
| 15 | Memory · Color | -3/34 |
| 16 | Memory · Meaning | -15/68 |
| 17 | Memory · Recognition | -3/17 |
| 18 | Memory · Lift | -1/4 |
| 19 | Motion · Color | 41/204 |
| 20 | Motion · Meaning | 3/34 |
| 21 | Motion · Recognition | 43/204 |
| 22 | Motion · Lift | 3/17 |
| 23 | Color · Meaning | -13/68 |
| 24 | Color · Recognition | -3/34 |
| 25 | Color · Lift | -37/204 |
| 26 | Meaning · Recognition | 11/68 |
| 27 | Meaning · Lift | 3/34 |
| 28 | Recognition · Lift | -23/204 |

## Retained scope

The phrase “one bit” retains the minimum seam/contact reference π used in the construction. The explicit computed carrier here is one generating two-form Ω, the read P and the retained scalar/reference data. These equations state exactly what is carried and how it is recovered.

The earlier finite-address source also supplies a binary lift bit \(\ell\in\{0,1\}\) over four retained phase addresses \(p\in\{0,1,2,3\}\): \(i=4\ell+p\). This chart gives eight addresses and all 28 pairs. The lift bit, phase address and marked contact π keep their stated offices.

The eight office names retain their pinned order. Their physical readings remain attached to the source-owned metric, electromagnetic, spinor, gauge, clock and record operators. The computation establishes the common comparison geometry and its unique reconstruction at fixed reference; an office-to-carrier map supplies each particular physical read.

## The Higgs turn evaluated on its doublet

On the complete standard weak doublet, the real turn has generator \(C_{1,H}=-i\sigma_2=2T_{2,\rm std}\), with displayed matrix \(\begin{pmatrix}0&-1\\1&0\end{pmatrix}\). The fixed weak-frame adapter in v6 §5.1 gives \(C_{1,H}=2U_{\rm weak}(iH/2)U_{\rm weak}^{-1}\). This states the representation map as well as the matrix.

\[U_{\rm turn}(\theta)=e^{\theta C_{1,H}},\qquad U_{\rm turn}(\theta)\Phi_{\rm vac}=\frac{v}{\sqrt2}\begin{pmatrix}-\sin\theta\\\cos\theta\end{pmatrix}.\]

\[C_{1,H}\Phi_{\rm vac}=\frac{v}{\sqrt2}\begin{pmatrix}-1\\0\end{pmatrix},\qquad \|C_{1,H}\Phi_{\rm vac}\|^2=\frac{v^2}2>0\quad(v\ne0).\]

The turn preserves the Higgs modulus and moves the selected neutral vacuum representative into its weak orbit. The electromagnetic charged-slot action is explicitly \(U^H_\theta=\operatorname{diag}(e^{i\theta},1)\), with \(U^H_\theta\Phi_{\rm vac}=\Phi_{\rm vac}\). Both actions now have their actual generators and doublet actions stated. The source phase-coordinate intertwiner retains its own map.

This is a direct computation on the supplied Higgs doublet and its standard weak generators, with nonzero vacuum radius retained as stated input.

## Fresh native finite replays

| Existing verifier | Passed | Scope |
| --- | --- | --- |
| IMS K₈/root/TT | 24/24 | Exact finite identities. |
| IMS D₄/Hodge/Θ | 28/28 | Finite symmetry and cochain identities. |
| Source-matched color bridge | 84/84 | Exact matrix sections and separately labeled numerical family scans. |
| Returned CMMM core | 46/46 | Executable finite checks, using source float tolerances. |
| Returned aperture preflight | 109/109 | Aggregate including predecessor core checks. |

The complete finite extraction retains every oriented edge, all \(d_0,d_1\) entries, and all 28 native and selected transported color-bracket columns. Its computed ranks are \(7,21,8\); every selected transported column is nonzero. The curvature-output eigenvalues are \(3/2\) four times and \(3/4\) four times.

Exhaustive sign-path enumeration gives exactly one side-exchanging automorphism under the fixed bipartition. The color adapter retains its source-defined family and selected matrix witness. These are their stated uniqueness and existence domains. The replay totals above are reported separately because their checks overlap. Full data and source hashes: `k8_computation_extract.json`; readable replay: `k8_computation_extract.md`.

## Sources and receipt

- Exact-Read Physical Field Theory v6 §9.6.3; complete canonical TeX returned and pinned to Git blob `25db61c2ca95dac60cdf6dc7f6ec8ad4b2e93425`.
- Trust_Dynamics_Eight_Offices.md, retained 9 December 2026.
- Trust_Dynamics_Relational_Adapter.md, version 1; fixed comparison law and index convention.
- The matrix factorization through Ω and all 70 Plücker checks are explicit algebraic consequences recomputed here.

**Checks: 98 passed; 0 failed.** Symbolic identities use exact SymPy arithmetic; the example uses exact radicals and rational values.
