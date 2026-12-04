# Unified Field Theory

## Einstein–Maxwell–Dirac–Higgs–Yukawa–Yang–Mills on a coframe read from a 2×2 integer root

Version 4.0 — 4 December 2026

---

## 0. Statement, inputs, and typing

**Statement.** One matrix pair $(Q,\Omega)$ of integers gives a Lorentzian reference form $\widehat\eta$ and a rank-two alternating form $\widehat C$. A local coframe $\Pi$ reads them as a metric $g$ and a two-form $f$:
$$
g=\Pi^{\mathsf T}\widehat\eta\,\Pi,\qquad f=\chi\,\Pi^{\mathsf T}\widehat C\,\Pi,\qquad \widehat\eta=G\oplus I_2,\quad \widehat C=0\oplus C_1,\quad G=[Q,\Omega].
\tag{R}
$$
Equation (R) is the dual read. It has three terms: a reference fixed by the root, a coframe $\Pi$ written by one eye, and a read $(g,f)$ taken by another. Two coframes give the same read exactly when they differ by an element of $\operatorname{Stab}(\widehat\eta,\widehat C)$ (§9.1). Every root read is carried by a local coframe, and the coframe is a configuration argument of the action (8.1), not an observer outside it. Independently declared gauge and matter fields keep their stated offices. The declared Einstein–Maxwell equations are satisfied exactly by the named witnesses; the Dirac equation has a real Clifford carrier inside the root; the root's compact $\mathfrak{su}(2)$ is carried to the weak doublet algebra by an exact local adapter; and the electroweak Higgs, Yukawa and Yang–Mills sectors are assembled in their standard form on $g$. The order of the paper is the order a textbook takes: metric, fields, action, field equations, symmetry breaking and spectrum, then the classical offices, and last the reader of (R).

**Electromagnetic boundary.** On the rank-two coframe sector fix $\chi\in\mathbb R^\times$. For every invertible $\Pi$, $\operatorname{rank}(\chi\Pi^{\mathsf T}\widehat C\Pi)=\operatorname{rank}\widehat C=2$ and $f\wedge f=0$ (`U2:C02`). The coframe read is a simple $2+2$ electromagnetic sector. A generic rank-four Maxwell form, a generic electromagnetic $\theta$-density, and a generic duality-rotated field need a wider carrier and are a named extension (§8.3).

**Three kinds of statement.**

| Kind | Content here |
|---|---|
| Read from the root | $(Q,\Omega)\to(\widehat\eta,\widehat C)\xrightarrow{\Pi}(g,f)$; the Einstein–Maxwell witnesses of §2; the real Clifford carrier; the compact triple and its doublet adapter |
| Declared | the field equations (I1–I3), the gauge algebra and representations (I4), couplings and masses (I5), the assembled action (§8.1), the global gauge quotient |
| Aperture | Dirac and Higgs stress in the root frame, self-sourced solutions, neutrino carrier, native color completion, global $\mathrm{Spin}^c$ packet, and the instrument, state update and record channel downstream of the reader (§8.3) |

The chain is kept apart at every step: finite algebra, declared field input, physical realization, empirical receipt.

**Conventions.** Signature $(-,+,+,+)$; $\kappa$ the Einstein constant; $\{\gamma^A,\gamma^B\}=2\eta^{AB}$; $D_\mu=\partial_\mu-ig_AA_\mu$ with $g_A$ the coupling of $A$; $Q_{\rm em}=T_3+Y/2$ with $Y_\Phi=1$. The Einstein tensor of $g$ is $G_{\mu\nu}[g]$; the color curvature is $\mathcal F^A_{\mu\nu}$.

### 0.1 Status marks

| Mark | Meaning |
|---|---|
| `EXACT` | Exact statement on the stated carrier; receipt named. |
| `CHART` | A coordinate or gauge condition; no physical content added. |
| `DECLARED` | Supplied to the action or the carrier; no root derivation is claimed. |
| `ADAPTER` | A named passage between two jurisdictions, with its own receipt or boundary. |
| `EXTERNAL[ref]` | A standard theorem, convention, or measured input from outside this paper. A name and year point to an entry of References; `measured` and `standard` name a class of input, not a work. |
| `CARRIED[address]` | Taken at its stated strength from a named source and not replayed here. The address is the full name of the paper, its version, the place in it, and its library path; for a record in this bundle, its file name, which `UFT2_SHA256SUMS` and `uft2_check.py` pin by hash. |
| `IF[condition]` | Holds under the named added data. |
| `CONVENTION GATE` | A convention that must be fixed field by field before the statement is closed. |
| `APERTURE[new; searched: …]` | A required passage that no source named in the brackets constructs, with each place searched named in full. |
| `UNSEARCHED[row]` | No source search has been recorded for the passage; the row of §8.3 names it. |
| `OPEN-OVERLAP[address]` | A finite algebra is checked in the source named; the concrete physical overlap is not evaluated. |

Receipt addresses: `U2:` lines of `uft2_check.py` (the receipt of this edition); `MR#k` the $k$-th line of `einstein_dirac_minimum_check.py`, the Einstein–Dirac minimum-resolution translation record (44 checks); `EH:Enn` entries of `edhy_check.py`, the Einstein-Dirac-Higgs-Yukawa standard-form record v0.1 (26 checks); `UFT-11:K…` the closure entries of Unified Field Theory, version 1.0 of 2 December 2026 (unified_field_theory_11.tex in this bundle), carried and not replayed. The row numbers `O-14`, `O-22`, `O-25` and `O-27` address rows of §8.3.

### 0.2 Inputs

Every item below enters from outside the root. Nothing in the paper derives them.

| # | Input | Mark |
|---|---|---|
| I1 | Einstein's equation $G_{\mu\nu}+\Lambda g_{\mu\nu}=\kappa T_{\mu\nu}$ (constants $\kappa,\Lambda$) | `EXTERNAL[Einstein 1915; Lovelock 1971]` |
| I2 | Maxwell's equations: source-free $df=0$, $d{\star}f=0$ for the witnesses; $dF=0$, $d{\star}F={\star}j$ for charged matter (§2.1); the stress $T[F]$ | `EXTERNAL[Maxwell 1865]`; $F_{\rm em}=f$ is a `DECLARED` electromagnetic adapter (§5.3) |
| I3 | The Dirac equation, with the chiral covariant derivative of §8.1 | `EXTERNAL[Dirac 1928]` / `CONVENTION GATE` |
| I4 | Gauge algebra $\mathfrak{su}(3)\oplus\mathfrak{su}(2)\oplus\mathfrak u(1)$ and the representation content of §5.1 | `DECLARED` |
| I5 | Couplings, masses, mixing: 19 parameters (13 flavor, 3 gauge, 2 Higgs, $\bar\theta_{\rm QCD}$), plus $\kappa$ and $\Lambda$ | `EXTERNAL[measured]` |
| I6 | Local coframes $\Pi_\alpha:TU_\alpha\to E$ with $\Pi_\beta=L_{\alpha\beta}\Pi_\alpha$ on overlaps, $L_{\alpha\beta}^{\mathsf T}\widehat\eta L_{\alpha\beta}=\widehat\eta$ and $L_{\alpha\beta}^{\mathsf T}\widehat C L_{\alpha\beta}=\widehat C$; a single global $\Pi$ is `IF[global trivialization or specified solder-form data]`; $\lvert\det\Pi\rvert=1/\sqrt5$ is a chart condition | `DECLARED` / `CHART` |
| I7 | Spin$^c$ lift, determinant line, orientation and Chern number for flux $n\ne0$ | `IF[global]` |

### 0.3 What is established

| # | Result | Receipt |
|---|---|---|
| E1 | The root algebra, its reference and its two reads, exactly | `U2:R01–R07, C01–C04` |
| E2 | One local coframe gives $g$ and $f$; on $\chi\in\mathbb R^\times$, $f$ is simple of rank two for every $\Pi$; the full common transition stabilizer is typed; $G$ reaches fields only through $\Pi$ | `U2:C01–C04`, `MR#1–5, 10–12`; `MR#13` is the `DECLARED` $2+2$ sector |
| E3 | Einstein–Maxwell witnesses: $\mathrm{AdS}_2(r_1)\times S^2(r_2)$ with $\Lambda_e$, read from an explicit root coframe, its curvature-sign boundary, and a null non-homogeneous wave | `U2:E01–E12`, `MR#10–22, 25–27, 29`, `EH:E17–E20`; `MR#23–24, 28` are `CHART`-dependent |
| E4 | Dirac: real Clifford algebra in the root, mass shell, Hamiltonian form, chirality, current, Yukawa sign | `U2:D01–D14`, `MR#30–33`, `EH:E26` |
| E5 | Root $\mathfrak{su}(2)$ carried to the weak doublet algebra by an exact local adapter; $\Omega=\epsilon$; independent hypercharge line; the Higgs vacuum line is the $\Phi$-eigenline of $Q$ | `U2:W01–W05`, `EH:E01–E06` |
| E6 | Higgs potential form, vacuum, $W,Z,\gamma$ masses, Weinberg rotation, Yukawa masses | `U2:H01–H07`, `EH:E07–E12` |
| E7 | Hypercharge ratios and the charge ratios they fix, from Yukawa invariance and anomaly cancellation | `U2:Y01–Y06`, `EH:E08`, `EH:E13–E14` |
| E8 | $\Lambda_{\rm eff}$ shift by the Higgs vacuum | `EH:E17–E20`, `MR#41` |
| E9 | Flavor census 13 / 19 / 26 / 28 and the common $\mathbb Z_6$ kernel | `U2:F01–F03, G02`, `EH:E15–E16` |
| E10 | Bianchi and current conservation on the witness | `U2:N01–N02` |
| E11 | Root-pair CHSH carrier: dichotomic pair $H,S$, the CHSH operator and its spectrum, the Tsirelson bound attained on a Bell vector | `U2:B01–B03` |
| E12 | The reader of (R): equal reads iff coframes differ by the stabilizer; two distinct read-invisible $\mathbb Z_2$ returns, $U_\pi$ on root coframes and the central $-1$ on spinors; the mirror $Q$ relaxing to the boost $Q^2$; the limit of iterated reads on the null line; the $+1$ step of the address | `U2:K01–K03`, `U2:D09`, §9.3 |
| E13 | The occurrence record: the append law and indexed retention on finite records; the read, the central parity and the append-only record as three levels of retained resolution on $n$ turns; the spin rotor at $2\pi n$; the Maxwell stress built from $(g,f)$ is invariant under $\operatorname{Stab}$ | `U2:A01–A06`, §9.3.1 |

Section 8 lists what is not established.

---

## 1. Root, reference, coframe

### 1.1 The root

$$
Q=\begin{pmatrix}1&1\\1&0\end{pmatrix},\quad
\Omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad
C_1=-\Omega,\quad
G=[Q,\Omega]=\begin{pmatrix}-2&1\\1&2\end{pmatrix},\quad
H=\frac{G}{\sqrt5},\quad S=\Omega H .
$$

`EXACT` [`U2:R01–R04`]. $Q^2=Q+I$, $\Omega^2=C_1^2=-I$, $G^2=5I$, $\operatorname{tr}G=0$, $\det G=-5$, $\Omega G=-G\Omega$. Further $H^2=S^2=I$, $S=(2Q-I)/\sqrt5=HC_1$, $\{H,S\}=0$, $S^{\mathsf T}G+GS=0$.

With $\Phi=(1+\sqrt5)/2$, $Q$ has eigenvalues $\Phi$ on the line $(\Phi,1)$ and $1-\Phi=-\Phi^{-1}$ on the line $(1,-\Phi)$; $\det Q=-1=\Phi(1-\Phi)$. These two eigenlines are the null lines of $G$. $Q^2$ keeps $G$, with eigenvalues $\Phi^2$ and $\Phi^{-2}$; $Q$ itself reverses it, $Q^{\mathsf T}GQ=-G$. The boost $L_\lambda=e^{\lambda S}$ keeps $G$; $L_{\log\Phi}=(Q+2I)/\sqrt5$ and $L_{\log\Phi}^2=Q^2=\tfrac32I+\tfrac{\sqrt5}2S$.

### 1.2 Reference and coframe reads

Adjoin a Euclidean plane and put
$$
\widehat\eta=G\oplus I_2,\qquad \widehat C=0\oplus C_1 .
$$
`EXACT` [`U2:R05`]. $\widehat\eta$ has signature $(3,1)$. With $N=\begin{pmatrix}1/\sqrt2&1/\sqrt{10}\\0&2/\sqrt{10}\end{pmatrix}$, $N^{\mathsf T}GN=\operatorname{diag}(-1,1)$ and $\det N=1/\sqrt5$.

