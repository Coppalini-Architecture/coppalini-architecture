# Higgs–Dirac Contact

*Exact Field-to-Reader Closure*

Anthony Vito Coppa

10 December 2026

---

**Abstract.** From the canonical Standard Model electron Higgs--Yukawa chiral signs, a marked degree pairing fixes $Q$ and the Higgs-marked root turn $C_1=-\Omega$. The neutral vacuum selects $Q_{\rm em}$; the free Dirac helicity contact independently gives $A_1=Q$ at $(h,p)=(-1,m_ec/2)$. For one Heisenberg projector, $P'(0)=i\Omega$ and $P''(0)=-G$ yield a mirror-coframe metric $g$ and transverse form $f$; $g$ supplies the null geometry of light. The stationary reader, spectral identity and erasure witness are exact. Root-turn orientation and the causal future cone remain distinct.

## 1. Condition — chiral orientation at the Higgs–Yukawa center

Let $L_L=(\nu_{eL},e_L)^{\mathsf T}$, $e_R$ be the right-chiral electron, and $\mathcal H\in\mathbb C^2$ the electroweak Higgs doublet. The usual electron Yukawa term is 

$$

\mathcal L_{Y,e}=-y_e\,\overline L_L\mathcal H e_R+\mathrm{h.c.},\qquad
 u=\mathcal H^\dagger\mathcal H,\quad
 V(u)=-\mu_H^2u+\lambda_Hu^2 .\tag{1}

$$

For $\mu_H^2,\lambda_H>0$, the neutral-vacuum representative and electron mass satisfy 

$$

u_*=\frac{\mu_H^2}{2\lambda_H}=\frac{v^2}{2}>0,\qquad
 \mathcal H_{\mathrm{vac}}=\frac1{\sqrt2}\binom0v,\qquad
 Q_{\rm em}\mathcal H_{\mathrm{vac}}=0,\qquad
 m_e=\frac{y_ev}{\sqrt2}.\tag{2}

$$

Since $V'(u)=-\mu_H^2+2\lambda_Hu$ and $V''(u)=2\lambda_H>0$, the displayed $u_*$ is a strict radial minimum. In the Higgs doublet representation fix 

$$

T_3=\tfrac12\operatorname{diag}(1,-1),\qquad Y_{\mathcal H}=I_2,\qquad
 Q_{\rm em}=T_3+\tfrac12Y_{\mathcal H}=\operatorname{diag}(1,0).
 \tag{3}

$$

Direct multiplication gives $Q_{\rm em}\mathcal H_{\mathrm{vac}}=0$ and $e^{\mathrm i\alpha Q_{\rm em}}\mathcal H_{\mathrm{vac}}=\mathcal H_{\mathrm{vac}}$ for every real $\alpha$. Here $v$ and $y_e$ are native electroweak inputs. The neutral-vacuum stabilizer acts on the Higgs doublet; the root-plane rotation introduced below acts on a separately typed real two-plane.

For the two central actions, the marked signs of the three Yukawa factors are

| Operation | $\overline L_L$ | $\mathcal H$ | $e_R$ | Product |
|---|:---:|:---:|:---:|:---:|
| Spatial $2\pi$ turn | $-$ | $+$ | $-$ | $+$ |
| Weak center $-I_2$ | $-$ | $-$ | $+$ | $+$ |
Encoding negative fermion-factor signs by $1$, in the displayed row order and the column order $(\overline L_L,e_R)$, gives $\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)$. Its four-vertex sign graph is $e_R-s-\overline L_L-w$; degree matching pairs $s$ with $\overline L_L$ and $w$ with $e_R$. Under precisely this identification, the operation-to-fermion incidence becomes the endomorphism 

$$

\boxed{Q=\begin{pmatrix}1&1\\1&0\end{pmatrix},\quad
 P_{\rm H,sign}=\begin{pmatrix}0&0\\0&1\end{pmatrix},\quad
 \Omega=[Q,P_{\rm H,sign}]=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.}\tag{4}

$$

One further commutator fixes the symmetric form; no independent matrix parameters enter: 

