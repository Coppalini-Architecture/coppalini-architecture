# UFT structural seams — exact readback and additive closure

Reference: Unified Field Theory v5.1, Canonical Edition R7; the published 87-theorem Lean continuation. Date: 7 December 2026.

The five-item trace combines existing results, real construction obligations, and several claims contradicted by R7. This note fixes their addresses and supplies the algebraic continuations that can be stated now. Published source bytes remain unchanged. Candidate source edits are executable through `prepare_candidate.py`; they produce a separately named working source and a unified patch.

| Seam | Existing result / new exact continuation | Remaining exit object |
|---|---|---|
| SEAM-01 / L-07a | The disconnected coframe antipode already has a local Pin lift. Its vector projection differs from that of the central spin sign. Ξ transports the root antipode to its active plane through the retained embedding. | An explicitly specified central-mark adapter and its preservation law. An identification over the unchanged Clifford/vector projection is obstructed. |
| SEAM-02 / H-05 | The original image theorem is exact. A two-amplitude reference on the same metric coframe carries rank-four fields. A nonzero null reference has its own sector. | Selection and dynamics of the added electromagnetic slots, with Maxwell closure and global hypotheses. |
| SEAM-03 / I4–I5 | Yukawa invariance and the two stated anomaly equations fix the hypercharge ratio line. The two invariant kinetic coefficients remain independent. | Coupling normalization / mixing-angle selection, if sought from additional structure. |
| SEAM-04 / COLOR-01 | All eight color generators and their brackets are already displayed. The embedded root algebra plus one complementary generator closes the full color Lie algebra. | Physical color connection, matter representation and an owner for the extension datum. |
| SEAM-05 / O-14, O-22, O-25 | R7 has a coupled massless null-wave witness. The metric-sector variation has an explicit coframe right inverse. | General source update; the outstanding root-frame stress descent and nonconstant-field packages. The witness also requires its own Lean formalization. |

## 1. The two signs: explicit Pin lift, distinct projection

Let
\[
K=(-I_2)\oplus I_2,\qquad b=\Gamma_0\Gamma_1=-S\otimes I_2,
\qquad z=-I_4.
\]
R7 Appendix D.7 already supplies the component representative \(b\) at zero boost parameter. In the Clifford convention \(\Gamma_0^2=-I\), \(\Gamma_i^2=I\),
\[
b^2=I,\quad b\Gamma_a b^{-1}=K_a{}^c\Gamma_c,
\qquad z\Gamma_a z^{-1}=\Gamma_a.
\]
Thus \(b\) lifts the root-plane antipode and \(z\) projects to the vector identity. The preimage of \(K\) is \(\{b,-b\}\); the kernel over the vector identity is \(\{I,z\}\). The elements \(b,z\) commute and generate a four-element group. The lift of \(K\) is in the time-cone-reversing component, while \(z\) belongs to \(\mathrm{Spin}^+(1,3)\).

The Euclidean path \(U_\theta\) on the root plane preserves \(G\) only at \(\theta\in\pi\mathbb Z\). Its endpoint \(-I_2\) therefore belongs to a disconnected Lorentz component; calling the path a Lorentz rotation would erase a hypothesis.

For the retained embedding \(E^T\Xi E=G\),
\[
E(-v)=-E(v),\qquad (-I_4)^T\Xi(-I_4)=\Xi.
\]
This is an exact transport of the antipode to the active plane of the comparison tensor. Here \(-I_4\) acts on the vectorized comparison carrier. The same numerical matrix acting on spinors has a different representation office. A matrix dimension and scalar sign alone do not identify those offices.

Any proposed identification that preserves the Clifford/vector projection must preserve its image. Since \(K\ne I_4\), it cannot identify \(b\) with \(z\) over that projection. An abstract isomorphism of two order-two groups can be chosen, but its additional preservation law remains L-07a. A bilinear tensor read already forgets the corresponding scalar sign; Ξ cannot restore an orientation or lift datum that the read omits. T0 continues to own the selected future cone.

**Correction to the submitted trace:** the paper has a local Pin realization. The open item is the central-mark identification. Metric-only bosonic terms are read-invariant; covariance of the spinor sector requires its jointly transformed lift. Global spinor sign leaves ordinary quadratic currents and stresses invariant, with phase-sensitive comparisons retaining their own observable definitions.

## 2. Electromagnetic image and the smallest block extension