A coframe is local. On a chart $U_\alpha$ it is an invertible $\Pi_\alpha:TU_\alpha\to E$. On an overlap $U_\alpha\cap U_\beta$, the transition is $\Pi_\beta=L_{\alpha\beta}\Pi_\alpha$ with $L_{\alpha\beta}^{\mathsf T}\widehat\eta L_{\alpha\beta}=\widehat\eta$ and $L_{\alpha\beta}^{\mathsf T}\widehat C L_{\alpha\beta}=\widehat C$, so both reads patch. A single global $\Pi:TM\to E$ exists `IF[global trivialization or specified solder-form data]`; it is not automatic for a Lorentzian solution. On each chart:
$$
g=\Pi^{\mathsf T}\widehat\eta\,\Pi,\qquad f=\chi\,\Pi^{\mathsf T}\widehat C\,\Pi .
\tag{R}
$$
`EXACT` [`U2:C01–C02`, `MR#11–13`]. $g$ is symmetric, Lorentzian, with $\det g=-5(\det\Pi)^2$. With $\theta^2,\theta^3$ the rows 2 and 3 of $\Pi$, $f=-\chi\big(\theta^2(\theta^3)^{\mathsf T}-\theta^3(\theta^2)^{\mathsf T}\big)$ is a simple two-form: its Pfaffian vanishes identically, so, on the declared $\chi\in\mathbb R^\times$ sector,
$$
f\wedge f=0,\qquad \operatorname{rank}f=\operatorname{rank}\widehat C=2 \quad\text{for every invertible }\Pi .
\tag{1.2}
$$
This is the simple, commuting $2+2$ electromagnetic sector. Generic rank-four electromagnetism lies outside the carrier (`DECLARED` sector; extension in §8.3).

`CHART`. $\sqrt{-g}=1\iff|\det\Pi|=1/\sqrt5$ (`U2:C01`). This is Einstein's unimodular coordinate condition read as a condition on $\Pi$. In such a chart the second term of Einstein's 1915 curvature split vanishes before any field equation is imposed (`MR#8`), and Einstein's trace identity holds (`MR#9`).

### 1.3 The seam

$J_R=S\oplus0$ and $J_\Sigma=0\oplus C_1$. `EXACT` [`U2:C03`]. Each satisfies both $X^{\mathsf T}\widehat\eta+\widehat\eta X=0$ and $X^{\mathsf T}\widehat C+\widehat CX=0$; they are independent and commute; the solution space of the two equations has dimension two, so it is spanned by $J_R$ and $J_\Sigma$, and every solution is $X=\lambda J_R+\theta J_\Sigma$. The boost $e^{\lambda J_R}$ is $L_\lambda\oplus I_2$; the turn $e^{\theta J_\Sigma}$ is $I_2\oplus(\cos\theta I+\sin\theta C_1)$.

### 1.3.1 Group-level seam stabilizer

`EXACT` [`U2:C04`]. The full common stabilizer is
$$
\operatorname{Stab}(\widehat\eta,\widehat C)
=O(G)\times SO(2)
\cong O(1,1)\times SO(2).
\tag{1.3}
$$
Indeed, write $M=\begin{pmatrix}A&P\\L&D\end{pmatrix}$. The equation $M^{\mathsf T}\widehat C M=\widehat C$ gives $D^{\mathsf T}C_1D=C_1$ and $D^{\mathsf T}C_1L=0$. Thus $D$ is invertible and $L=0$. The $\widehat\eta$ equation then gives $A^{\mathsf T}GA=G$, $A^{\mathsf T}GP=0$, and $D^{\mathsf T}D=I$, so $P=0$. In dimension two, $D^{\mathsf T}C_1D=(\det D)C_1$, hence $\det D=1$ and $D\in SO(2)$. The converse is immediate from the block reads.

Its identity component is
$$
\operatorname{Stab}^{0}(\widehat\eta,\widehat C)
=\{e^{\lambda S}\oplus e^{\theta C_1}:\lambda,\theta\in\mathbb R\}
=\{e^{\lambda J_R+\theta J_\Sigma}:\lambda,\theta\in\mathbb R\}.
\tag{1.4}
$$
The discrete matrix $H\oplus I_2$ preserves both forms and has determinant $-1$, witnessing a disconnected component. In contrast, $I_2\oplus\operatorname{diag}(1,-1)$ preserves $\widehat\eta$ but sends $\widehat C$ to $-\widehat C$, so a plane reflection is excluded.

### 1.4 The metric passage

$$
G\in\operatorname{Sym}^2(\mathbb R^{2*})
\ \longmapsto\ \widehat\eta\in\operatorname{Sym}^2(E^*)
\ \xrightarrow{\ \Pi\ }\ g\in\operatorname{Sym}^2(T^*M),
\qquad G_{\mu\nu}[g]=\text{Einstein tensor of }g .
\tag{1.5}
$$
`ADAPTER`. This is the only metric passage out of the root. Every kinetic, Yukawa, Higgs and curved-Dirac term below is built from $g$, its volume form, its Clifford bundle, and its covariant derivatives.

### 1.5 Conditional differential bridge

`CARRIED[Einstein–Dirac minimum-resolution translation record, einstein_dirac_minimum_check.py in this bundle]`, `IF[torsion-free, $\widehat\eta$- and $\widehat C$-compatible reduced connection]`. Let $\omega_{\rm red}=a_RJ_R+a_FJ_\Sigma$. Then $\omega_{\rm red}^{\mathsf T}\widehat\eta+\widehat\eta\,\omega_{\rm red}=0$ and $\omega_{\rm red}^{\mathsf T}\widehat C+\widehat C\omega_{\rm red}=0$ (`U2:C03`), and the structure equation is $d\Pi+\omega_{\rm red}\wedge\Pi=0$. Under that same condition $\nabla g=0$ and $\nabla f=0$, which gives
$$
df=0,\qquad d{\star}_gf=0 .
\tag{1.6}
$$
This is the coframe-to-source-free-Maxwell bridge. It does not make Maxwell's equations a consequence of every coframe, and $F_{\rm em}=f$ stays a declared adapter.

---

## 2. Gravity and electromagnetism

### 2.1 Field equations

$$
G_{\mu\nu}[g]+\Lambda g_{\mu\nu}=\kappa T_{\mu\nu},\qquad
T_{\mu\nu}=F_{\mu\alpha}F_\nu{}^\alpha-\tfrac14g_{\mu\nu}F_{\alpha\beta}F^{\alpha\beta} .
\tag{2.1}
$$
`EXTERNAL[Einstein 1915]`. In four dimensions the only natural, symmetric, divergence-free, second-order tensors built from a metric are $a\,G_{\mu\nu}+b\,g_{\mu\nu}$ (`EXTERNAL[Lovelock 1971]`). A coframe supplies a metric $g$ like any other, so that theorem applies to $g$ unchanged: (2.1) is the Lovelock form on the coframe carrier, with $\kappa$ and $\Lambda$ the two free constants. The root adds no condition to it.

Two Maxwell systems are kept apart.

*Source-free* (witnesses; `EXTERNAL[Maxwell 1865]`):
$$
dF=0,\qquad d{\star}F=0 .
\tag{2.2a}
$$
*Charged matter* (`DECLARED`, with $j$ normalized as below):
$$
dF=0,\qquad d{\star}F={\star}j,\qquad \nabla_\mu F^{\mu\nu}=j^\nu,\quad j^\nu=iq\,\bar\psi\gamma^\nu\psi .
\tag{2.2b}
$$
`EXACT` [`U2:D13`]: $i\beta\gamma^\nu$ is Hermitian, so $j$ is real; $j^0=-q\psi^\dagger\psi$; varying $-\tfrac14F^2+\bar\psi(\gamma^\mu(\partial_\mu-iqA_\mu)-m)\psi$ in $A_\nu$ gives $\partial_\mu F^{\mu\nu}=j^\nu$, and with $E^i=F^{0i}$ the Gauss law is $\nabla\!\cdot\!E=q\psi^\dagger\psi$. `EXACT` [`U2:N02`]: $\nabla_\mu\nabla_\nu F^{\mu\nu}=0$ identically, so $j$ is conserved. Equation (2.2a) is the case $j=0$ and is not carried into the charged-matter system.

Likewise $-\tfrac14F^2$ and the topological $F\wedge F$ are the only gauge- and Lorentz-invariant terms quadratic in $F$ without further derivatives (`EXTERNAL[standard]`).

### 2.2 Witness A: $\mathrm{AdS}_2\times S^2$ with equal radii

With
$$
A_{\rm BR}=\operatorname{diag}\!\Big(\tfrac{\sqrt{1+X^2}}{r^3},\tfrac r{\sqrt{1+X^2}},\tfrac r{\sqrt{1-Y^2}},r\sqrt{1-Y^2}\Big),\qquad
\Pi_{\rm BR}=(N\oplus I_2)A_{\rm BR},
$$
`EXACT` [`MR#10–12`]: $\det A_{\rm BR}=1$, $\det\Pi_{\rm BR}=1/\sqrt5$; the single coframe $\Pi_{\rm BR}$ reads
$$
g=\operatorname{diag}\!\Big(-\tfrac{1+X^2}{r^6},\tfrac{r^2}{1+X^2},\tfrac{r^2}{1-Y^2},r^2(1-Y^2)\Big),\qquad
f=-\chi r^2\,dY\wedge d\phi ,
$$
with $F_{\rm em}=f$ (`DECLARED` adapter). `EXACT` [`MR#15–21`]: $f$ satisfies (2.2a), $T^\mu{}_\nu=\tfrac{\chi^2}{2}\operatorname{diag}(-1,-1,1,1)$ is trace-free, and (2.1) holds at $\Lambda_{\rm eff}=0$, $\kappa=2/(\chi^2r^2)$. This is the Bertotti–Robinson solution.

### 2.3 Witness A′: $\mathrm{AdS}_2(r_1)\times S^2(r_2)$ with $\Lambda_e$, read from a coframe

For this Einstein–Maxwell witness take $\kappa>0$ and the declared nonzero amplitude $\chi\in\mathbb R^\times$; thus $a:=\kappa\chi^2/2>0$.

The coframe
$$
\Pi=(N\oplus I_2)\operatorname{diag}(r_1\cosh\rho,\ r_1,\ r_2,\ r_2\sin\vartheta)
$$
reads, in coordinates $(t,\rho,\vartheta,\varphi)$,
$$
g=\operatorname{diag}\!\big(-r_1^2\cosh^2\rho,\ r_1^2,\ r_2^2,\ r_2^2\sin^2\vartheta\big),\qquad f=-\chi r_2^2\sin\vartheta\,d\vartheta\wedge d\varphi .
$$
`EXACT` [`U2:E01`]. Here $\det\Pi=r_1^2r_2^2\cosh\rho\sin\vartheta/\sqrt5$, so this chart is not unimodular; local unimodular coordinates are a separate `CHART` (`EXTERNAL[volume-form straightening]`). `EXACT` [`U2:E02–E03`]: the Ricci scalar is $-2/r_1^2+2/r_2^2$; the Einstein tensor is $G^\mu{}_\nu=\operatorname{diag}(-r_2^{-2},-r_2^{-2},r_1^{-2},r_1^{-2})$; $f$ satisfies (2.2a); $T^\mu{}_\nu=\tfrac{\chi^2}2\operatorname{diag}(-1,-1,1,1)$; and (2.1) with $\Lambda_e$ holds exactly when
$$
r_1^{-2}=\tfrac{\kappa\chi^2}2-\Lambda_e,\qquad r_2^{-2}=\tfrac{\kappa\chi^2}2+\Lambda_e .
\tag{2.3}
$$
For finite positive $r_1,r_2$ with $\kappa>0$, this witness additionally requires $\tfrac{\kappa\chi^2}2-\Lambda_e>0$ and $\tfrac{\kappa\chi^2}2+\Lambda_e>0$, equivalently $|\Lambda_e|<\kappa\chi^2/2$. The trace-free equations give $r_1^{-2}+r_2^{-2}=\kappa\chi^2$ for every admissible $\Lambda_e$; the trace equation $R=4\Lambda_e$ fixes the difference. Under I1, $\Lambda_e$ is the supplied/effective cosmological parameter of this witness. Only `IF[unimodular field equations]` may it instead be read as an integration constant of the trace equation (`EXTERNAL[unimodular gravity]`). `EXACT` [`U2:E04`]: $\Lambda_e=0$ returns $r_1=r_2=r$ with $r^2=2/(\kappa\chi^2)$. Earlier receipts for the same metric family with the electric placement $F=\chi\,\mathrm{vol}(\mathrm{AdS}_2)$: `EH:E18–E20`; `U2:E01–E03` read $f$ on $S^2$.

Let $K_L=\Lambda_e-a$ and $K_R=\Lambda_e+a$ be the curvatures of the Lorentzian and Riemannian factors (in the finite-radius row $K_L=-r_1^{-2}$ and $K_R=r_2^{-2}$). `EXACT` [`U2:E06`] gives the curvature-sign boundary:

| Range | $(K_L,K_R)$ | Status in this paper |
|---|---|---|
| $-a<\Lambda_e<a$ | $(-,+)$ | the finite-radius $\mathrm{AdS}_2\times S^2$ coframe above |
| $\Lambda_e=a$ | $(0,2a)$ | `EXACT` [`U2:E07`] $\mathbb R^{1,1}\times S^2(r_2)$ with $r_2^{-2}=\kappa\chi^2$ |
| $\Lambda_e=-a$ | $(-2a,0)$ | `EXACT` [`U2:E08`] $\mathrm{AdS}_2(r_1)\times\mathbb R^2$ with $r_1^{-2}=\kappa\chi^2$ |
| $\Lambda_e>a$ | $(+,+)$ | `EXACT` [`U2:E09`] $\mathrm{dS}_2(r_1)\times S^2(r_2)$ with $r_1^{-2}=\Lambda_e-a$, $r_2^{-2}=\Lambda_e+a$ |
| $\Lambda_e<-a$ | $(-,-)$ | `EXACT` [`U2:E10`] $\mathrm{AdS}_2(r_1)\times H^2(r_2)$ with $r_1^{-2}=a-\Lambda_e$, $r_2^{-2}=-(\Lambda_e+a)$ |

At either equality a displayed inverse radius vanishes, so the finite-radius coframe above reaches its boundary and the four remaining rows are separate coframes, each read from the same root pair and each replayed in full:

$$
\begin{aligned}
\Lambda_e=a:&\quad \Pi=(N\oplus I_2)\operatorname{diag}(1,1,r_2,r_2\sin\vartheta), && g=\operatorname{diag}(-1,1,r_2^2,r_2^2\sin^2\vartheta),\\
\Lambda_e=-a:&\quad \Pi=(N\oplus I_2)\operatorname{diag}(r_1\cosh\rho,r_1,1,1), && g=\operatorname{diag}(-r_1^2\cosh^2\rho,r_1^2,1,1),\\
\Lambda_e>a:&\quad \Pi=(N\oplus I_2)\operatorname{diag}(1,r_1\cosh(t/r_1),r_2,r_2\sin\vartheta), && g=\operatorname{diag}(-1,r_1^2\cosh^2(t/r_1),r_2^2,r_2^2\sin^2\vartheta),\\
\Lambda_e<-a:&\quad \Pi=(N\oplus I_2)\operatorname{diag}(r_1\cosh\rho,r_1,r_2,r_2\sinh\vartheta), && g=\operatorname{diag}(-r_1^2\cosh^2\rho,r_1^2,r_2^2,r_2^2\sinh^2\vartheta).
\end{aligned}
$$

In every row $f=-\chi\,d_2d_3\,dx^2\wedge dx^3$ ($d_2,d_3$ the last two diagonal entries), which is closed and source-free; $G^\mu{}_\nu=\operatorname{diag}(-K_R,-K_R,-K_L,-K_L)$; $T^\mu{}_\nu=\tfrac{\chi^2}2\operatorname{diag}(-1,-1,1,1)$; and (2.1) holds exactly at the stated radii (`U2:E07–E10`). The two-form sits on the $I_2$ block in every row, because $\widehat C$ lives there; only the diagonal changes. On this $a>0$ witness domain, $K_R-K_L=2a>0$, so exactly five sign pairs $(K_L,K_R)$ occur and the five rows cover the whole $\Lambda_e$ line (`U2:E11`). As for $\Pi$ above, none of these charts is unimodular. The polar charts are singular on the axis, the $R^{1,1}$ and $\mathbb R^2$ charts are global, and the flux integer $n=2q\chi r_2^2$ of `U2:E04` is defined only where the plane factor is a compact $S^2$.

The electric and magnetic placements ($F=\chi e^0\wedge e^1$ and $\chi e^2\wedge e^3$) are different two-forms with the same trace-free stress (`MR#19`). The duality turn $f\mapsto\cos\alpha\,f+\sin\alpha\,{\star}f$ leaves $T[f]$ unchanged (`CARRIED[Unified Field Theory, version 1.0 of 2 December 2026 (unified_field_theory_11.tex in this bundle), K1–K5]`); Rainich's converse is `EXTERNAL[Rainich 1925]`.

### 2.4 Witness B: a non-homogeneous null wave

$$
g_{\rm pp}=-2\,du\,dv+dX^2+dy^2-\kappa q(u)^2y^2\,du^2,\qquad F_{\rm pp}=q(u)\,du\wedge dy .
$$
`EXACT` [`MR#26–27, 29`], `CHART` [`MR#28`]: $\det g_{\rm pp}=-1$, $R_{\mu\nu}=\kappa q^2\delta^u_\mu\delta^u_\nu$, $T_{\mu\nu}=q^2\delta^u_\mu\delta^u_\nu$ with $T=0$, and (2.1) holds with $\Lambda=0$ for arbitrary $q(u)$; $F_{\rm pp}$ satisfies (2.2a). A flat term $a\,\varrho^{-1}dX$ in the potential changes neither $F$, $T$, nor the curvature; a physical holonomy from it is `IF[declared loop, connection, representation, comparison]`.

### 2.5 Signature display map

`EXACT` [`EH:E24–E25`]. The map $g\mapsto-g$ leaves the Christoffel symbols, the Ricci tensor and the Einstein tensor (lower indices) unchanged, and flips $R$ and the sign of $\Lambda g$. The scalar stress read from the $(-,+,+,+)$ and $(+,-,-,-)$ displays agrees as a lower-index tensor, and $\Lambda_e=\Lambda+\kappa V_{\rm vac}$ is the same in both.

### 2.6 Noether and Bianchi interface

`EXACT` [`U2:N01`]: on Witness A′, $\nabla_\mu G^\mu{}_\nu=0$ and $\nabla_\mu T^\mu{}_\nu=0$. For the declared $g$-metric action, gauge and diffeomorphism invariance enter at their ordinary jurisdiction:
$$
D\mathcal F=0,\qquad D{\star}_g\mathcal F={\star}_gJ,\qquad \nabla_\mu T^{\mu\nu}=0 \quad\text{`IF[EOM, boundary terms]`}.
\tag{2.4}
$$
`EXTERNAL[Noether 1918; Bianchi 1902]`. This closes the ordinary $g$-metric conservation interface. It does not close root-frame stress descent or a self-sourced solution (§8.3).

### 2.7 Hodge, Gauss and flux interface

An orientation and the coframe-read metric supply ${\star}_g$. The local-to-global sequence is
$$
F\ \xrightarrow{\ dF=0\ }\ [F]_{\rm dR}\ \xrightarrow{\ \mathrm{Spin}^c\ \text{patch data}\ }\ \frac q{2\pi}\int_{S^2}F=n\in\mathbb Z .
\tag{2.5}
$$
`EXACT` [`U2:E04–E05`] on Witness A′ with the declared orientation: $\int_{S^2}F=4\pi\chi r_2^2$ (and $\int_{S^2}|F|=4\pi|\chi|r_2^2$), so $n=2q\chi r_2^2$; the sphere factor has $K=r_2^{-2}$ and $\int K\,dA=4\pi=2\pi\chi_{\rm Euler}(S^2)$. The global statement is `IF[global]` (I7). Hodge decomposition needs its own global hypotheses (`EXTERNAL[Hodge 1941]`); the core uses only the form, orientation, bundle and flux offices.

`EXACT` [`U2:E12`] on the rows with an $S^2$ factor. There $r_2^{-2}=\Lambda_e+a$ with $a=\kappa\chi^2/2$ (§2.3), and $n=2q\chi r_2^2$ makes $x=r_2^{-2}$ satisfy
$$
\frac{\kappa n^2}{8q^2}\,x^2-x+\Lambda_e=0 .
\tag{2.6}
$$
Real solutions exist exactly when $\kappa n^2\Lambda_e\le2q^2$, and at $\Lambda_e=0$ the radius is $r_2^2=\kappa n^2/(8q^2)$. On a flux-quantized sphere the vacuum constant $\Lambda_e$ is therefore measured against $q^2/\kappa$, and the dimensionless combination is $\kappa n^2\Lambda_e/q^2$. `IF[global]` (I7). Reading $q^2$ as the fine-structure constant is a `CONVENTION GATE` (units of $F$ and $q$). Letting it drift needs couplings that are fields of an action; (8.1) carries them as constants, so that passage is `APERTURE[new; searched: Unified Field Theory v4.0]`.

---

## 3. Dirac on the carrier

### 3.1 Equation and Hamiltonian form

With $\{\gamma^A,\gamma^B\}=2\eta^{AB}$, $\eta=(-,+,+,+)$:
$$
\mathcal L_\psi=\bar\psi\,(\gamma^\mu D_\mu-m)\,\psi,\qquad \bar\psi=\psi^\dagger\beta,\qquad (\gamma^\mu D_\mu-m)\psi=0 .
\tag{3.1}
$$
`EXACT` [`U2:D01–D04`, `MR#30–32`, `EH:E26`]. The matrices $\gamma^0=i\beta$, $\gamma^i=i\beta\alpha_i$ are the complex Dirac realization (the genuinely real Clifford matrices are the $\Gamma_a$ of §3.3). The Clifford relations hold; $\gamma^{\mu\dagger}\beta=-\beta\gamma^\mu$ (so the action is real up to a total derivative); the equation is $i\partial_t\psi=(\alpha\!\cdot\!p+\beta m)\psi$; $H^2=(p^2+m^2)I$ with two eigenvalues $\pm\sqrt{p^2+m^2}$ of multiplicity two. The form $(i\gamma^\mu D_\mu-m)\psi=0$ has the tachyonic mass shell under this Clifford sign and belongs to $\{\gamma,\gamma\}=-2\eta$ or $(+,-,-,-)$.

### 3.2 Chirality

$\gamma_5=i\gamma^0\gamma^1\gamma^2\gamma^3$, $P_{L,R}=\tfrac12(1\mp\gamma_5)$. `EXACT` [`U2:D05–D08`]: $\gamma_5^2=I$, $\gamma_5$ is Hermitian and anticommutes with every $\gamma^\mu$; $P_L,P_R$ are complementary rank-two projectors; $\gamma^\mu P_L=P_R\gamma^\mu$. Consequently
$$
\bar\psi\gamma^\mu\psi=\bar\psi_L\gamma^\mu\psi_L+\bar\psi_R\gamma^\mu\psi_R,\qquad
\bar\psi\psi=\bar\psi_L\psi_R+\bar\psi_R\psi_L,
$$
the kinetic term and gauge coupling are chirality-blind, the mass term couples the two chiralities, and $\bar\psi_u\gamma^\mu(1-\gamma_5)d=2\bar\psi_u\gamma^\mu P_Ld$ is purely left-handed. When the two chiral sectors carry different gauge connections, the covariant derivative is
$$
D_\mu=D^L_\mu P_L+D^R_\mu P_R ,
\tag{3.2}
$$
with the connection on each sector read from the table of §5.1; weak $SU(2)_L$ acts on the left sector only. The field-by-field form is a `CONVENTION GATE` (§8.1). A two-component $\sigma$-matrix display is `ADAPTER` not constructed here; nothing below uses it.

### 3.3 The Clifford algebra inside the root

$$
\Gamma_0=C_1\otimes I,\quad \Gamma_1=H\otimes I,\quad \Gamma_2=-S\otimes H,\quad \Gamma_3=-S\otimes S .
$$
`EXACT` [`U2:D10–D12`]. These are real $4\times4$ matrices with $\{\Gamma_a,\Gamma_b\}=2\eta_{ab}$, $\eta=\operatorname{diag}(-1,1,1,1)$. Further $\Gamma_0\Gamma_1=-S\otimes I$, $\Gamma_2\Gamma_3=I\otimes C_1$, and the volume element $w=\Gamma_0\Gamma_1\Gamma_2\Gamma_3=-S\otimes C_1$ has $w^2=-I$. The real matrices commuting with all four are the multiples of $I$, so a charge phase acts on the complexified spinor. Squaring the Dirac operator with $[D_a,D_b]=iq f_{ab}$ gives the Pauli term $\tfrac12f_{ab}\Gamma^a\Gamma^b=2\operatorname{rep}(\chi J_\Sigma)$, twice the spinor generator of the field's own turn, with $e^{2\pi\operatorname{rep}J_\Sigma}=-I$. This is the tree-level, minimal Dirac read $g=2$ of the Pauli bivector; it is not a radiative QED anomalous-moment prediction. The carried form is `CARRIED[Unified Field Theory, version 1.0 of 2 December 2026 (unified_field_theory_11.tex in this bundle), K15–K20]`; the checks above replay it.

### 3.4 Curved space, spin lift, double cover

$$
\Big[\hbar c\,\gamma^\mu\big(\partial_\mu+\tfrac14\omega^{\rm LC}_{\mu AB}\gamma^A\gamma^B-\tfrac{iq}{\hbar c}A_\mu\big)-mc^2\Big]\psi=0 .
\tag{3.3}
$$
`ADAPTER` on $g$ through $\Pi_\alpha$: $\Pi_\alpha\to g\to\operatorname{Cl}(T^*M,g)\to(S,\gamma,\nabla)$. `EXACT` [`U2:D09`, `MR#33`]: the spatial rotor $\exp(\tfrac\theta2\gamma^2\gamma^3)$ lifts a rotation by $\theta$ and at $\theta=2\pi$ equals $-I$. The oriented, time-oriented Spin$^c(3,1)$ lift and its determinant line are `IF[global]` (I7).