$$

\boxed{G=[Q,\Omega]=\begin{pmatrix}-2&1\\1&2\end{pmatrix},\quad
 Q^2=Q+I,\quad G^2=5I,\quad\det G=-5.}\tag{5}

$$

 **Degree-pairing lemma.** The incidence graph has four vertices and edges $(e_R,s),(s,\overline L_L),(\overline L_L,w)$, hence it is the path $P_4$. Its automorphism group has exactly two elements: identity and full reversal. The reversal is the unique automorphism exchanging its operation and fermion bipartition, and it pairs the degree-two vertices and the degree-one vertices. In those ordered bases its operation-to-fermion matching is the identity, giving the displayed $Q$. This uniqueness applies to the *marked graph and pairing*, rather than to arbitrary representations of the electroweak algebra.

The chiral sign difference, resolved in the marked Yukawa factor order, fixes $\Omega=[Q,P_{\rm H,sign}]$ and hence $C_1=-\Omega$: the orientation of the Higgs-marked **root-plane** turn. Simultaneous relabeling conjugates both matrices. The physical Higgs doublet retains its distinct electromagnetic vacuum stabilizer $Q_{\rm em}$.

## 2. Constraint — helicity-resolved Dirac contact

Put $M=m_ec^2>0$, take helicity $h\in\{-1,+1\}$ and observer-frame momentum $p\ge0$. In the Weyl basis, with $\boldsymbol\sigma$ the Pauli matrices, the free four-component Hamiltonian and the helicity restriction are 

$$

\mathsf H_D=c\begin{pmatrix}-\boldsymbol\sigma\!\cdot\!\mathbf p&0\\0&\boldsymbol\sigma\!\cdot\!\mathbf p\end{pmatrix}
 +M\begin{pmatrix}0&I_2\\I_2&0\end{pmatrix},\qquad
 (\boldsymbol\sigma\!\cdot\!\mathbf p)\xi_h=hp\,\xi_h,\quad
 \psi=(\ell\xi_h,r\xi_h)^{\mathsf T}.
 \tag{6}

$$

 On the invariant span of $(\xi_h,0)$ and $(0,\xi_h)$ this becomes $\bigl(\begin{smallmatrix}-hpc&M\\M&hpc\end{smallmatrix}\bigr)$. Equivalently, using the source's phase convention for the right-chiral slot, $U=\operatorname{diag}(1,\mathrm i)$, the same two-state operator is written as 

$$

\mathsf H^{(0)}_h=\begin{pmatrix}-hpc&-\mathrm iM\\ \mathrm iM&hpc\end{pmatrix},\qquad
 U^\dagger\mathsf H^{(0)}_hU=\begin{pmatrix}-hpc&M\\M&hpc\end{pmatrix}.\tag{7}

$$

The right-slot diagonal shift commutes with the rank-one projector used below. Subtracting that scalar energy and dividing by $M$ yields 

$$

A_k:=\frac{U^\dagger\mathsf H^{(0)}_hU-hpc I}{M}
 =\begin{pmatrix}k&1\\1&0\end{pmatrix},\qquad
 k=-\frac{2hp}{m_ec};\qquad
 \boxed{h=-1,\ p=\frac{m_ec}{2}\ \Longrightarrow\ A_1=Q.}\tag{8}

$$

**Invariant-sector lemma.** For $p>0$, set $E_h=\tfrac12(I_2+h\boldsymbol\sigma\cdot\hat{\mathbf p})$ and $\mathsf P_h=E_h\oplus E_h$. Then $\mathsf P_h^2=\mathsf P_h$, $\operatorname{rank}\mathsf P_h=2$ and $[\mathsf H_D,\mathsf P_h]=0$. The two helicity subspaces exhaust $\mathbb C^4$. This is an exact reduction of the free Dirac dynamics, rather than an added microscopic system.