Keep the same reference metric \(\widehat\eta=G\oplus I_2\). Define
\[
\widehat C(a,b)=(aC_1)\oplus(bC_1),\qquad
F=\Pi^T\widehat C(a,b)\Pi.
\]
The original reference is exactly \(a=0,b=\chi\). In its coframe coordinates,
\[
\frac12F_{\mu\nu}F^{\mu\nu}=b^2-\frac{a^2}{5},\qquad
F\wedge F=2ab\,\theta^0\wedge\theta^1\wedge\theta^2\wedge\theta^3,
\qquad\det\widehat C(a,b)=a^2b^2.
\]
The factor \(1/5\) is the determinant scale of the root metric block. Writing \(a=\sqrt5\,\mathcal E\), \(b=\mathcal B\) recovers the normalized invariant \(\mathcal B^2-\mathcal E^2\). Nonzero \(ab\) yields rank four and a nonzero wedge square on the same metric coframe. The coframe invariant is the reference invariant; invertible pullback preserves rank and the vanishing of the wedge square.

For a regular non-null Maxwell field, the usual adapted Lorentz frame places its electric and magnetic planes in these two blocks. The amplitudes are additional data. The displayed calculation does not select them from Ξ.

The nonzero null sector has its own reference: in an orthonormal coframe,
\[
F_N=n(e^0+e^1)\wedge e^2\quad(n\ne0),\qquad
F_N\wedge F_N=0,\quad \tfrac12(F_N)^2=0.
\]
The two-amplitude block family has zero invariants only at \(a=b=0\); the nonzero null sector therefore needs this different normal form. The zero field is a separate degenerate case. Maxwell closure \(dF=0\), the sourced equation, smooth adapted choices and bundle patching keep their differential/global hypotheses.

**Corrections to the submitted trace:** the fixed-amplitude original image is a genuine restriction; it does not describe generic or null Maxwell fields. R7 already uses independent Maxwell fields for its null witnesses. The image theorem imposes no staticity hypothesis on \(\Pi(x)\). An electromagnetic \(\theta F\wedge F\) density is zero on the original image; generic nonzero density requires the extended sector. The quantum/topological role of a theta parameter has its own action and global hypotheses.

## 3. Hypercharge: ratio closure and kinetic normalization

For the stated one-generation representations without a right-handed neutrino, write
\((q,u,d,\ell,e;h)=(Y_Q,Y_u,Y_d,Y_L,Y_e;Y_\Phi)\). The exact linear system is
\[
-q-h+u=0,\quad-q+h+d=0,\quad-\ell+h+e=0,
\quad3q+\ell=0,\quad6q-3u-3d+2\ell-e=0.
\]
Its full solution is
\[
(q,u,d,\ell,e;h)=c_Y(1,4,-2,-3,-6;3).
\]
The color and cubic anomaly coefficients vanish on this line. Higgs neutrality with \(Q_{\rm em}=T_3+Y/2\) fixes the conventional scale \(c_Y=1/3\). This is the already stated result of R7 §4.2, now also kernel-checked as `hypercharge_ratio_line` and `hypercharge_cubic_vanishes`.

The invariant kinetic form on \(\mathfrak{su}(2)\oplus\mathfrak u(1)\) still has coefficients \((a,a,a,b)\). Positivity restricts \(a,b\) to a positive cone and leaves their ratio free. Ξ's orthogonal comparison-basis invariance does not relate the two gauge ideals or identify their kinetic coefficients. The ratio \(g_1/g_2\), hence the mixing angle, retains I5.

**Correction to the submitted trace:** the hypercharges are constrained under explicit representation and invariance hypotheses. Coupling selection and hypercharge ratio derivation are distinct entries. Additional representations, such as a right-handed neutrino, require their own constraint system.

## 4. Color: one additional seed closes the algebra

Use exactly the anti-Hermitian Gell-Mann basis \(Z_1,\ldots,Z_8\) of R7 §6.2. The embedded root is \(\operatorname{span}\{Z_1,Z_2,Z_3\}\). Given the complementary seed \(Z_4\), the existing brackets yield
\[
Z_5=2[Z_3,Z_4],\quad Z_7=2[Z_1,Z_4],\quad
Z_6=2[Z_2,Z_4],\quad
Z_8=\frac{2[Z_4,Z_5]-Z_3}{\sqrt3}.
\]
Consequently
\[
\operatorname{Lie}\langle Z_1,Z_2,Z_3,Z_4\rangle=\mathfrak{su}(3).
\]
Under the embedded root algebra the real adjoint space decomposes into the three root directions, four off-diagonal directions (a complex doublet), and the centralizing singlet \(Z_8\). Root brackets stay in their three-dimensional subalgebra. The added seed supplies the new direction; the displayed brackets determine the rest. It is not necessary to supply five independent generators for Lie closure.