### 3.5 Charged Dirac field on Witness A′

`EXACT` [`MR#44`, `U2:E04`]. With orientation $-d\vartheta\wedge d\varphi$, $\int_{S^2}F=4\pi\chi r_2^2$, and a charge-$q$ field is single-valued on two patches exactly when
$$
n=2q\chi r_2^2\in\mathbb Z .
\tag{3.4}
$$
`CARRIED[Unified Field Theory, version 1.0 of 2 December 2026 (unified_field_theory_11.tex in this bundle), K23–K26]`: for $q\chi>0$ the sphere operator has $n$ zero modes of one chirality, and the levels $k=1,2$ have $\mu^2r^2=k(k+n)$ with the counts $n+2$ and $n+4$; the plane then carries a Dirac field of mass $M^2=m^2+\mu^2$. The general spectrum $k(k+n)/r^2$ is the monopole-harmonic result (`EXTERNAL[Wu–Yang 1976]`). This is a test Dirac field on the Einstein–Maxwell background of (2.2a); its own current $j$ is not fed back, so the background does not solve (2.2b) with that source.

### 3.6 Source of gravity

The Dirac stress tensor in the root frame and the self-sourced Einstein–Maxwell–Dirac system are `APERTURE[new; searched: Unified Field Theory v4.0, §3.6 and §8.3 rows O-22 and O-14; Unified Field Theory, version 1.0 of 2 December 2026 (unified_field_theory_11.tex in this bundle), field realization; Einstein-Dirac-Higgs-Yukawa standard-form record v0.1 (edhy_check.py in this bundle)]`. The ordinary $g$-metric Dirac stress (symmetric stress formula and its on-shell conservation) is `EXTERNAL[standard]` and ready to import, separately from root-frame descent.

---

## 4. The weak frame

$$
T_1=\tfrac12\Omega,\qquad T_2=\tfrac i2H,\qquad T_3=\tfrac i2S .
$$
`EXACT` [`U2:W01–W05`, `EH:E01–E04`]:

- $[T_a,T_b]=\epsilon_{abc}T_c$, $-2\operatorname{tr}(T_aT_b)=\delta_{ab}$, all $T_a$ anti-Hermitian.
- The unitary $U=(2+\Phi)^{-1/2}\begin{pmatrix}-i&i\Phi\\ \Phi&1\end{pmatrix}$ satisfies $UT_aU^{-1}=-\tfrac i2\sigma_a$, with the intertwiner unique up to phase:
$$
\mathfrak{su}(2)_{\rm root}\ \xrightarrow{\ \text{exact local coordinate/representation adapter}\ }\ \mathfrak{su}(2)_L .
\tag{4.1}
$$
- $\Omega T_a^*\Omega^{-1}=T_a$ with $\Omega=i\sigma_2$: $\Omega$ is the pseudoreality tensor of $\widetilde\Phi=\Omega\Phi^*$.
- The Higgs vacuum representative $\psi_0=(\Phi,1)^{\mathsf T}$ is the $\Phi$-eigenline of $Q$, satisfies $S\psi_0=\psi_0$, and is sent by $U$ to $(0,\sqrt{2+\Phi})^{\mathsf T}$, the standard neutral vacuum direction (`CHART`; its physical radial value $v/\sqrt2$ remains I5).

`EXACT` [`U2:W04`, `EH:E05–E06`]: the centralizer of $\mathfrak{su}(2)$ in $\mathfrak u(2)$ is one-dimensional (the central line $Z_0=-iI$), and the invariant forms on $\mathfrak{su}(2)\oplus\mathfrak u(1)$ form a two-parameter family $\operatorname{diag}(a,a,a,b)$. Hypercharge is therefore independent data, and $\tan\theta_W=g_1/g_2$ is not selected by the root (`DECLARED`, I5).

The physical weak gauge choice $SU(2)_L$, its action on the field content, the couplings and the hypercharge are `DECLARED` (I4, I5).

---

## 5. The electroweak sector

### 5.1 Representation content (`DECLARED`, I4)

| Field | $SU(3)_c$ | $SU(2)_L$ | $Y$ (doubled units) |
|---|---|---|---|
| $Q_L$ | $\mathbf3$ | $\mathbf2$ | $1/3$ |
| $u_R$ | $\mathbf3$ | $\mathbf1$ | $4/3$ |
| $d_R$ | $\mathbf3$ | $\mathbf1$ | $-2/3$ |
| $L_L$ | $\mathbf1$ | $\mathbf2$ | $-1$ |
| $e_R$ | $\mathbf1$ | $\mathbf1$ | $-2$ |
| $\Phi$ | $\mathbf1$ | $\mathbf2$ | $1$ |

Fifteen Weyl components per generation, three generations (`DECLARED`).

### 5.2 Hypercharge from Yukawa invariance and anomaly cancellation