**Contact.** The Yukawa sign endomorphism and the helicity-resolved Dirac block coincide at $(h,p)=(-1,mc/2)$ in the printed relative Weyl phase. The field equation supplies the two-state sectors; the marked momentum fixes this matrix representative. The observer-relative family also contains $A_0=\bigl(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\bigr)$ at rest (with spin direction assigned instead of helicity). Thus $A_1=Q$ fixes a contact, not a privileged inertial frame.

## 3. Witness — quantum orbit and coframe forms

Fix the marked generator $Q$, $s=Mt/\hbar$, and the right-slot rank-one projector 

$$

P_0=\begin{pmatrix}0&0\\0&1\end{pmatrix},\qquad
 P(s)=\mathrm e^{\mathrm isQ}P_0\mathrm e^{-\mathrm isQ},\qquad
 P'(s)=\mathrm i[Q,P(s)].\tag{9}

$$

**Theorem 1** (Exact derivative contact). The first two derivatives at the marked reference phase satisfy 

$$

\boxed{P'(0)=\mathrm i\Omega,\qquad P''(0)=-G,\qquad
 -P''(0)=G,\quad \mathrm iP'(0)=C_1:=-\Omega.}\tag{10}

$$

For any invertible real local coframe $\Pi\in\mathrm{GL}(4,\mathbb R)$ and $\chi\in\mathbb R^\times$, define 

$$

\boxed{\begin{aligned}
 g&=\Pi^{\mathsf T}\bigl((-P''(0))\oplus I_2\bigr)\Pi
   =\Pi^{\mathsf T}(G\oplus I_2)\Pi,\\
 f&=\chi\Pi^{\mathsf T}\bigl(0_2\oplus\mathrm iP'(0)\bigr)\Pi
   =\chi\Pi^{\mathsf T}(0_2\oplus C_1)\Pi.
 \end{aligned}}\tag{11}

$$

Then $g$ has signature $(-,+,+,+)$ and $f$ is a simple non-null two-form with 

$$

f\wedge f=0,\qquad \frac12f_{\mu\nu}f^{\mu\nu}=\chi^2,\qquad
 \det g=-5(\det\Pi)^2.\tag{12}

$$
*Proof.* $[Q,P_0]=\Omega$ and $[Q,\Omega]=G$, so successive differentiation gives $P'(0)=\mathrm i\Omega$ and $P''(0)=-G$. Equation (5) has eigenvalues $\pm\sqrt5$; adjoining $I_2$ gives Lorentzian signature. In the reference coframe, the only nonzero components of $0_2\oplus C_1$ are the transverse pair $23,32$ with values $-1,+1$. Therefore $f$ is decomposable and its squared contraction is $\chi^2$ after the conventional factor $1/2$. Pullback by invertible $\Pi$ preserves these statements and multiplies the metric determinant by $(\det\Pi)^2$.
### Local coframe image theorem

The converse to the preceding tensor construction is also exact. Fix a Lorentzian metric $g$ of signature $(-,+,+,+)$, a real two-form $F$ on a four-dimensional chart, and $\chi\ne0$. Then there exists an invertible local real coframe $\Pi$ with $g=\Pi^{\mathsf T}(G\oplus I_2)\Pi$ and $F=\chi\Pi^{\mathsf T}(0_2\oplus C_1)\Pi$ exactly when 

$$

F\wedge F=0,\qquad \tfrac12F_{\mu\nu}F^{\mu\nu}=\chi^2>0.
 \tag{13}

$$

 *Proof.* The forward direction is equation (12). Conversely, the zero wedge square gives $F=\alpha\wedge\beta$ locally with $F\ne0$. Its positive squared norm is the Gram determinant of the plane spanned by $\alpha,\beta$ under $g^{-1}$. That two-plane is positive definite: signature $(1,3)$ permits no two-dimensional negative-definite plane. Choose orthonormal covectors $(e^2,e^3)$ in it with $F=-\chi e^2\wedge e^3$, and complete them by a Lorentz-orthonormal pair $(e^0,e^1)$ in its orthogonal complement. For $e=(e^0,e^1,e^2,e^3)^{\mathsf T}$, choose any $N\in\mathrm{GL}(2,\mathbb R)$ with $N^{\mathsf T}GN=\operatorname{diag}(-1,1)$ and set $\Pi=(N\oplus I_2)e$. Both tensor identities follow; smooth local orthonormal frames can be chosen for smooth data. The statement is local, and only the selected simple non-null two-form sector is represented. $\square$

**Higgs center and light.** The common $g$ gives geometric-optics null directions $g(k,k)=0$; a future-cone choice orients causal time separately from $C_1$. On the declared electromagnetic branch, $F_{\rm em}=f$.

## 4. Return — stationary read and retained difference

Put $S=(2Q-I)/\sqrt5$, so $S^2=I$ and $[S,Q]=0$. Define the dephasing reader 

$$

\mathcal A_Q(X)=\tfrac12(X+SXS),\qquad
 P_c=\mathcal A_Q(P_0)=\frac{3I-Q}{5},\qquad
 D(s)=P(s)-P_c.\tag{14}

$$

**Theorem 2** (Exact read and cyclic return). For every $s\in\mathbb R$, 

$$

\boxed{\begin{aligned}
 P(s)&=P_c+\frac{\cos(\sqrt5s)}5G
                 +\frac{\mathrm i\sin(\sqrt5s)}{\sqrt5}\Omega,\\
 \mathcal A_Q(P(s))&=P_c,\qquad \mathcal A_Q(D(s))=0,\\
 \|D(s)\|_{\mathrm{HS}}^2&=\frac25,\qquad
 P\left(s+\frac{2\pi}{\sqrt5}\right)=P(s).
 \end{aligned}}\tag{15}

$$
*Proof.* Direct multiplication gives $[Q,G]=5\Omega$ and $[Q,\Omega]=G$. Thus $P''+5(P-P_c)=0$, with $P(0)-P_c=G/5$ and $P'(0)=\mathrm i\Omega$, yielding the displayed orbit. The involution $S$ anticommutes with $G$ and $\Omega$, so the reader annihilates both oscillatory terms. Their Hilbert--Schmidt squares are $\operatorname{tr}(G^2)=10$ and $\operatorname{tr}((\mathrm i\Omega)^2)=2$; the mixed trace is zero. The identity $\cos^2+\sin^2=1$ gives $\|D(s)\|_{\mathrm{HS}}^2=2/5$. Since $S=S^\dagger=S^{-1}$, $\mathcal A_Q$ is the equal mixture of two unitary channels and is completely positive and trace preserving. Periodicity and the eigenvalue difference follow directly from the same orbit.
**Erasure lemma (non-vacuity of return).** The two states

$$
P(0)=P_c+\frac{G}{5},\qquad
P\!\left(\frac{\pi}{\sqrt5}\right)=P_c-\frac{G}{5}
$$

have identical dephased read $P_c$ while $P(0)-P(\pi/\sqrt5)=2G/5\ne0$. A function of $P_c$ alone cannot reconstruct both states. A full-state reconstruction requires the retained complementary difference $D(s)$; occurrence discrimination additionally requires an address. This is the exact chart-erasure boundary within the displayed Dirac orbit.

**Spectral corollary.** The two eigenvalues of $Q$ differ by $\sqrt5$. In rest-energy units the marked Dirac level separation is $\Delta E/M=\sqrt5$, and hence 

$$

\boxed{\left(\frac{\Delta E}{M}\right)^2\|D(s)\|_{\mathrm{HS}}^2
 =5\cdot\frac25=2.}\tag{16}

$$

 A fully addressed mathematical occurrence uses $r_j=(\Theta_j,P_c,D(s_j))$ and 

$$

M_{j+1}=\operatorname{snoc}(M_j,r_{j+1}),\qquad
 r_{j+1}=\bigl(\Theta_{j+1},P_c,D(s_{j+1})\bigr).\tag{17}

$$

Distinct occurrence addresses distinguish completed cycles even when their endpoint projectors agree. The append operation is an exact sequence construction; physical detection, storage and thermodynamic costs require a specified instrument.

## 5. Result — exact contact and stopping boundary

**Theorem 3** (Common marked contact). Under the degree-ordered Yukawa signs, the marked Dirac contact, the reference projector, and the coframe hypotheses above, the pointwise contact map is 

$$

\boxed{\mathfrak C_{\Pi,\chi}[P](s):=
\begin{pmatrix}
\Pi^{\mathsf T}\bigl((-P''(0))\oplus I_2\bigr)\Pi\\[3pt]
\chi\Pi^{\mathsf T}\bigl(0_2\oplus\mathrm iP'(0)\bigr)\Pi\\[3pt]
\mathcal A_Q(P(s))
\end{pmatrix}
=\begin{pmatrix}g\\[3pt]f\\[3pt]P_c\end{pmatrix}.}\tag{18}

$$

The three entries lie respectively in $\operatorname{Sym}^2(T_x^*\mathcal M)$, $\Lambda^2(T_x^*\mathcal M)$ and the Hermitian trace-one matrices $\operatorname{Herm}_2^1$. The first two are pointwise tensor reads; the third is the stationary quantum read of the *same specified orbit*. Equation (17) supplies the separate occurrence address.
*Proof.* Substitute equation (10) into (11), then equation (15) into the last component. Each equality holds in its displayed codomain.
**Physical equation and scope.** The native Einstein--Standard Model equations are the Euler--Lagrange system of the supplied physical action, schematically 

$$

\frac{1}{\sqrt{-g}}\frac{\delta S_{\rm EH+SM}}{\delta\mathcal X}=0,\qquad
 S_{\rm EH+SM}=\int_{\mathcal M}d^4x\sqrt{-g}\left[
 \frac{R(g)-2\Lambda_{\rm cos}}{2\kappa}+\mathcal L_{\rm SM}\right].\tag{19}

$$

The native fields and couplings are specified by the Standard Model gauge action on the given metric: $\mathcal L_{\rm SM}=-\tfrac14\mathcal F_c^{A\mu\nu}\mathcal F^A_{c,\mu\nu}-\tfrac14 W^{a\mu\nu}W^a_{\mu\nu}-\tfrac14 B^{\mu\nu}B_{\mu\nu}-(D_\mu\mathcal H)^\dagger D^\mu\mathcal H-V(\mathcal H^\dagger\mathcal H)+\mathcal L_{\rm ferm}^{\rm chiral}+\mathcal L_Y$, with the usual representations and independent gauge connections. Functional variation supplies the field equations; the two-state construction supplies a pointwise representation.

The field action and its measured couplings are native inputs; (equation 18) is the exact *representation-and-reader identity* at the selected contact. The transverse form $f$ describes the fixed-amplitude simple non-null sector. Identifying $F_{\rm em}=f$ requires the specified electromagnetic branch. Physical contact selection and material recording retain their measurement contracts. Continuum gauge-field spectral claims require their own physical operator and estimates.

## 6. Reproduction and exact boundary

The printed equations supply the marked sign proof, invariant helicity sectors, coframe image, stationary read, and erasure witness. The independent symbolic replay and the claim-to-proof index are carried in the accompanying evidence packet.

**Evidence boundary.** $\mathrm{PREP\mbox{-}01}$ is the selected physical mode; $\mathrm{INST\mbox{-}01}$ is a calibrated detector and durable material record; $\mathrm{YM\mbox{-}GAP\mbox{-}01}$ is the interacting four-dimensional pure-gauge continuum spectral estimate. Their interface definitions are part of the stated scope, and the proofs here establish the finite representation and reader theorems. The primary sources are included byte-for-byte in the accompanying cut evidence packet; the public Version 6 release is pinned by its SHA-256 identifier.

**Source ownership.** [1] A. V. Coppa, *Exact-Read Physical Field Theory*, Version 6 (2026), Statement and §§1.1, 1.3, 5.3.1, 7.1; <https://doi.org/10.5281/zenodo.24992022>.

A. V. Coppa, *Infinity Mirror Stick*, Derivation 0.12 (2026), §§0.2, 8, 13.2.1.