Ξ's phase structure provides a possible complex-carrier address: \(J=I_2\otimes C_1\), \(J^2=-I_4\), with \(P=\Xi^2/100\) commuting with \(J\). Its active and kernel planes are complex lines. A choice of unitary carrier adapter can place the root doublet in this complex two-space, and adjoining a complex line permits the usual block embedding in \(\mathfrak{su}(3)\). That adapter, the added line/seed, the quark representation and the color connection each require an owner. The comparison tensor itself has rank two, so it is not being used as a nondegenerate metric on the full four-real-dimensional carrier.

**Correction to the submitted trace:** the complete color algebra and brackets are displayed, and the root embedding is exact. Selection of its complementary physical data remains COLOR-01. The seed calculation replays the conditional algebraic generation already stated in C.1, M-02, and makes its brackets visible in the main text.

## 5. Metric variation and the existing coupled witness

For the fixed reference \(\widehat\eta\),
\[
g=\Pi^T\widehat\eta\Pi,\qquad
\delta g=\delta\Pi^T\widehat\eta\Pi+\Pi^T\widehat\eta\delta\Pi.
\]
For every symmetric metric tangent \(h\), an explicit right inverse is
\[
\delta\Pi=\tfrac12\Pi g^{-1}h
=\tfrac12\widehat\eta^{-1}\Pi^{-T}h,
\qquad\delta g=h.
\]
The theorem `metric_variation_surjective` checks this for any coframe with a specified symmetric metric inverse. Thus the metric sector has no missing algebraic variation direction.

Whenever the metric variational tensor is defined under the action's boundary and matter-lift hypotheses,
\[
\delta S=\tfrac12\int \mathcal E^{\mu\nu}\delta g_{\mu\nu}
=\int \widehat\eta_{ab}\Pi^b{}_{\nu}\mathcal E^{\mu\nu}
\delta\Pi^a{}_{\mu}.
\]
Invertibility of \(\widehat\eta\Pi\) makes metric stationarity equivalent to this coframe stationarity. This is an exact change of field coordinates for the metric sector. Root-frame spinor stress descent, its jointly varied connection and nonconstant Higgs/gauge fields retain their full hypotheses. If the independent Maxwell field is constrained to equal the coframe read during variation, \(\delta F\) also enters and an additional constrained variational problem results.

R7 §9.3.1 already supplies the coupled massless solution
\[
H=-\kappa(x^2+x^4/4),\quad
g=-2du\,dv+dx^2+dy^2+Hdu^2,\quad A=\tfrac12x^2du.
\]
Its spinor column \(e^{-iqu}(1,0,1,0)^T/\sqrt{2\sqrt2q}\) is expressed in the Dirac Hamiltonian basis
\[
\beta=\operatorname{diag}(I_2,-I_2),\quad
\alpha_i=\begin{pmatrix}0&\sigma_i\\\sigma_i&0\end{pmatrix},\quad
\gamma^0=i\beta,\quad\gamma^i=i\beta\alpha_i.
\]
This basis declaration is necessary: the same four numerical entries in the Weyl display of §3.3 denote a different spinor. The replay recomputes the Levi-Civita connection, spin connection, Dirac equation, current, both stresses and Ricci tensor. It obtains
\[
j^v=-1,\quad T^\psi_{uu}=1+x^2/2,\quad T^{\rm EM}_{uu}=x^2,
\quad R_{uu}=\kappa(1+3x^2/2),
\]
with all other components as stated in R7. The Maxwell field is null and independent of the fixed-amplitude coframe read. The current and stresses source that same metric and Maxwell field.

**Correction to the submitted trace:** existence of a self-sourced solution is closed on the displayed ansatz. General record-to-source evolution remains O-14. O-22 retains the unclosed curved root-frame stress descent; O-25 retains the nonconstant stress multiplet. Lovelock supplies the attributed metric-equation classification under its hypotheses; it does not substitute for computing an action variation or construct a matter source.

## Verification and use

- `check_seams.py`: 61 exact symbolic checks, including a direct coupled-witness replay; six deliberately false closures rejected.
- `proofs/UFTChain/Seams.lean`: seven additive theorems with complete axiom reports. This theorem count is separate from the published 87.
- `replay_lean.py`: pinned Lean and Mathlib compilation, axiom gate, optional fresh kernel replay. Run the existing 87-theorem compilation first, then use its build directory as `--prior-build`.
- `prepare_candidate.py`: applies exact-anchor clarifications to a separately named working TeX source. It refuses a changed source hash.
- `seams.json`: machine-readable claims, owning hypotheses and remaining exit objects.
- `RECEIPT.json`, `LEAN_RECEIPT.json`, `LEAN_AUDIT.log`, `KERNEL_REPLAY.log`: retained results.

The symbolic receipt and Lean receipt have separate scopes. Source hashes and the original publication bytes remain their authority. No new publication or deployment is performed by this addendum.