`EXACT` [`U2:Y01–Y06`, `EH:E13–E14`]. Given the representations, invariance of the three Yukawa terms together with the $[SU(2)]^2U(1)$ and gravitational–$U(1)$ conditions fixes
$$
(Y_Q,Y_u,Y_d,Y_L,Y_e;Y_\Phi)=c_Y\,(1,4,-2,-3,-6;3)
$$
up to the scale $c_Y$. On that line the coefficients of $[SU(3)]^2U(1)$, $[SU(2)]^2U(1)$, gravitational, and $U(1)^3$ anomalies all vanish, and the number of $SU(2)$ doublets, $3+1=4$, is even (Witten's global condition, `EXTERNAL[Witten 1982]`). Anomaly cancellation alone leaves the cubic $18\,Y_Q(2Y_Q+Y_d)(4Y_Q-Y_d)$, that is three branches; Yukawa invariance keeps the line $Y_d=-2Y_Q$ and forces every hypercharge to zero on the other two. The receipt `EH:E13` solves the same conditions with the three singlets written as left-handed conjugates ($u^c,d^c,e^c$), so it prints $(1,-4,2,-3,6;3)$; the two lines differ by that conjugation ($Y\to-Y$ on $u_R,d_R,e_R$) only. Among the bilinears $\bar L\,\Phi^{(\sim)}R$ with matching color, exactly three are hypercharge-neutral: $\bar Q\Phi d_R$, $\bar Q\widetilde\Phi u_R$, $\bar L\Phi e_R$.

The exact result is a hypercharge *ratio* line. With the selected normalization $c_Y=1/3$ (`DECLARED`) and $Q_{\rm em}=T_3+Y/2$, `EXACT` [`U2:Y04–Y05`]: $u:\tfrac23$, $d:-\tfrac13$, $\nu:0$, $e:-1$, $\Phi^+:+1$, $\Phi^0:0$; left and right components of each Dirac field carry equal charge; the proton ($uud$) has charge $+1$, the neutron ($udd$) is neutral, and hydrogen is neutral. These ratios follow from the representations and the two conditions above. Absolute charge quantization also needs a compact $U(1)$ and a global quotient (§6.4).

### 5.3 Higgs potential, vacuum, spectrum

$\mathrm{SU}(2)$ is transitive on each sphere $\Phi^\dagger\Phi=\text{const}$ (`U2:H01`, explicit element sending $\Phi$ to $(0,|\Phi|)^{\mathsf T}$), and the $SU(2)\times U(1)$-invariant polynomials in a doublet of degree $1,2,3,4$ form spaces of dimension $0,1,0,1$ (`U2:H02`). Hence, with renormalizability (`EXTERNAL[criterion]`), the general potential is
$$
V(\Phi)=-\mu^2\Phi^\dagger\Phi+\lambda(\Phi^\dagger\Phi)^2 \quad(\text{up to a constant}).
\tag{5.1}
$$
`EXACT` [`U2:H03`, `EH:E12`]: with $\Phi_{\rm vac}=(0,v/\sqrt2)^{\mathsf T}$, $v^2=\mu^2/\lambda$, and
$$
V(h)=V_{\rm vac}+\lambda v^2h^2+\lambda vh^3+\tfrac\lambda4h^4,\qquad V_{\rm vac}=-\tfrac{\lambda v^4}{4},\qquad m_h^2=2\lambda v^2=2\mu^2 .
$$
The stabilizer of $\Phi_{\rm vac}$ is generated by $Q_{\rm em}=\operatorname{diag}(1,0)$ (`EH:E07`).

`EXACT` [`U2:H04–H07`, `EH:E10–E11`]. $(D\Phi_{\rm vac})^\dagger(D\Phi_{\rm vac})=\tfrac{v^2}8\big[g_2^2(W_1^2+W_2^2)+(g_2W_3-g_1B)^2\big]$; the gauge-boson mass-square matrix on $(W_1,W_2,W_3,B)$ has rank three, with the photon direction $(0,0,g_1,g_2)$ in its kernel and eigenvalues $\tfrac{g_2^2v^2}4$ (twice) and $\tfrac{(g_2^2+g_1^2)v^2}4$. The rotation $R_W=e^{-\theta_W\Omega}=\begin{pmatrix}c&-s\\s&c\end{pmatrix}$, $\tan\theta_W=g_1/g_2$, takes $(W_3,B)$ to $(Z,A_{\rm em})$ and the neutral block to $\operatorname{diag}(m_Z^2,0)$:
$$
\begin{pmatrix}Z\\A_{\rm em}\end{pmatrix}=\begin{pmatrix}\cos\theta_W&-\sin\theta_W\\ \sin\theta_W&\cos\theta_W\end{pmatrix}\begin{pmatrix}W^3\\B\end{pmatrix},
\qquad
m_W=\tfrac{g_2v}2,\quad m_Z=\tfrac v2\sqrt{g_2^2+g_1^2},\quad m_A=0,\quad m_W=m_Z\cos\theta_W,\quad e=g_2\sin\theta_W=g_1\cos\theta_W .
\tag{5.2}
$$
The relation $m_W=m_Z\cos\theta_W$ (tree-level $\rho=1$) and the masslessness of the photon follow from the content of §5.1 and the vacuum; $g_2$, $g_1$, $v$ are inputs (I5).

*Residual electromagnetic adapter.* In the broken vacuum and the residual Abelian, pure-photon sector, $F_{\rm em}=dA_{\rm em}$. The identification
$$
F_{\rm em}=f
\tag{5.3}
$$
of a selected background with the coframe two-form is a `DECLARED` electromagnetic adapter. It is not a root derivation of every electromagnetic configuration.

### 5.4 Yukawa terms and fermion masses

$$
\mathcal L_Y=-\bar Q_LY_d\Phi d_R-\bar Q_LY_u\widetilde\Phi u_R-\bar L_LY_e\Phi e_R+\text{h.c.},\qquad \widetilde\Phi=\Omega\Phi^* .
\tag{5.4}
$$
`EXACT` [`U2:Y06`, `U2:D14`, `EH:E09`, `MR#42–43`]. The three terms are hypercharge neutral; $\widetilde\Phi_{\rm vac}=(v/\sqrt2,0)^{\mathsf T}$ puts the vacuum in the up slot; at the vacuum $\mathcal L_Y=-m_f\bar\psi\psi$ with $m_f=y_fv/\sqrt2$, which is the Dirac mass term of (3.1). The mass bilinear is $\bar\psi_L\psi_R+\bar\psi_R\psi_L$ with no $LL$ or $RR$ part. The action therefore contains $+\mathcal L_Y$ (§8.1); the coefficient $-1$ would give $+m_f\bar\psi\psi$. The Yukawa matrices $Y_{u,d,e}$ are inputs (I5).

### 5.5 Vacuum energy and $\Lambda_{\rm eff}$

`EXACT` [`EH:E17`, `E19`, `MR#41`]. For a covariantly constant vacuum, $T^{\Phi}_{\mu\nu}=-V_{\rm vac}\,g_{\mu\nu}$ has no trace-free part, and (2.1) becomes the same equation with
$$
\Lambda_e=\Lambda+\kappa V_{\rm vac},\qquad V_{\rm vac}=-\tfrac{\lambda v^4}{4},
$$
which enters (2.3). The magnitude of $\Lambda_e$ against observation is `EXTERNAL[measured]`.

### 5.6 Phase–Higgs coordinate

Let $\rho_{\rm ph}(x,y)=x+iy$, $\iota_+(z)=(z,0)^{\mathsf T}$, $U^H_\theta=\operatorname{diag}(e^{i\theta},1)$. `EXACT` [`MR#38–39`]: $\rho_{\rm ph}(C_1q)=i\rho_{\rm ph}(q)$ and
$$
U^H_\theta\,\iota_+\rho_{\rm ph}=\iota_+\rho_{\rm ph}\,e^{\theta C_1}.
\tag{5.5}
$$
The real turn $C_1$ winds the charged Higgs coordinate, fixes the neutral vacuum and the Higgs modulus, and rotates the degenerate charged-$W$ plane while commuting with the mass matrix. A physical Bohm–Aharonov holonomy is `IF[declared connection, loop, phase comparison]`.

### 5.7 Flavor census

`EXACT` [`U2:F01–F03`, `EH:E16`]. Three $3\times3$ complex Yukawa matrices carry 54 real parameters; the flavor symmetry $U(3)^5$ has 45 generators, of which 4 remain unbroken ($U(1)_B\times U(1)_{e,\mu,\tau}$), leaving $54-41=13$: six quark masses, three mixing angles, one phase, three charged-lepton masses. The CKM matrix has $9-5=4$ parameters. The minimal register is $13+3+2+1=19$; a Dirac-neutrino extension gives 26 and a Majorana extension 28.

### 5.8 Neutrinos

The minimal register has no right-handed neutrino and no renormalizable neutrino Yukawa term. The carrier of neutrino mass is `APERTURE[new; searched: Unified Field Theory v4.0, §5 and §8.3 row O-27; Einstein-Dirac-Higgs-Yukawa standard-form record v0.1 (edhy_check.py in this bundle)]`. Standard carriers are available as `EXTERNAL` choices: a right-handed singlet with a Dirac term (26 parameters), or the unique dimension-five operator of the minimal field content, of the form $LL\Phi\Phi$ (`EXTERNAL[Weinberg 1979]`; 28 parameters). This paper selects none; one packet with its mixing observables is the closure (§8.3).

---

## 6. Color and Yang–Mills

### 6.1 Gauge ledger

`CARRIED[Root-to-Physics Composition Continuation 011, entry 011f / S-03, root-aware gauge/matter trunk; proofs/GaugeMatterTrunk011f.lean, index proofs/011_ROOT_TO_PHYSICS_INDEX.md; and QFT + Standard Model + Electroweak + QCD: Field-Source Ownership, Constrained Dynamics, Control, and Receipt v0.1, 28 August 2026, §D, The 28-Seam Color-Bracket Adapter; papers/09 QFT_STANDARD_MODEL_ELECTROWEAK_QCD_Field_Source_Ownership_v0_1.md]`, with the color-bracket adapter audit verdict ADMIT recorded by the author: $\mathfrak{su}(3)\oplus\mathfrak{su}(2)\oplus\mathfrak u(1)$ has dimension $8+3+1=12$; the alternating-pair carrier has dimension $\binom{12}2=66$ with bracket image of dimension 11 and kernel 55; the electroweak block maps $\binom42=6\to3$ and the color block $\binom82=28\to8$ with kernel 20. The arithmetic is replayed (`U2:G01`); the bracket images are carried (`EH:E22`, numeric rank on exact generators).

### 6.2 Entry of the root into color

`CARRIED[QFT + Standard Model + Electroweak + QCD: Field-Source Ownership, Constrained Dynamics, Control, and Receipt v0.1, 28 August 2026, §D, The 28-Seam Color-Bracket Adapter; papers/09 QFT_STANDARD_MODEL_ELECTROWEAK_QCD_Field_Source_Ownership_v0_1.md]`: there is a proper inclusion $\beta_c:\mathfrak{su}(2)\hookrightarrow\mathfrak{su}(3)_c$, with $\dim\operatorname{im}\beta_c=3<8$; five color directions remain native to $\mathfrak{su}(3)$. The root supplies the compact $\mathfrak{su}(2)$ exactly (§4), and it enters $\mathfrak{su}(3)_c$ as a three-dimensional subalgebra; the remaining five directions, the full connection and the matter carrier are `APERTURE[new; searched: Unified Field Theory v4.0, §6.2; QFT + Standard Model + Electroweak + QCD: Field-Source Ownership, Constrained Dynamics, Control, and Receipt v0.1, 28 August 2026, §D; papers/09 QFT_STANDARD_MODEL_ELECTROWEAK_QCD_Field_Source_Ownership_v0_1.md]`.

### 6.3 Yang–Mills action

$$
\mathcal L_{\rm gauge}=-\tfrac14\mathcal F^A_{\mu\nu}\mathcal F^{A\mu\nu}-\tfrac14W^a_{\mu\nu}W^{a\mu\nu}-\tfrac14B_{\mu\nu}B^{\mu\nu}\ \ (+\ \theta\text{-terms}).
\tag{6.1}
$$
`DECLARED` (I4), on $g$ through the metric passage (§1.4). The $\theta$ terms are the topological invariants $\operatorname{tr}\mathcal F\wedge\mathcal F$; $\bar\theta_{\rm QCD}$ is one of the 19 inputs (I5).

The eigenvalues $\Phi$ and $1-\Phi=-\Phi^{-1}$ of $Q$ enter no coupling here. A coupling from them is `APERTURE[new; searched: Unified Field Theory v4.0]`: it needs a representation of the gauge group, a connection and curvature, an action with a coupling, a gauge-invariant observable, and a receipt.

### 6.4 Global quotient and charge scope

`EXACT` [`U2:G02`, `EH:E15`]: $k=(e^{2\pi i/3},-1,e^{i\pi/3})$ in $\mathbb Z_3\times\mathbb Z_2\times U(1)$-torsion acts trivially on $Q_L,u_R,d_R,L_L,e_R,\Phi$ and has order 6. The global group is therefore at most $(SU(3)\times SU(2)\times U(1))/\Gamma$ with
$$
\Gamma\le\mathbb Z_6\quad\text{an external global choice}
\tag{6.2}
$$
(`EXTERNAL[convention / measurement of allowed charges]`). The kernel computed here does not select $\Gamma$.

### 6.5 Strong–weak joint

The charged current $J^\mu_{ud}=\bar u\gamma^\mu(1-\gamma_5)d$ is an $SU(3)_c$ singlet whose matrix element retains QCD response (the chirality structure is `U2:D08`). `CARRIED[QFT + Standard Model + Electroweak + QCD: Field-Source Ownership, Constrained Dynamics, Control, and Receipt v0.1, 28 August 2026, §G, The Neutron Beta-Decay Cross-Sector Receipt; papers/09 QFT_STANDARD_MODEL_ELECTROWEAK_QCD_Field_Source_Ownership_v0_1.md]`: the traversal from the action through this current to $n\to p+e^-+\bar\nu_e$, with the arithmetic $Q=1.29333236-0.51099895=0.78233341$ MeV replayed in `EH:E23`.

### 6.6 Frontiers

Rigorous four-dimensional continuum Yang–Mills with a positive mass gap is `EXTERNAL[Jaffe and Witten, Clay Millennium problem]`; this is not a gluon mass term. The smallness of $\bar\theta_{\rm QCD}$ is `EXTERNAL[measured bound]`.

---

## 7. Classical offices

Each lineage below enters at one office and no other.

| Lineage | Office here | Receipt |
|---|---|---|
| Euclid | Geometric construction: the Euclidean plane $I_2$ in $\widehat\eta$, the diagonalization $N$, Pythagorean $\sum x_i^2$ | `U2:R05` |
| Euler | Exact finite turns and transport: $U_\theta=\cos\theta\,I+\sin\theta\,C_1$ and the recognition step; the address $137\iota+4s$ | `U2:R06–R07` |
| Gauss | Curvature, divergence, flux, global charge: $K=r_2^{-2}$, $\int K=4\pi$, $\nabla\!\cdot\!E=q\psi^\dagger\psi$, $n=2q\chi r_2^2$ | `U2:E04–E05, D13` |
| Riemann | Metric and curvature of $g$: Ricci, Einstein tensor, $\mathrm{AdS}_2\times S^2$; the reader relation is carried | `U2:E02–E03`; `CARRIED[Unified Field Theory, version 1.0 of 2 December 2026 (unified_field_theory_11.tex in this bundle), the reader]` |
| Hodge | ${\star}_g$, $d{\star}F={\star}j$, the form-to-flux sequence (2.5) | §2.1, §2.7 |
| Noether | Symmetry to current and stress: $\nabla_\mu G^\mu{}_\nu=0$, $\nabla_\mu j^\mu=0$, (2.4) | `U2:N01–N02` |

### 7.1 Recognition and address

`EXACT` [`U2:R06`]. For $U_\theta=\cos\theta\,I+\sin\theta\,C_1$: $U_\theta^{\mathsf T}GU_\theta-G=GM_\theta$ with $M_\theta=(\cos2\theta-1)I+\sin2\theta\,C_1$ and $\det M_\theta=4\sin^2\theta$. Since $G$ is invertible, the difference vanishes exactly when $\sin\theta=0$, that is $\theta\in\pi\mathbb Z$. The step $U_\pi=-I$ keeps $G$, keeps every line, and retains a difference ($\Delta_v=-2v$); §9.3 types this as the root-plane/coframe return, separate from the spinorial central lift of §3.4.

`EXACT` [`U2:R07`]. $137$ is prime, $137\equiv1\pmod 4$, and $(\iota,s)\mapsto137\iota+4s$ is a bijection $\mathbb Z/4\oplus\mathbb Z/137\to\mathbb Z/548$ with $\iota\equiv n\pmod4$. The finite reader $\rho_t(\lambda)=e^{(t\lambda/2)C_1}$ with phase return and axial advance typed separately is `CARRIED[Unified Field Theory, version 1.0 of 2 December 2026 (unified_field_theory_11.tex in this bundle), the reader and the address]`.

### 7.2 Bounded reader interface

The read (R) itself is typed in §9; this section keeps the measurement interface downstream of it.

A measurement is a map $\rho\mapsto(\Pr_\rho(B),\rho_B)$: a probability record with a conditional returned state; the admitted instrument declares the read seam (`EXTERNAL[standard quantum measurement]`). Its construction from the finite reader and the field content is `APERTURE[new; searched: Unified Field Theory v4.0, §7.2; Quantum Mechanics + Measurement + Dirac: Field-Source Ownership, Control, Return, and Refusal v0.1, 28 August 2026, papers/08 QUANTUM_MECHANICS_MEASUREMENT_DIRAC_Field_Source_Ownership_v0_1.md]`. The finite helicity and reader algebra on the boundary carrier is checked (`CARRIED[Ultraviolet Fixed-Point Closure: Gaussian Carrier and Minimum TT Reader v0.6, 25 September 2026; papers/Ultraviolet_Fixed_Point_Closure_Minimum_TT_Reader_v0_6 (1).md]`); the concrete overlap $\beta_\pm(\mathfrak P_{\rm TT})\ne0$ is `OPEN-OVERLAP[Ultraviolet Fixed-Point Closure: Gaussian Carrier and Minimum TT Reader v0.6, 25 September 2026; papers/Ultraviolet_Fixed_Point_Closure_Minimum_TT_Reader_v0_6 (1).md]`.

`EXACT` [`U2:B01–B03`]. On the root plane $\mathsf A_0=H$ and $\mathsf A_1=S$ are dichotomic with $HS=C_1=-SH$; with $\mathsf B_0=(H+S)/\sqrt2$ and $\mathsf B_1=(H-S)/\sqrt2$ the CHSH operator (`EXTERNAL[Clauser, Horne, Shimony and Holt 1969]`) is
$$
\mathcal X=\mathsf A_0\otimes\mathsf B_0+\mathsf A_0\otimes\mathsf B_1+\mathsf A_1\otimes\mathsf B_0-\mathsf A_1\otimes\mathsf B_1=\sqrt2\,(H\otimes H+S\otimes S)=\tfrac{\sqrt2}{5}\Xi,\qquad \Xi=G\otimes G+(2Q-I)\otimes(2Q-I),
$$
an integer matrix over $\sqrt2/5$. Then $\Xi^2=50(I+C_1\otimes C_1)$, $\mathcal X^2=4(I+C_1\otimes C_1)$, $\mathcal X^4=8\mathcal X^2$ and $\operatorname{spec}\mathcal X=\{-2\sqrt2,0,0,2\sqrt2\}$; $8I-\mathcal X^2=4(I-C_1\otimes C_1)\ge0$, so $\|\mathcal X\|\le2\sqrt2$; and on $(1,0,0,1)/\sqrt2$ the expectation is $2\sqrt2$. This is the Tsirelson value for orthogonal settings (`EXTERNAL[Tsirelson 1980]`), attained. It is the algebra of two settings on a two-dimensional carrier: the state, the instruments and the Born rule are as above.

### 7.3 Companions outside this paper

Each needs its own carrier before admission; none is a term of the action above.

| Companion | Material | Required carrier |
|---|---|---|
| Field to measurement | Bell | state, settings, outcome algebra, instruments, Born rule; the root-pair CHSH algebra is `U2:B01–B03` (§7.2) |
| | Read equation | declared state, instrument, returned record, update law |
| | Mechanical eye | optical field, transduction, sensor and nerve carrier, calibration, record channel |
| | Wittgenstein | picture and rule use; typed in §9.5, semantic and not a field term |
| | Gödel–Rosser | proof-relation horizon of a formal reader; typed in §9.5, metatheory and not a force |
| Field to thermodynamics and life | Boltzmann | species, ensemble, measure on the fiber of a coarse read, temperature (§9.5) |
| | Mitochondria | ions, activities, membrane law, molecular machinery, electromagnetic potential |
| | DNA | nucleotides, duplex chemistry, polymerases, ATP work, molecular state variables |
| | Darwin / Sapolsky | variables, interventions, selection dynamics, empirical receipts |
| | Body | anatomical, chemical, neural and feedback carriers |
| Field to experience and computation | Mozart, AlphaZero, minimum flow, Magnus | score/performance/listener model; environment, policy, objective, benchmark; canonical equation and observable; canonical source and office |

The Linear Infinity records carry Hodge/de Rham, Noether and Bell constructions whose cited verifier scripts are not in this bundle (`APERTURE[new; searched: the six files of this bundle]`); they are recovered and hash-pinned before they are presented as receipts of this paper. No biological or experiential object is identified here with $C_1$, $G$ or $\Phi$.

---

## 8. The assembled action and the closure ledger

### 8.1 Action

$$
\mathcal S[\Pi_\alpha,A,\psi,\Phi]=\int d^4x\sqrt{-g}\Big[\frac{R-2\Lambda}{2\kappa}
-\tfrac14\mathcal F^2-\tfrac14W^2-\tfrac14B^2
-g^{\mu\nu}(D_\mu\Phi)^\dagger D_\nu\Phi-V(\Phi)
+\mathcal L^{\rm chiral}_{\rm ferm}+\mathcal L_Y\Big],
\qquad g=\Pi_\alpha^{\mathsf T}\widehat\eta\Pi_\alpha .
\tag{8.1}
$$
The fermion term is
$$
\mathcal L^{\rm chiral}_{\rm ferm}=\sum_{\rm fields}\bar\psi\gamma^\mu D_\mu\psi,\qquad D_\mu=D^L_\mu P_L+D^R_\mu P_R,\qquad \bar\psi=\psi^\dagger\beta,
$$
`CONVENTION GATE` / `DECLARED` shorthand: the table of §5.1 decides which connection acts on each chiral sector. The sign of $\mathcal L_Y$ is fixed by §5.4: at the vacuum $\mathcal L_Y=-m_f\bar\psi\psi$ matches the Dirac mass term. In the residual Abelian QED test sector, variation with respect to $A_{\rm em}$ gives (2.2b) with that sector's total electromagnetic current. `U2:D13` fixes the fermion-current reality and sign convention; it does not replay this Euler–Lagrange variation. The full broken-phase $W,B\to(A_{\rm em},Z)$ variation and its total current remain a `CONVENTION GATE`. The joint is `DECLARED` (I1–I5); no independent variation with respect to $\Pi$ is claimed by the shorthand, and the variation to a sourced metric equation is `EXTERNAL`.

### 8.2 Ledger

| Layer | Status | Address |
|---|---|---|
| Root, reference, coframe reads and full common stabilizer | `EXACT` | `U2:R01–R05, C01–C04` |
| Simple rank-two electromagnetic sector for every $\Pi$ | `EXACT` | `U2:C02` |
| Coframe local; global $\Pi$ | `IF[global]` | I6 |
| Unimodular condition as a coframe condition | `CHART` | `U2:C01`, `MR#8–10` |
| $G\to\widehat\eta\xrightarrow{\Pi}g$ as sole metric passage | `ADAPTER` | §1.4 |
| Conditional torsion bridge to (1.6) | `CARRIED` / `IF[torsion-free, compatible]` | §1.5 |
| Einstein equation | `EXTERNAL` | I1 |
| Source-free witnesses, equal radius and null wave | `EXACT` / `CHART` | `MR#10–29` (`MR#23–24, 28` chart-dependent) |
| $\mathrm{AdS}_2(r_1)\times S^2(r_2)$ with $\Lambda_e$ read from a coframe | `EXACT` / `IF[positive-radius domain]` | `U2:E01–E06`, §2.3, `EH:E18–E20` |
| Curvature-sign table: five rows, each its own root coframe with Einstein–Maxwell replay | `EXACT` | `U2:E06–E11`, §2.3 |
| Fermion-current reality/sign and kinematic current conservation | `EXACT` | `U2:D13, N02` |
| Residual QED variation; full broken-phase total electromagnetic current | `CONVENTION GATE` | §8.1 |
| Bianchi and stress conservation on the witness | `EXACT` | `U2:N01` |
| Noether/Bianchi on the declared action | `EXTERNAL` | (2.4) |
| Hodge, Gauss, flux integer | `EXACT` / `IF[global]` | `U2:E04–E05`, (2.5) |
| Flux-quantized sphere: radius equation (2.6) and existence bound | `EXACT` / `IF[global]` | `U2:E12`, §2.7 |
| Signature display map | `EXACT` | `EH:E24–E25` |
| Dirac carrier, mass shell, Hamiltonian form, chirality | `EXACT` | `U2:D01–D09`, `EH:E26` |
| Real Clifford algebra in the root, tree-level $g=2$ | `EXACT` | `U2:D10–D12` |
| Dirac current and Yukawa sign | `EXACT` | `U2:D13–D14` |
| Chiral covariant derivative, field by field | `CONVENTION GATE` | (3.2), (8.1) |
| Curved Dirac equation | `ADAPTER` | (3.3) |
| Charged Dirac on Witness A′: flux integer | `EXACT` | `MR#44`, `U2:E04` |
| Charged Dirac on Witness A′: zero modes, levels | `CARRIED` | `UFT-11:K23–K26` |
| Root $\mathfrak{su}(2)\to\mathfrak{su}(2)_L$ exact local adapter, $\Omega=\epsilon$ | `EXACT` / `ADAPTER` | `U2:W01–W03`, (4.1) |
| Higgs neutral vacuum direction is the $\Phi$-eigenline of $Q$ under the local adapter | `EXACT` / `CHART` | `U2:W05`, §4 |
| Hypercharge independent of the root | `EXACT` | `U2:W04`, `EH:E05–E06` |
| Higgs potential form, vacuum, gauge masses, Weinberg rotation | `EXACT` | `U2:H01–H07` |
| Residual electromagnetic adapter $F_{\rm em}=f$ | `DECLARED` | (5.3) |
| Hypercharge ratios and charge ratios | `EXACT` | `U2:Y01–Y06` |
| Global quotient $\Gamma\le\mathbb Z_6$ | `EXTERNAL` | (6.2) |
| Fine-structure reading of $q^2$ | `CONVENTION GATE` | §2.7 |
| Yukawa masses | `EXACT` | `EH:E09`, `MR#42–43` |
| $\Lambda_{\rm eff}$ shift | `EXACT` | `EH:E17–E20` |
| Phase–Higgs coordinate intertwiner | `EXACT` | `MR#38–39` |
| Physical Bohm–Aharonov holonomy | `IF[connection, loop, comparison]` | §5.6 |
| Flavor census | `EXACT` | `U2:F01–F03` |
| Common $\mathbb Z_6$ kernel | `EXACT` | `U2:G02` |
| Gauge ledger counts and bracket images | `CARRIED` | §6.1 |
| Assembled action (8.1) and its metric variation | `DECLARED` / `EXTERNAL` | §8.1 |
| Recognition step and address | `EXACT` | `U2:R06–R07` |
| Equal reads iff coframes differ by $\operatorname{Stab}$; action groupoid equivalent to the set of reads | `EXACT` | `U2:K01`, §9.1 |
| Bosonic terms of (8.1) depend on $\Pi$ only through $g$; the Dirac term under the lift | `EXACT` / `IF[spin lift]` | (8.1), §9.2 |
| Stab-valued reduced connection | `CARRIED` / `IF[torsion-free, compatible]` | §1.5, §9.2 |
| Minimum lift ($-I_2$ on coframes; $-1$ on spinors, kept apart), mirror relaxation, null-line limit, $+1$ step | `EXACT` | `U2:K02–K03`, `D09`, §9.3 |
| Pin/Spin adapter between the two $\mathbb Z_2$'s | `APERTURE[new; searched: Unified Field Theory v4.0]` | §9.3 |
| Append law and indexed retention on finite records; read, central parity and append-only record as three levels on $n$ turns; spin rotor at $2\pi n$ | `EXACT` | `U2:A01–A05`, §9.3.1 |
| Maxwell stress built from $(g,f)$ is $\operatorname{Stab}$-invariant and not invariant outside it | `EXACT` | `U2:A06`, §9.3.1 |
| Placement of O-14 as the append-only record of steps | `DECLARED` | §9.3.1 |
| $f^2=2\chi^2$ for every $\Pi$; $F_{\rm pp}^2=0$, so $F_{\rm pp}\ne F_{\rm em}$ | `EXACT` | `U2:K04`, §9.1 |
| Wittgenstein, Gödel–Rosser, Boltzmann sources | `EXTERNAL` | §9.5 |
| Horizon of a formal reader placed at the reader seam | `ADAPTER` | §9.5 |
| Boltzmann entropy of a read | `APERTURE[new; searched: Unified Field Theory v4.0]` | §9.5 |

### 8.3 What remains, typed

A row that carries an O-number is addressed by it: O-14, O-22, O-25 and O-27.

| Relation | Mark | What closes it |
|---|---|---|
| Einstein equation from the root | `EXTERNAL[Lovelock 1971]` as the form; constants $\kappa,\Lambda$ declared | Not a closure target: the form is forced on any metric by the theorem under its hypotheses; the constants are inputs. |
| Gauge algebra, representations, three generations | `DECLARED` (I4) | A selection principle for the representation content that the sources do not contain; each candidate is a separate record. |
| 19 parameters, $\kappa$, $\Lambda$ | `EXTERNAL[measured]` | Values enter as a declared parameter table; none is derived. |
| Four-component chiral action bridge and full broken-phase electromagnetic variation | `CONVENTION GATE` | Field-specific $D^L_\mu,D^R_\mu$, the Yukawa block, gauge covariance, $W,B\to(A_{\rm em},Z)$, and the total current. |
| Global $\mathrm{Spin}^c$ packet for the monopole sector | `IF[global]` | Transition functions, determinant line, orientation, Chern number, and a charge convention. |
| Ordinary $g$-metric Dirac stress | `EXTERNAL[ready to import]` | Symmetric stress formula and on-shell conservation, separate from root-frame descent. |
| Dirac stress tensor in the root frame (row O-22) | `APERTURE[new; searched: Unified Field Theory v4.0, §3.6; Unified Field Theory, version 1.0 of 2 December 2026 (unified_field_theory_11.tex in this bundle), field realization; Einstein-Dirac-Higgs-Yukawa standard-form record v0.1 (edhy_check.py in this bundle)]` | A conserved symmetric stress for (3.1) on the coframe carrier, then its descent. |
| Higgs and gauge stress for nonconstant fields in the root frame (row O-25) | `UNSEARCHED[O-25]` | The same construction for $\Phi$ and $W,B,\mathcal F$. |
| Self-sourced Einstein–Maxwell–Dirac system (row O-14) | `APERTURE[new; searched: Unified Field Theory v4.0, §3.6 and §9.3.1; Unified Field Theory, version 1.0 of 2 December 2026 (unified_field_theory_11.tex in this bundle), field realization; Einstein-Dirac-Higgs-Yukawa standard-form record v0.1 (edhy_check.py in this bundle); Language Mechanics – Formal Form 007, Memory Return: Return, Lift, Difference, and Recoverable Occurrence, 29 August 2026, §5; The Dihedral Phase Constraint: Inversion, phase closure, and the central turning lift, canonical edition 22 August 2026, §V]` | A solution or existence result with (2.1) sourced by $T_\psi$ and (2.2b), with the record $R_{n+1}=\operatorname{snoc}(R_n,r_n)$ of its steps (§9.3.1). |
| Einstein–Yang–Mills–Higgs–Dirac solution | `APERTURE[new; searched: Unified Field Theory v4.0]` | A concrete global solution with the declared content. |
| Generic rank-four electromagnetism, electromagnetic $\theta$-density, duality-rotated fields | `APERTURE[new; searched: Unified Field Theory v4.0, §1.2, the coframe read]` | A wider carrier than $\widehat C$ of rank two. |
| Neutrino mass carrier (row O-27) | `APERTURE[new; searched: Unified Field Theory v4.0, §5 and §5.8; Einstein-Dirac-Higgs-Yukawa standard-form record v0.1 (edhy_check.py in this bundle)]` | One Dirac, Majorana/Weinberg or seesaw packet, with its mixing observables. |
| Native color completion | `APERTURE[new; searched: Unified Field Theory v4.0, §6.2; QFT + Standard Model + Electroweak + QCD: Field-Source Ownership, Constrained Dynamics, Control, and Receipt v0.1, 28 August 2026, §D; papers/09 QFT_STANDARD_MODEL_ELECTROWEAK_QCD_Field_Source_Ownership_v0_1.md]` | The remaining five color directions, the connection, matter, quantization, gauge-invariant observables. |
| Global gauge group | `EXTERNAL` | A choice of $\Gamma\le\mathbb Z_6$ (6.2). |
| Varying couplings (fine-structure drift) | `APERTURE[new; searched: Unified Field Theory v4.0]` | Couplings promoted to fields of an action with their own equations, a declared units convention for $q$, and an observable. |
| Two-component Weyl display | `ADAPTER` not constructed | A declared and checked $\sigma$-matrix convention; not used above. |
| Instrument, state update and record channel downstream of the reader | `APERTURE[new; searched: Unified Field Theory v4.0, §7.2; Quantum Mechanics + Measurement + Dirac: Field-Source Ownership, Control, Return, and Refusal v0.1, 28 August 2026, papers/08 QUANTUM_MECHANICS_MEASUREMENT_DIRAC_Field_Source_Ownership_v0_1.md]` | A construction satisfying §7.2 with a declared state, instrument and Born rule. The paper stops at (R). |
| TT boundary overlap $\beta_\pm$ | `OPEN-OVERLAP[Ultraviolet Fixed-Point Closure: Gaussian Carrier and Minimum TT Reader v0.6, 25 September 2026; papers/Ultraviolet_Fixed_Point_Closure_Minimum_TT_Reader_v0_6 (1).md]` | A concrete $\mathfrak P_{\rm TT}$, response map, and explicit evaluation. |
| Linear Infinity verifier scripts | `APERTURE[new; searched: the six files of this bundle]` | Recover, replay, hash-pin. |
| Yang–Mills mass gap | `EXTERNAL[Jaffe and Witten, Clay Millennium problem]` | Not a closure target of this paper. |
| Strong-CP origin | `EXTERNAL[measured bound]` | An account of the small $\bar\theta_{\rm QCD}$. |
| Closure checker of version 1.0 of 2 December 2026, K1–K26 | `CARRIED[Unified Field Theory, version 1.0 of 2 December 2026 (unified_field_theory_11.tex in this bundle), K1–K26; the checker script is not in this bundle]` | Its attachment. |

---

## 9. The reader

Equation (R) is the whole interface between the root and the field. It has a reference $(\widehat\eta,\widehat C)$ that the root fixes, a coframe $\Pi$ that one eye writes, and a read $(g,f)$ that other eyes take. This section types that triple and stops.

### 9.1 The read has a writer and a reader

`EXACT` [`U2:K01`]. Let $\Pi,\Pi'$ be invertible and $L=\Pi'\Pi^{-1}$. For $\chi\in\mathbb R^\times$,
$$
(g',f')=(g,f)\iff L^{\mathsf T}\widehat\eta L=\widehat\eta\ \text{ and }\ L^{\mathsf T}\widehat CL=\widehat C\iff L\in\operatorname{Stab}(\widehat\eta,\widehat C)=O(G)\times SO(2).
\tag{9.1}
$$
Indeed $g'-g=\Pi^{\mathsf T}(L^{\mathsf T}\widehat\eta L-\widehat\eta)\Pi$ and $f'-f=\chi\,\Pi^{\mathsf T}(L^{\mathsf T}\widehat CL-\widehat C)\Pi$, and $\Pi$ is invertible. Three consequences follow.

- A reader recovers from $(g,f)$ exactly the coset $\operatorname{Stab}\cdot\Pi$ of the writer's coframe, and nothing finer.
- The transitions $L_{\alpha\beta}$ of I6 are the changes of coframe that no read detects; they carry the same $(g,f)$ across every overlap.
- Stab acts freely on coframes ($\Pi'=L\Pi$ fixes $L$), so the action groupoid, with coframes as objects and elements $L$ as arrows $\Pi\to L\Pi$, has trivial isotropy. It is equivalent to the discrete category on the reads that occur, and the functor $\Pi\mapsto(g,f)$ is that equivalence.

The writer's coframe and the reader's coframe are two objects of one groupoid. No object stands outside it. The reference $(\widehat\eta,\widehat C)$ and the map (R) have no content apart from coframes: every root read is carried by a local coframe. Independently declared fields keep their stated offices. For example $F_{\rm pp}$ of §2.4 is a null Maxwell field with $F_{\rm pp}^2=0$, while $f^2=2\chi^2$ for $\chi\ne0$ and every invertible $\Pi$ (`U2:K04`), so $F_{\rm pp}$ is not the declared adapter $F_{\rm em}=f$. The coframes $\Pi_\alpha$ are configuration arguments of the action (8.1); no independent Euler–Lagrange equation for $\Pi$ is claimed.

### 9.2 The action of reading

The Lagrangian is (8.1). Its bosonic metric terms ($R-2\Lambda$, the gauge kinetic terms, the Higgs kinetic term and $V$) depend on $\Pi$ only through $g=\Pi^{\mathsf T}\widehat\eta\,\Pi$, so they are unchanged under $\Pi\to L\Pi$ for every $L\in O(\widehat\eta)$ (`EXACT` for the $g$-dependence). The chiral Dirac term also needs an oriented, time-oriented $\mathrm{Spin}^c$ lift (I7), with the spinor and the spin connection transformed jointly. Under `IF[spin lift]` the statement holds for the identity component of the lifted group, and no more is claimed. The geometric dependence of the action therefore descends through the read, the object of §9.1, for the bosonic sector and for the Dirac sector under that condition. The complete action remains $\mathcal S[(g,f);A,\psi,\Phi]$, with the independently declared fields $A,\psi,\Phi$ retained. Its variation with respect to $g$ is Einstein's equation (I1), `EXTERNAL`.

`IF[torsion-free, $\widehat\eta$- and $\widehat C$-compatible reduced connection]` (§1.5): the connection that carries a reader's frame from point to point takes values in $\operatorname{Lie}\operatorname{Stab}=\operatorname{span}\{J_R,J_\Sigma\}$. The seam of §1.3 is then the place where inside identity, the reference $(\widehat\eta,\widehat C)$ and the changes of reader it cannot tell apart, meets outside reality, the field $(g,f)$ on a chart. What crosses is $g$. The reader is a coframe of the same carrier whose field it reads, and it is a configuration argument of the same action.

### 9.3 The minimum lift

`EXACT` [`U2:R06`, `K01`]. The recognition step $U_\theta$ keeps $G$ exactly at $\theta\in\pi\mathbb Z$. The step $U_\pi=-I_2$ keeps $G$, keeps every line, and differs from $I_2$ by $\Delta v=-2v$. Embedded as $(-I_2)\oplus I_2$ it is a nonidentity element of $\operatorname{Stab}$, so by (9.1) it changes the coframe and leaves every read unchanged.

`EXACT` [`U2:D09`]. The spinor $-1\in\mathrm{Spin}^+(3,1)$ is a different object. It projects to the identity on vectors, and the spatial rotor $\exp(\tfrac\theta2\gamma^2\gamma^3)$ equals it at $\theta=2\pi$ (§3.4); a spinor detects it after a $2\pi$ rotation. At its minimum a lift is a central $\mathbb Z_2$ that no read of $(g,f)$ sees: here one acts on coframes of the root plane and one on spinors. Identifying them needs a Pin/Spin adapter, `APERTURE[new; searched: Unified Field Theory v4.0]`.

### 9.3.1 The occurrence record

`EXACT` [`U2:A01–A06`]. The read of §9.1 and the two returns of §9.3 are two levels of retained resolution. A third object holds the number of returns. A record of $n$ steps is a finite sequence, and $\operatorname{snoc}(M,r)$ appends the entry $r$ at the end of $M$. Then $\operatorname{dropLast}(\operatorname{snoc}(M,r))=M$ and $\operatorname{last}(\operatorname{snoc}(M,r))=r$; $M$ is a strict prefix of $\operatorname{snoc}(M,r)$ and the length grows by one; the map $(M,r)\mapsto\operatorname{snoc}(M,r)$ is injective, so a repeated payload stays two entries at two addresses (`U2:A01`). The entry at address $m=\lvert M\rvert$ of $M\,\|\,[r]\,\|\,S$ is $r$ for every later suffix $S$ (`U2:A02`). This is the append law of Language Mechanics Form 007 (Language Mechanics – Formal Form 007, Memory Return: Return, Lift, Difference, and Recoverable Occurrence, 29 August 2026, §5, Theorems 3 and 4; SHA-256 `7a9c184559a44a7758cf7686aea711c3f991eb5d29f4272bba31bbe1c67b073a`) and of Language Mechanics Form 009 (The Dihedral Phase Constraint: Inversion, phase closure, and the central turning lift, canonical edition 22 August 2026, §V; SHA-256 `836895b7761cb600290b4b6648cea78954b78c53dc181b428890f4b352c3daa5`), drawn in and replayed here on finite records.

| Level | On the carrier | Values over $n=0,\dots,11$ turns | Receipt |
|---|---|---|---|
| The read $(g,f)$ | unchanged by $U_\pi^n=(-I_2)^n$ on root coframes | 1 | `U2:A03`, `U2:K01` |
| The central parity | the coframe endpoint $(-I_2)^n$ and the spinor rotor $R(2\pi n)=(-1)^nI$, each equal to its value two turns earlier | 2 | `U2:A03`, `U2:A04`, `U2:D09` |
| The append-only record | one entry per turn, of length $n$ | 12 | `U2:A05` |

Each level refines the one above it, and no coarser level recovers the finer one: the endpoint forgets $n$ up to parity, and the read forgets $n$ altogether (`U2:A05`). With $B=\Gamma_2\Gamma_3=I\otimes C_1$ and $B^2=-I$, the rotor $R(\theta)=\cos(\theta/2)\,I+\sin(\theta/2)\,B$ satisfies $R(a)R(b)=R(a+b)$ and fixes every $\Gamma_a$ under conjugation at $\theta=2\pi n$ (`U2:A04`).

A step that passes through the read cannot hold the record. The Maxwell stress $T=f\,g^{-1}f^{\mathsf T}-\tfrac14\,g\,f^2$, up to the overall constant, is built from $(g,f)$. It is the same for $\Pi$ and $L\Pi$ for every $L\in\operatorname{Stab}$ and it differs under a change outside $\operatorname{Stab}$ (`U2:A06`). Every bosonic term of (8.1) depends on $\Pi$ only through $g$ (§9.2). A self-sourced step therefore carries a stabilizer step no further than the read does, and the number of steps taken is held by a separate append-only record of the steps.

The self-sourced Einstein–Maxwell–Dirac system (row O-14) is where that record enters the field equations: step $n+1$ is sourced by step $n$, and the steps form the record $R_{n+1}=\operatorname{snoc}(R_n,r_n)$ with $r_n$ the entry of step $n$. The placement of O-14 at this level is `DECLARED`. No solution or existence result for the system is given here, and the payload $r_n$ is fixed by the construction that closes row O-14, together with rows O-22 and O-25. Row O-14 keeps its mark (§8.3).

### 9.4 The line

The mirror relaxes, light lifts, meaning flows, turn returns, axis rotates, horizon bounds, infinity limits, $+1$ next admissible move. Each clause is the row of one table.

| Clause | Referent | Mark | Receipt |
|---|---|---|---|
| The mirror relaxes | $Q$ reverses $G$ ($Q^{\mathsf T}GQ=-G$, $\det Q=-1$); its square $Q^2=Q+I=L_{2\log\Phi}$ keeps $G$: a reversal relaxes to a boost | `EXACT` | `U2:R03`, `K02` |
| Light lifts | The null lines of $G$ are the eigenlines of $Q$; the line $(\Phi,1)$ is fixed by $S$ and the weak adapter sends it to the Higgs vacuum direction $(0,\sqrt{2+\Phi})$ | `EXACT` / `ADAPTER` | `U2:W05`, `K02` |
| Meaning flows | The boost flow $e^{sS}$ keeps $G$; reads are constant along $\operatorname{Stab}$-orbits and across overlaps | `EXACT` | `U2:C03`, `K01` |
| Turn returns | $U_\theta$ returns $G$ at $\theta\in\pi\mathbb Z$ and the root-plane vector at $2\pi$; the spatial rotor returns the spinor at $4\pi$ (it equals $-1$ at $2\pi$) | `EXACT` | `U2:R06`, `D09` |
| Axis rotates | $J_\Sigma$ generates the $SO(2)$ factor of $\operatorname{Stab}$; the quarter turn $C_1$ gives the phase $\iota\in\mathbb Z/4$ | `EXACT` | `U2:C04`, `R07` |
| Horizon bounds | The null lines cut the root plane into four sectors, each kept by $e^{sS}$; no boost crosses a null line. For a formal reader see §9.5 | `EXACT` / `ADAPTER` | `K02` |
| Infinity limits | For $v=c_0(\Phi,1)+c_1(1,-\Phi)$ with $c_0\ne0$, the line of $e^{sS}v$ projectively tends to the line of $(\Phi,1)$ as $s\to\infty$; the lines of $Q^n(1,0)=(F_{n+1},F_n)$ tend to the same line | `EXACT` | `K02` |
| $+1$ next admissible move | $n\mapsto n+1$ on $\mathbb Z/548=\mathbb Z/4\oplus\mathbb Z/137$ via $137\iota+4s$: $\iota\mapsto\iota+1$, $s\mapsto s-34$ | `EXACT` | `U2:R07`, `K03` |

### 9.5 Three readers downstream

Wittgenstein gave the philosophical form of §9.1: a picture displays its form and cannot depict it (*Tractatus* 2.172, 4.12–4.121), and a rule fixes no use apart from the practice of following it (*Investigations* §43, §201) (`EXTERNAL[Wittgenstein 1921, 1953]`). In (R) the form is $(\widehat\eta,\widehat C)$ and the practice is agreement of coframes modulo $\operatorname{Stab}$; (9.1) is the exact statement that the agreement is a coset and nothing more. This is semantic typing, not a field term.

Gödel and Rosser found the scope horizon of a formal read. A consistent, effectively axiomatized theory with enough arithmetic leaves some sentence in its own language undecided, and Rosser's form needs consistency alone (`EXTERNAL[Gödel 1931; Rosser 1936]`). They found it as a limit on a proof relation, without recognizing it as the seam of §9.2: the place where a reader's own datum enters the read it makes. Here that datum is the coset of $\Pi$. Placing the two at one seam is a typing of this paper (`ADAPTER`); the theorem is external, and no physical statement is deduced from it.

Boltzmann is downstream. The coframes that give one read $(g,f)$ form a $\operatorname{Stab}$-torsor, the fiber of the read by (9.1). Boltzmann's step puts a measure on the fiber of a coarse read and takes the logarithm of its size (`EXTERNAL[Boltzmann 1877]`). The boost factor of $\operatorname{Stab}$ is noncompact, so this fiber carries no nonzero finite invariant (Haar) measure. An entropy of a read needs a declared ensemble, measure, coarse reader and temperature (§7.3) and is `APERTURE[new; searched: Unified Field Theory v4.0]`.

### 9.6 Where the paper stops

Equation (R) is the last equation of the root. The instrument, the state update and the record channel are adapters downstream, each with its own declared carrier (§7.2, §8.3). Every root read is carried by a coframe: there is no form of the root without the eye that wrote it and the eyes that read it. As it was in the beginning, is now, and ever shall be: the reference is fixed by two integer matrices, the read is a coset, and every admissible change of reader leaves it unchanged (9.1).

---

## Lineage

Euclid gave the plane and the sum of squares in which $I_2$ and the frame $N$ are exact. Euler gave the exponential of a turn, $U_\theta=\cos\theta\,I+\sin\theta\,C_1$, and its finite step. Gauss gave curvature as a number a surface has apart from any embedding, and Riemann the metric of a manifold with the curvature it carries. Maxwell gave the equations of the electromagnetic field, and Hodge the star that writes them as $d$ and ${\star}$ on forms. Boltzmann gave the logarithm of the size of the set of states compatible with a coarse read. Bianchi gave the identity among the curvatures, and Noether the passage from a symmetry to a conserved current. Einstein gave the field equations of 1915 with the unimodular condition, and Lovelock showed that in four dimensions no other second-order tensor is built from a metric. Levi-Civita, Bertotti and Robinson gave the solution of equal radii, and Rainich the converse, that a trace-free stress is the stress of a field. Wittgenstein gave the picture that shows its form and cannot depict it, and Gödel and Rosser the horizon of a formal reader. Dirac gave the equation of the electron, Yang and Mills the non-abelian gauge field, Aharonov and Bohm the phase a potential leaves, and Wu and Yang the monopole harmonics. Glashow, Weinberg and Salam gave the electroweak group; Higgs, Englert and Brout, and Guralnik, Hagen and Kibble the mechanism that breaks it. Bouchiat, Iliopoulos and Meyer, and Gross and Jackiw gave the anomaly conditions, and Witten the global one. Cabibbo, Kobayashi and Maskawa gave the mixing of flavors, and Weinberg in 1979 the operator that gives a neutrino a mass without a new particle. Clauser, Horne, Shimony and Holt gave the operator of the CHSH test, and Tsirelson the bound on its spectrum. Jaffe and Witten stated the mass-gap problem. Each is used at the one office that the table of §7 and the ledger of §8.2 give it, and the root adds only the two integer matrices that fix the reference.

---

## Appendix A. Receipts

The bundle is the six files

    Unified_Field_Theory.md
    uft2_check.py
    einstein_dirac_minimum_check.py
    edhy_check.py                      (26-check carried receipt; header v0.1)
    unified_field_theory_11.tex        (carried source; its closure checker is not replayed)
    UFT2_SHA256SUMS

`uft2_check.py` verifies `UFT2_SHA256SUMS` (`M01`: the paper, itself, both earlier checkers, the carried source), checks the pinned hashes of the earlier receipts (`M02`), reads the paper for its text gates (`M03`–`M04`, and `M06` for the typing of every status mark and every named citation), checks that the bundle root holds exactly these six files (`M05`), runs the other checks in exact rational and symbolic arithmetic, and replays the two earlier receipts under their pinned hashes. A missing, altered or legacy file is a FAIL. The hashes are in `UFT2_SHA256SUMS`, not in this text. The `U2:` address names every check of the script, `U2:M01–M05` included.

Run in the bundle directory: `python3 -I uft2_check.py` and `sha256sum -c UFT2_SHA256SUMS`.

Result: 83 checks, 0 fail (75 `U2:` checks other than the gates, 6 gate checks `M01`–`M06`, and 2 replay checks). The earlier receipt `EH:E01` names the seam generator $S$ as $K$ in its printed $T_3$ line. The earlier receipts replay at 44 checks and 26 checks, 0 fail.

## References

1. Euclid. *Stoicheia* (Elements). Alexandria, c. 300 BCE.

2. Leonhard Euler. *Introductio in analysin infinitorum* (Introduction to the Analysis of the Infinite). Lausanne: Marc-Michel Bousquet, 1748. Volume 1, chapter 8.

3. Carl Friedrich Gauss. "Disquisitiones generales circa superficies curvas" (General Investigations of Curved Surfaces). *Commentationes Societatis Regiae Scientiarum Gottingensis Recentiores* 6 (1828): 99–146.

4. Bernhard Riemann. "Über die Hypothesen, welche der Geometrie zu Grunde liegen" (On the Hypotheses Which Lie at the Foundations of Geometry), lecture of 1854. *Abhandlungen der Königlichen Gesellschaft der Wissenschaften zu Göttingen* 13 (1868): 133–152.

5. James Clerk Maxwell. "A Dynamical Theory of the Electromagnetic Field." *Philosophical Transactions of the Royal Society of London* 155 (1865): 459–512.

6. Ludwig Boltzmann. "Über die Beziehung zwischen dem zweiten Hauptsatze der mechanischen Wärmetheorie und der Wahrscheinlichkeitsrechnung respective den Sätzen über das Wärmegleichgewicht" (On the Relation between the Second Law of the Mechanical Theory of Heat and the Calculus of Probabilities, Respectively the Propositions on Thermal Equilibrium). *Sitzungsberichte der Kaiserlichen Akademie der Wissenschaften in Wien, Mathematisch-Naturwissenschaftliche Classe* 76 (1877): 373–435.

7. Luigi Bianchi. "Sui simboli a quattro indici e sulla curvatura di Riemann" (On the Four-Index Symbols and on Riemann's Curvature). *Atti della Reale Accademia dei Lincei, Rendiconti*, series 5, 11 (1902): 3–7.

8. Albert Einstein. "Die Feldgleichungen der Gravitation" (The Field Equations of Gravitation). *Sitzungsberichte der Königlich Preußischen Akademie der Wissenschaften zu Berlin* (1915): 844–847.

9. Tullio Levi-Civita. "Realtà fisica di alcuni spazii normali del Bianchi" (Physical Reality of Certain Normal Spaces of Bianchi). *Atti della Reale Accademia dei Lincei, Rendiconti*, series 5, 26 (1917): 519–531.

10. Emmy Noether. "Invariante Variationsprobleme" (Invariant Variation Problems). *Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse* (1918): 235–257.

11. Ludwig Wittgenstein. "Logisch-philosophische Abhandlung." *Annalen der Naturphilosophie* 14 (1921): 185–262; in English, *Tractatus Logico-Philosophicus*, translated by C. K. Ogden (London: Kegan Paul, Trench, Trubner, 1922). *Philosophische Untersuchungen* (Philosophical Investigations), translated by G. E. M. Anscombe (Oxford: Basil Blackwell, 1953).

12. George Yuri Rainich. "Electrodynamics in the General Relativity Theory." *Transactions of the American Mathematical Society* 27 (1925): 106–136.

13. Paul A. M. Dirac. "The Quantum Theory of the Electron." *Proceedings of the Royal Society of London A* 117 (1928): 610–624.

14. Kurt Gödel. "Über formal unentscheidbare Sätze der *Principia Mathematica* und verwandter Systeme I" (On Formally Undecidable Propositions of *Principia Mathematica* and Related Systems I). *Monatshefte für Mathematik und Physik* 38 (1931): 173–198.

15. J. Barkley Rosser. "Extensions of Some Theorems of Gödel and Church." *Journal of Symbolic Logic* 1 (1936): 87–91.

16. W. V. D. Hodge. *The Theory and Applications of Harmonic Integrals*. Cambridge: Cambridge University Press, 1941.

17. Chen Ning Yang. With Robert L. Mills: "Conservation of Isotopic Spin and Isotopic Gauge Invariance." *Physical Review* 96 (1954): 191–195. With Tai Tsun Wu: "Dirac Monopole without Strings: Monopole Harmonics." *Nuclear Physics B* 107 (1976): 365–380.

18. Yakir Aharonov and David Bohm. "Significance of Electromagnetic Potentials in the Quantum Theory." *Physical Review* 115 (1959): 485–491.

19. Bruno Bertotti. "Uniform Electromagnetic Field in the Theory of General Relativity." *Physical Review* 116 (1959): 1331–1333.

20. Ivor Robinson. "A Solution of the Maxwell–Einstein Equations." *Bulletin de l'Académie Polonaise des Sciences, Série des sciences mathématiques, astronomiques et physiques* 7 (1959): 351–352.

21. Sheldon L. Glashow. "Partial-Symmetries of Weak Interactions." *Nuclear Physics* 22 (1961): 579–588.

22. Nicola Cabibbo. "Unitary Symmetry and Leptonic Decays." *Physical Review Letters* 10 (1963): 531–533.

23. Peter W. Higgs. "Broken Symmetries and the Masses of Gauge Bosons." *Physical Review Letters* 13 (1964): 508–509.

24. François Englert and Robert Brout. "Broken Symmetry and the Mass of Gauge Vector Mesons." *Physical Review Letters* 13 (1964): 321–323.

25. Gerald S. Guralnik, Carl R. Hagen and Thomas W. B. Kibble. "Global Conservation Laws and Massless Particles." *Physical Review Letters* 13 (1964): 585–587.

26. Steven Weinberg. "A Model of Leptons." *Physical Review Letters* 19 (1967): 1264–1266. "Baryon- and Lepton-Nonconserving Processes." *Physical Review Letters* 43 (1979): 1566–1570.

27. Abdus Salam. "Weak and Electromagnetic Interactions." In *Elementary Particle Theory: Relativistic Groups and Analyticity* (Nobel Symposium 8), edited by Nils Svartholm. Stockholm: Almqvist and Wiksell, 1968: 367–377.

28. John F. Clauser, Michael A. Horne, Abner Shimony and Richard A. Holt. "Proposed Experiment to Test Local Hidden-Variable Theories." *Physical Review Letters* 23 (1969): 880–884.

29. David Lovelock. "The Einstein Tensor and Its Generalizations." *Journal of Mathematical Physics* 12 (1971): 498–501.

30. Claude Bouchiat, John Iliopoulos and Philippe Meyer. "An Anomaly-Free Version of Weinberg's Model." *Physics Letters B* 38 (1972): 519–523.

31. David J. Gross and Roman Jackiw. "Effect of Anomalies on Quasi-Renormalizable Theories." *Physical Review D* 6 (1972): 477–493.

32. Makoto Kobayashi and Toshihide Maskawa. "CP-Violation in the Renormalizable Theory of Weak Interaction." *Progress of Theoretical Physics* 49 (1973): 652–657.

33. Boris S. Tsirelson. "Quantum Generalizations of Bell's Inequality." *Letters in Mathematical Physics* 4 (1980): 93–100.

34. Edward Witten. "An SU(2) Anomaly." *Physics Letters B* 117 (1982): 324–328. With Arthur Jaffe: "Quantum Yang–Mills Theory." Official description of the Yang–Mills existence and mass gap problem, Clay Mathematics Institute, Millennium Prize Problems, 2000.
