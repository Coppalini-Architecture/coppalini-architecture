# Unified Field Theory

## Einstein–Maxwell–Dirac–Higgs–Yukawa–Yang–Mills on a coframe read from a 2×2 integer root

Version 4.2 — 5 December 2026

---

## 0. Statement, inputs, and typing

**Statement.** One matrix pair $(Q,\Omega)$ of integers gives a Lorentzian reference form $\widehat\eta$ and a rank-two alternating form $\widehat C$. A local coframe $\Pi$ reads them as a metric $g$ and a two-form $f$:
$$
g=\Pi^{\mathsf T}\widehat\eta\,\Pi,\qquad f=\chi\,\Pi^{\mathsf T}\widehat C\,\Pi,\qquad \widehat\eta=G\oplus I_2,\quad \widehat C=0\oplus C_1,\quad G=[Q,\Omega].
\tag{R}
$$
Equation (R) is the dual read. It has three terms: a reference fixed by the root, a coframe $\Pi$ written by one eye, and a read $(g,f)$ taken by another. Two coframes give the same read exactly when they differ by an element of $\operatorname{Stab}(\widehat\eta,\widehat C)$ (§9.1). Every root read is carried by a local coframe, and the coframe is a configuration argument of the action (8.1), not an observer outside it. Independently declared gauge and matter fields keep their stated offices. The declared Einstein–Maxwell equations are satisfied exactly by the named witnesses; the Dirac equation has a real Clifford carrier inside the root; the root's compact $\mathfrak{su}(2)$ is carried to the weak doublet algebra by an exact local adapter; and the electroweak Higgs, Yukawa and Yang–Mills sectors are assembled in their standard form on $g$. The same pair fixes the fixed sets of its reflections and the overlap of their axes (§1.6–§1.8), a finite two-polarization reader (§7.4), and the return of the reflection $s\mapsto1-\bar s$ on the critical line of a classical function (§7.5). The same pair is the least non-commutation of an integer boost with the axial turn (§1.9), and it is the finite spin-two reader, closure form and residue structure that covariant loop quantum gravity requires (§7.6). The order of the paper is the order a textbook takes: metric, fields, action, field equations, symmetry breaking and spectrum, then the classical offices, and last the reader of (R).

**Principle.** Let $\Omega$ be the axial turn, $\Omega^2=-I$, and let $Q$ be an integer boost: $\det Q=-1$, of infinite order. The order dependence $G=[Q,\Omega]$ of a boost and a turn has a least size, and the root is the pair that attains it (§1.9). The paper reads what that minimum supplies, a Lorentzian reference, a mirror with its fixed set, and a finite two-polarization reader, and places the standard fields on the coframe read. What the minimum leaves open is listed once, in §0.2 and §8.3.

**Electromagnetic boundary.** On the rank-two coframe sector fix $\chi\in\mathbb R^\times$. For every invertible $\Pi$, $\operatorname{rank}(\chi\Pi^{\mathsf T}\widehat C\Pi)=\operatorname{rank}\widehat C=2$ and $f\wedge f=0$ (`U2:C02`). The coframe read is a simple $2+2$ electromagnetic sector. A generic rank-four Maxwell form, a generic electromagnetic $\theta$-density, and a generic duality-rotated field need a wider carrier and are a named extension (§8.3).

**Three kinds of statement.**

| Kind | Content here |
|---|---|
| Read from the root | $(Q,\Omega)\to(\widehat\eta,\widehat C)\xrightarrow{\Pi}(g,f)$; the Einstein–Maxwell witnesses of §2; the real Clifford carrier; the compact triple and its doublet adapter |
| Declared | the field equations (I1–I3), the gauge algebra and representations (I4), couplings and masses (I5), the assembled action (§8.1), the global gauge quotient |
| Aperture | Dirac stress beyond first order about a flat constant coframe, Higgs and gauge stress, self-sourced solutions, neutrino carrier, native color completion, the $W^\pm$, Higgs-kinetic and color parts of the chiral action, global $\mathrm{Spin}^c$ structure beyond the monopole packet, and the instrument, state update and record channel downstream of the reader (§8.3) |

The chain is kept apart at every step: finite algebra, declared field input, physical realization, empirical receipt.

**Namespace.** Three symbols carry one office each, and §9.3 holds their records.

- $\theta_\Sigma$ is the local $SO(2)$ stabilizer phase, $I_2\oplus e^{\theta_\Sigma C_1}\in\operatorname{Stab}(\widehat\eta,\widehat C)$ (§1.3.1).
- $0_X$ is the fixed or zero condition of the carrier $X$ named by its subscript ($f\wedge f=0$, $\Lambda_{\rm ax}=0$, $\operatorname{Re}s=\tfrac12$, $c=0$); each carrier keeps its own address (§1.2, §1.6, §7.5).
- $\Theta_n=(n,m_n,a_n)$ is the occurrence-address field, $m_n\in C_{18}$, $a_n\in C_{548}$, with parity tags $\epsilon^{\rm rec}_n=[n]_2$ and $\epsilon^{\rm wheel}_n=[m_n]_2$, and the record payload is $r_n=(\Theta_n,x_n)$ (§9.3.1, §9.3.2).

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

Receipt addresses: `U2:` lines of `uft2_check.py` (the receipt of this edition); `MR#k` the $k$-th line of `einstein_dirac_minimum_check.py`, the Einstein–Dirac minimum-resolution translation record (44 checks); `EH:Enn` entries of `edhy_check.py`, the Einstein-Dirac-Higgs-Yukawa standard-form record v0.1 (26 checks); `UFT-11:K…` the closure entries of Unified Field Theory, version 1.0 of 2 December 2026 (unified_field_theory_11.tex in this bundle), replayed in this edition as `K42:K01–K26`. `MFS:Fnn`, `CLC:Cnn`, `OVL:Onn`, `MCR:Mnn` and `SRC:SRnn` the printed check of that name in `mirror_fixed_set_check.py`, `critical_line_check.py`, `overlap_half_check.py`, `mercy_contact_check.py` and `source_reads_check.py`, and `TTR#k` the $k$-th check line of `tt_reader_check.py`: the six records added to the bundle in version 4.1, replayed by `uft2_check.py` under pinned hashes. Added in this edition: `K42:` the printed checks of `uft_k_check.py`, the source-bound closure checker of this edition (57 checks and 33 mutation controls, bound to the SHA-256 of unified_field_theory_11.tex); `FP:WY`, `FP:CH`, `FP:DS`, `FP:OT` and `FP:SC` the checks of `weyl_chiral_check.py`, `dirac_stress_check.py` and `spinc_check.py` (29, 20 and 13 checks); `HZ` the checks of `horizon_custody_check.py`, which is pinned in this bundle and replays from the root of a clone of the release tree (Appendix A); `UFT1:` the historical pair of version 1.0 (`check_uft.py` and `RESULTS.txt`), carried by hash and not replayed. The row numbers `O-14`, `O-22`, `O-25` and `O-27` address rows of §8.3, which also carry the closure-horizon identifiers `F-01` to `Q-02`.

### 0.2 Inputs

Every item below enters from outside the root. Nothing in the paper derives them.

| # | Input | Mark |
|---|---|---|
| I1 | Einstein's equation $G_{\mu\nu}+\Lambda g_{\mu\nu}=\kappa T_{\mu\nu}$ (constants $\kappa,\Lambda$) | `EXTERNAL[Einstein 1915; Lovelock 1971]` |
| I2 | Maxwell's equations: source-free $df=0$, $d{\star}f=0$ for the witnesses; $dF=0$, $d{\star}F={\star}j$ for charged matter (§2.1); the stress $T[F]$ | `EXTERNAL[Maxwell 1865]`; $F_{\rm em}=f$ is a `DECLARED` electromagnetic adapter (§5.3) |
| I3 | The Dirac equation, with the chiral covariant derivative of §8.1 | `EXTERNAL[Dirac 1928]`; the chiral covariant derivative is closed on the fermion sector (`FP:CH01–CH14`) |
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
| E4 | Dirac: real Clifford algebra in the root, mass shell, Hamiltonian form, chirality, current, Yukawa sign; the two-component display and chirality $iw$ in the root frame; the chiral covariant derivative on the fermion sector | `U2:D01–D14`, `MR#30–33`, `EH:E26`, `FP:WY01–WY15`, `FP:CH01–CH14` |
| E5 | Root $\mathfrak{su}(2)$ carried to the weak doublet algebra by an exact local adapter; $\Omega=\epsilon$; independent hypercharge line; the Higgs vacuum line is the $\Phi$-eigenline of $Q$ | `U2:W01–W05`, `EH:E01–E06` |
| E6 | Higgs potential form, vacuum, $W,Z,\gamma$ masses, Weinberg rotation, Yukawa masses | `U2:H01–H07`, `EH:E07–E12` |
| E7 | Hypercharge ratios and the charge ratios they fix, from Yukawa invariance and anomaly cancellation | `U2:Y01–Y06`, `EH:E08`, `EH:E13–E14` |
| E8 | $\Lambda_{\rm eff}$ shift by the Higgs vacuum | `EH:E17–E20`, `MR#41` |
| E9 | Flavor census 13 / 19 / 26 / 28 and the common $\mathbb Z_6$ kernel | `U2:F01–F03, G02`, `EH:E15–E16` |
| E10 | Bianchi and current conservation on the witness | `U2:N01–N02` |
| E11 | Root-pair CHSH carrier: dichotomic pair $H,S$, the CHSH operator and its spectrum, the Tsirelson bound attained on a Bell vector | `U2:B01–B03` |
| E12 | The reader of (R): equal reads iff coframes differ by the stabilizer; two distinct read-invisible $\mathbb Z_2$ returns, $U_\pi$ on root coframes and the central $-1$ on spinors; the mirror $Q$ relaxing to the boost $Q^2$; the limit of iterated reads on the null line; the $+1$ step of the address | `U2:K01–K03`, `U2:D09`, §9.3 |
| E13 | The occurrence record: the append law and indexed retention on finite records; the read, the central parity and the append-only record as three levels of retained resolution on $n$ turns; the spin rotor at $2\pi n$; the Maxwell stress built from $(g,f)$ is invariant under $\operatorname{Stab}$ | `U2:A01–A06`, §9.3.1 |
| E14 | The null lines of $G$ are the eigenlines of $Q$ and of $S$; $\Omega$ exchanges them; the mirror $H$ is an isometry of $G$; one reversal with its fixed set on the interval, the log coordinate, the spectrum of $Q$ and the address | `MFS:F01–F09` |
| E15 | The reflections $S$ and $H$ have axes at $\pi/4$: overlap $\tfrac12$, $HS=C_1=R(\pi/2)$, mutually unbiased eigenbases, $\langle S\rangle=\cos2\psi$; the half-turn $U(\pi)=-I$ and the doubling law of $G$ and of traceless symmetric tensors | `OVL:O01–O05, O08–O10`, `MCR:M01–M07` |
| E16 | The root pair realizes the finite two-polarization reader: $H,S$ are $Q_+,Q_\times$ on $(r,Hr)$; $D_{\rm TT}$, $H_{\rm TT}$ and $\Pi_{\pm2}$ on $\operatorname{span}\{H,S\}$; the helicity algebra is the frame of §4 | `TTR#1–11, 15–18`, `SRC:SR07a, SR07d` |
| E17 | The projective normal form, the record of a half-turn, the oriented return of order 18 over 9 lines, the sign character that extends to no homomorphism on $SO(2)$, and the inversion schema shared with the address $\mathbb Z/548$ | `SRC:SR01a–SR05d`, `TTR#12–14, 19`, `MCR:M06`, `RTC:T07–T09` |
| E18 | The reflection $J(s)=1-\bar s$ has $\operatorname{Fix}(J)=\{\operatorname{Re}s=\tfrac12\}$ and $\xi(J(s))=\overline{\xi(s)}$; given the external theorem on the zeros of $\xi$, every zero is fixed by $J$ | `CLC:C01–C04`, `SRC:SR06a–c`; `EXTERNAL[Alpöge 2026]` |
| E19 | Row O-27: the centralizer of $\{H,S\}$ is the scalars and the transports into a flavor plane form a one-parameter family modulo $\pi$; the transport is refused as a construction | `SRC:SR09a–c` |
| E20 | The minimum of the order dependence: $[Q,\Omega]$ is traceless symmetric, Lorentzian for every integer boost of determinant $-1$, with $-\det G=(\operatorname{tr}Q)^2+(b-c)^2+4$; among infinite-order boosts the least value is $5$, attained by the root and seven matrices related to it by sign and by the symmetries that fix $\Omega$ | `MIN:P01–P08` |
| E21 | Covariant loop quantum gravity on the root: the minimum spin-two boundary reader of the carrier is the root pair, with ordered covariance $2\Pi_{\mp2}$; the compatibility closure is finite and leaves the curvature free; the coefficient $C_2=\tfrac1{12}$; the boundary spin-two operator is nonzero exactly for $j\ge1$ | `LQG:L01–L05`, `RTC:T01–T08`, `TTR#1–8` |
| E22 | The axial chart in both names: $W=\xi_{\rm ax}^{-1}$ and $\xi_{\rm ax}$; $L$ dilates $W$ by $\Phi^2$ and $\xi_{\rm ax}$ by $\Phi^{-2}$; the Fibonacci map $Q$ reverses the form with sign $-1$ and $Q^2=L^2$; $H$ is the axial involution | `HZ05a–HZ11`, `HZ20–HZ28`, `K42:K22c` |
| E23 | The central fibre of the $\Theta$ bridge: $\jmath:C_{18}\to C_{548}$, $\operatorname{Hom}(\mathbb Z/18,\mathbb Z/548)=\{0,274\}$, a section for $\mathbb Z/18\to\mathbb Z/9$ and none for $\mathbb Z/548\to\mathbb Z/274$; the Linear Infinity root, weld, carriage, chart and lift replay | `HZ02–HZ03`, `HZ16–HZ19` |
| E24 | Dirac stress: the Belinfante stress on the flat background, its balance law with the Maxwell stress, and the coframe descent at first order about a flat constant coframe | `FP:DS01–DS09`, `FP:OT01–OT11` |
| E25 | The monopole packet on $\mathrm{AdS}_2\times S^2$: the charge line $c_1=n$ and the determinant line $c_1(\det)=2n$ kept apart, orientation and time orientation, the spectrum $k(k+n)$ and the $n$ zero modes | `FP:SC01–SC13`, `K42:K23–K26` |
| E26 | The closure entries K1–K26 of version 1.0, replayed against the source with mutation controls | `K42:K01–K26` |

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

### 1.6 The null lines, the mirror and the fixed sets

Put $\Psi=1-\Phi=-\Phi^{-1}$, $v_\Phi=(\Phi,1)^{\mathsf T}$ and $v_\Psi=(\Psi,1)^{\mathsf T}$.

`EXACT` [`MFS:F01–F05`].

- $x^{\mathsf T}Gx=-2(x_1^2-x_1x_2-x_2^2)$. The cone $x^{\mathsf T}Gx=0$ is the pair of lines $x_1/x_2=\Phi$ and $x_1/x_2=\Psi$, the eigenlines of $Q$ and of $S$.
- $\Omega v_\Phi=-\Phi v_\Psi$ and $\Omega v_\Psi=-\Psi v_\Phi$, so $\Omega$ exchanges the two null lines; $\Omega Q\Omega^{-1}=I-Q$, the Galois conjugation $\Phi\leftrightarrow\Psi$; $Q=\tfrac12(I+\sqrt5\,S)$ and $G=(2Q-I)\Omega=\sqrt5\,S\Omega$.
- For $z=\alpha v_\Phi+\beta v_\Psi$: $z^{\mathsf T}Gz=10\alpha\beta$. The matrix $Q$ acts as $(\alpha,\beta)\mapsto(\Phi\alpha,\Psi\beta)$ and $\Omega$ as $(\alpha,\beta)\mapsto(-\Psi\beta,-\Phi\alpha)$; $Q^{\mathsf T}GQ=\Omega^{\mathsf T}G\Omega=-G$.
- The reversal $c\mapsto-c$ of the interval $c=x^{\mathsf T}Gx$ has the single fixed value $c=0$, the null interval.
- $H$ is an isometry of $G$ with $H^2=I$, $Hv_\Phi=\Phi\,v_\Psi$ and $Hv_\Psi=\Phi^{-1}v_\Phi$; in the null coordinates $(\alpha,\beta)\mapsto(\beta/\Phi,\Phi\alpha)$, and the ratio $w=\alpha/\beta$ goes to $1/(\Phi^2w)$.

`EXACT` and `CHART` [`MFS:F06–F09`, `HZ05a–HZ11`, `HZ20–HZ28`]. *Reciprocal-chart declaration.* The axial chart has two named coordinates on the upper half-plane. The canonical coordinate of *Linear Infinity* is $\xi_{\rm ax}(z)=(\Phi-z)/(z-\Psi)=(\Phi-z)/(z+\Phi^{-1})$; version 1.0 wrote $\chi_{\rm ax}$ for it (`K42:K22c`). The coordinate of the null-line ratio is its reciprocal $W=\xi_{\rm ax}^{-1}=(z-\Psi)/(\Phi-z)$, the inverse of $z=(\Phi W+\Psi)/(W+1)$, and $\Lambda_{\rm ax}=\log\Phi+\ln\lvert W\rvert=\log\Phi-\ln\lvert\xi_{\rm ax}\rvert$. The two are not interchangeable: a dilation by $\Phi^{2}$ in $W$ is a dilation by $\Phi^{-2}$ in $\xi_{\rm ax}$ (`HZ23`). The boost $L=L_{\log\Phi}=(Q+2I)/\sqrt5$ acts as $z\mapsto(3z+1)/(z+2)$ and, exactly,
$$
W(Lz)=\Phi^{2}W(z),\qquad \xi_{\rm ax}(Lz)=\Phi^{-2}\xi_{\rm ax}(z),\qquad W(L^nz)=\Phi^{2n}W(z),
\tag{1.6a}
$$
so $\Lambda_{\rm ax}$ advances by $T=2\log\Phi$ and the deck group is $\mathbb Z$ (`HZ06, HZ10–HZ11, HZ20`). The Fibonacci map $Q(z)=(z+1)/z$ has $Q^n=\begin{pmatrix}F_{n+1}&F_n\\F_n&F_{n-1}\end{pmatrix}$, $\det Q=-1$ and $Q^2=L^2$ as maps. It reverses the form, $\operatorname{Im}Q(z)=-\operatorname{Im}z/\lvert z\rvert^{2}$, and carries the sign of that reversal in the chart:
$$
W(Qz)=-\Phi^{2}W(z)=-W(Lz),\qquad \xi_{\rm ax}(Qz)=-\Phi^{-2}\xi_{\rm ax}(z).
\tag{1.6b}
$$
The receipts of (1.6a) and (1.6b) are `HZ08, HZ21, HZ25–HZ26`. $H$ stays the axial involution, $H(z)=(-2\bar z+1)/(\bar z+2)$, the Möbius action of $G$ on $\bar z$, with $H^2=I$ (`HZ24`). It reverses $\Lambda_{\rm ax}$: $\lvert W(Hz)\rvert\lvert W(z)\rvert=\Phi^{-2}$, $\lvert\xi_{\rm ax}(Hz)\rvert\lvert\xi_{\rm ax}(z)\rvert=\Phi^{2}$, $\Lambda_{\rm ax}(Hz)=-\Lambda_{\rm ax}(z)$ and $\Lambda_{\rm ax}(HLz)=-\Lambda_{\rm ax}(z)-T$ (`HZ07, HZ22`). The point $z=i$ is fixed by $H$ and has $W(i)=i/\Phi$, $\lvert\xi_{\rm ax}(i)\rvert=\Phi$ and $\Lambda_{\rm ax}(i)=0$ (`HZ09`). These relations are exact identities of rational functions; the coordinate is the `CHART`, and the 25-point seeded replay of `MFS:F06–F09` is the numeric record they replace. The canonical statement is that of *Linear Infinity* (`CARRIED[Linear Infinity, canonical v0.1, papers/LINEAR_INFINITY_CANONICAL_v0_1.pdf, SHA-256 16b6bd00db89619dc0212c41727b4dd535ec9f6c085ce4a86eaed6f66fa07825]`); its two source-named verifier scripts are absent from the retained tree, and the root, weld, carriage, projective chart and quotient lift are replayed afresh in `HZ02` (45 checks, five mutation controls). Further $\operatorname{tr}L=\sqrt5$ and $T=2\operatorname{arcosh}(\sqrt5/2)=2\log\Phi$, $\operatorname{tr}Q^2=3$ and $2\operatorname{arcosh}(3/2)=2T=4\log\Phi$ (`HZ14`). The map $x\mapsto1-x$ preserves $x^2-x-1$, exchanges $\Phi$ and $\Psi$, and has the fixed point $\tfrac12$, the coefficient of $I$ in $Q=\tfrac12(I+\sqrt5\,S)$. On $\mathbb Z/548$ (§7.1) the mirror $N\mapsto-N$ has exactly the fixed addresses $\{0,274\}$.

One reversal and its fixed set recur on each carrier:

| Carrier | Reversal | Fixed set | Receipt |
|---|---|---|---|
| Interval over $G$ | $c\mapsto-c$ | $c=0$, the null interval | `MFS:F03–F04` |
| Log coordinate | $\Lambda_{\rm ax}\mapsto-\Lambda_{\rm ax}$ by $H$ | $z=i$, $\Lambda_{\rm ax}=0$ | `MFS:F05–F06`, `HZ07–HZ09` |
| Spectrum of $Q$ | $x\mapsto1-x$ | $\tfrac12$ | `MFS:F02, F08` |
| Address $\mathbb Z/548$ | $N\mapsto-N$ | $\{0,274\}$ | `MFS:F09` |
| Complex plane | $s\mapsto1-\bar s$ | $\operatorname{Re}s=\tfrac12$ | `CLC:C01` (§7.5) |

### 1.7 The overlap of the two reflections

`EXACT` [`OVL:O01–O05`]. $S$ and $H$ are real symmetric involutions with $HS=-SH$: two reflections of the Euclidean root plane with anticommuting axes. Their eigenlines meet at the angle $\pi/4$: a unit vector on an eigenline of $S$ has squared projection exactly $\tfrac12$ on each eigenline of $H$, for all four pairs. $S$ exchanges the two eigenlines of $H$, so on the projection weights $(p,1-p)$ of a real unit vector at angle $\varphi$ from an $H$-eigenline, $(\cos^2\varphi,\sin^2\varphi)$, it acts as $p\mapsto1-p$, with the fixed value $p=\tfrac12$ on the two eigenlines of $S$. On each eigenline $w$ of $H$, $\langle w\vert Q\vert w\rangle=\tfrac12$ and $\langle w\vert S\vert w\rangle=0$, so the overlap $\tfrac12$ is the coefficient of $I$ in $Q=\tfrac12(I+\sqrt5\,S)$. The eigenlines of $S$ are the null lines of $G$ (§1.6), and $H$ exchanges them.

`EXACT` [`OVL:O08–O10`]. $HS=C_1=R(\pi/2)$, the turn by twice the angle $\pi/4$ between the $S$-axis and the $H$-axis, and $U_\theta=\cos\theta\,I+\sin\theta\,C_1=R(\theta)$. For $z$ in the root plane with $p_\pm$ the squared projections on the two eigenlines of $H$, $p_+-p_-=z^{\mathsf T}Hz=z^{\mathsf T}Gz/\sqrt5$ and $p_++p_-=\lvert z\rvert^2$; for a unit vector the interval vanishes exactly where $p_+=p_-=\tfrac12$, on the two eigenlines of $S$. The eigenbases of $H$ and $S$ are mutually unbiased, with all squared overlaps $1/d=\tfrac12$ for $d=2$. For a real unit state at angle $\psi$ from the $S$-axis, $\langle S\rangle=\cos2\psi$ and $\langle H\rangle=\pm\sin2\psi$, so $\langle S\rangle^2+\langle H\rangle^2=1$ and $\lvert\langle H\rangle/\langle S\rangle\rvert=\lvert\tan2\psi\rvert$. $H$ and $S$ are the dichotomic pair of §7.2 (`U2:B01–B03`).

`EXACT` [`OVL:O06`], on the conventions of §5.3–§5.4. $m_\ell=y_\ell v/\sqrt2$ and $m_h^2=2\lambda v^2$ give $m_\ell/m_h=y_\ell/(2\sqrt\lambda)$ and $m_h/v=\sqrt{2\lambda}$, which equals $\tfrac12$ exactly when $\lambda=\tfrac18$. The relations of this section contain neither $y_\ell$ nor $\lambda$, which are inputs (I5). No mass ratio is read from the overlap; a relation between the overlap and a physical ratio is a row of §8.3.

### 1.8 The half-turn and the doubling

`EXACT` [`MCR:M01–M03`]. $U(\pi)=-I=C_1^2=\Omega^2$. It sends $q\mapsto-q$ and returns every line, $[-q]=[q]$. For general $\theta$, $U(\theta)^{\mathsf T}GU(\theta)=U(-2\theta)G$ and $\det(I-U(-2\theta))=4\sin^2\theta$, so $G$ survives exactly at $\theta\in\pi\mathbb Z$, and the quarter-turn reverses it: $U(\pi/2)^{\mathsf T}GU(\pi/2)=-G$. Further $\Omega^{\mathsf T}G\Omega=-G$, $(\Omega^2)^{\mathsf T}G\,\Omega^2=G$, $H^{\mathsf T}GH=G$, $S^{\mathsf T}GS=-G$, $S=HC_1=\Omega H$, $H\Omega H=-\Omega$ and $HU(\theta)H=U(-\theta)$.

`EXACT` [`MCR:M07`]. $U(\pi)-I=-2I\ne0$ and $I+U(\pi)=0$; $\det(I+U(\theta))=2+2\cos\theta$ vanishes exactly at $\theta\equiv\pi\pmod{2\pi}$. The half-turn retains a difference and sums to zero.

`EXACT` [`MCR:M04, M04b`]. In the Pauli basis $H=(-2\sigma_z+\sigma_x)/\sqrt5$ and $S=(\sigma_z+2\sigma_x)/\sqrt5$. The span of $H$ and $S$ is the space of traceless symmetric $2\times2$ matrices. The coefficient vectors $n_H=(-2,1)/\sqrt5$ and $n_S=(1,2)/\sqrt5$ are orthogonal: the angle between $H$ and $S$ in the polarization plane is $\pi/2$, and the angle between their axes in the root plane is $\pi/4$. For traceless symmetric $X$, $U(\theta)^{\mathsf T}XU(\theta)$ rotates the $(\sigma_z,\sigma_x)$ coefficients by $-2\theta$: the doubling of the first paragraph is the rotation law of a rank-two traceless symmetric tensor of the plane. $[H,S]=2C_1$. For $m=(\cos2\psi,\sin2\psi)$ the real pure state $\rho_\psi$ has $\rho_\psi-\tfrac12I=\tfrac12(\cos2\psi\,\sigma_z+\sin2\psi\,\sigma_x)$, $\langle S\rangle=n_S\!\cdot m$ and $\langle H\rangle=n_H\!\cdot m$, so $\langle S\rangle^2+\langle H\rangle^2=1$.

### 1.9 The minimum of the order dependence

`EXACT` [`MIN:P01–P03`]. For every $2\times2$ matrix $Q=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ the commutator $[Q,\Omega]=\begin{pmatrix}-(b+c)&a-d\\a-d&b+c\end{pmatrix}$ is traceless and symmetric, with
$$
-\det[Q,\Omega]=(a-d)^2+(b+c)^2=(\operatorname{tr}Q)^2+(b-c)^2-4\det Q .
\tag{1.9}
$$
It vanishes exactly on $Q=aI+b\Omega$, whose determinant $a^2+b^2$ is never $-1$. So for every integer $Q$ with $\det Q=-1$ the matrix $G$ has signature $(1,1)$: the Lorentzian reference of (R) does not depend on which boost of that class is taken. Also $G^2=(-\det G)I$, so $H=G/\sqrt{-\det G}$ is a real symmetric involution.

`EXACT` [`MIN:P04–P08`]. For $\det Q=-1$, $Q^2=(\operatorname{tr}Q)Q+I$: $\operatorname{tr}Q=0$ gives $Q^2=I$, and $\operatorname{tr}Q\ne0$ gives a real eigenvalue of modulus other than $1$ and infinite order. By (1.9), $-\det G\ge4$ with equality only at $\operatorname{tr}Q=0$, $b=c$, which is finite order; no integer $Q$ has $-\det G\in\{1,2,3\}$. Among infinite-order $Q$ the least value is $5$, attained by exactly eight matrices: $\pm Q$ with $Q=\begin{pmatrix}1&1\\1&0\end{pmatrix}$, and their conjugates by $\Omega$, by $\operatorname{diag}(1,-1)$ and by the product of the two. The root is the unique minimum up to sign and the symmetries that fix $\Omega$, and $G^2=5I$ is the value used throughout.
`EXACT` [`HZ14–HZ15`]. For symmetric $Q$ with $\det Q=-1$ and eigenvalue $\lambda$, $(\operatorname{tr}Q)^2+4=(\lambda+\lambda^{-1})^2=4\cosh^2(\log\lambda)$, so $-\det G$ at $b=c$ is $4\cosh^2$ of the rapidity of $Q$. The minimum is $5=(\Phi+\Phi^{-1})^2=(\operatorname{tr}L)^2$, the rapidity $\log\Phi$.

`CHART`. Read as a principle: the root is the least non-commutation of an integer boost with the axial turn. The measure is the integer $-\det G$ and the class is the infinite-order boosts of determinant $-1$; that choice is the declared input of the principle. The principle fixes the root. It selects no gauge algebra, representation or coupling (I4, I5).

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

The electric and magnetic placements ($F=\chi e^0\wedge e^1$ and $\chi e^2\wedge e^3$) are different two-forms with the same trace-free stress (`MR#19`). The duality turn $f\mapsto\cos\alpha\,f+\sin\alpha\,{\star}f$ leaves $T[f]$ unchanged (`K42:K01–K05`); Rainich's converse is `EXTERNAL[Rainich 1925]`.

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
with the connection on each sector read from the table of §5.1; weak $SU(2)_L$ acts on the left sector only. The field-by-field form is closed on the fermion sector by `FP:CH01–CH14` (§8.1).

`EXACT` [`FP:WY01–WY13`]. The two-component display is constructed. With $\sigma^\mu=(1,\sigma_i)$ and $\bar\sigma^\mu=(-1,\sigma_i)$, $\sigma^\mu\bar\sigma^\nu+\sigma^\nu\bar\sigma^\mu=2\eta^{\mu\nu}$, and $\gamma^\mu=\begin{pmatrix}0&\sigma^\mu\\\bar\sigma^\mu&0\end{pmatrix}$ satisfies $\{\gamma^A,\gamma^B\}=2\eta^{AB}$ with $\beta=-i\gamma^0$, $\gamma^0=i\beta$ and $\gamma^i=i\beta\alpha_i$ as in (3.1). Then $\gamma_5=\operatorname{diag}(-1,-1,1,1)$ and $P_L$ selects the upper block; $\bar\psi\gamma^\mu D_\mu\psi=\psi_L^\dagger(-i\bar\sigma^\mu)D_\mu\psi_L+\psi_R^\dagger(i\sigma^\mu)D_\mu\psi_R$, and $\bar\psi\psi=-i\psi_L^\dagger\psi_R+i\psi_R^\dagger\psi_L$ has no $LL$ or $RR$ part. The conjugation $\Omega\sigma^{\mu*}\Omega^{-1}=-\bar\sigma^\mu$ exchanges the blocks. The space $\{T:\Gamma_aT=T\gamma^a\}$ of intertwiners with the real $\Gamma_a$ of §3.3 has dimension one and $T$ is invertible, so the real block and the chiral display are one module; $T\gamma_5T^{-1}=iw$ with $w=-S\otimes C_1$: chirality in the root frame is $iw$.

### 3.3 The Clifford algebra inside the root

$$
\Gamma_0=C_1\otimes I,\quad \Gamma_1=H\otimes I,\quad \Gamma_2=-S\otimes H,\quad \Gamma_3=-S\otimes S .
$$
`EXACT` [`U2:D10–D12`]. These are real $4\times4$ matrices with $\{\Gamma_a,\Gamma_b\}=2\eta_{ab}$, $\eta=\operatorname{diag}(-1,1,1,1)$. Further $\Gamma_0\Gamma_1=-S\otimes I$, $\Gamma_2\Gamma_3=I\otimes C_1$, and the volume element $w=\Gamma_0\Gamma_1\Gamma_2\Gamma_3=-S\otimes C_1$ has $w^2=-I$. The real matrices commuting with all four are the multiples of $I$, so a charge phase acts on the complexified spinor. Squaring the Dirac operator with $[D_a,D_b]=iq f_{ab}$ gives the Pauli term $\tfrac12f_{ab}\Gamma^a\Gamma^b=2\operatorname{rep}(\chi J_\Sigma)$, twice the spinor generator of the field's own turn, with $e^{2\pi\operatorname{rep}J_\Sigma}=-I$. This is the tree-level, minimal Dirac read $g=2$ of the Pauli bivector; it is not a radiative QED anomalous-moment prediction. The spin entries K15–K20 of version 1.0 are replayed in this edition (`K42:K15–K20`).

### 3.4 Curved space, spin lift, double cover

$$
\Big[\hbar c\,\gamma^\mu\big(\partial_\mu+\tfrac14\omega^{\rm LC}_{\mu AB}\gamma^A\gamma^B-\tfrac{iq}{\hbar c}A_\mu\big)-mc^2\Big]\psi=0 .
\tag{3.3}
$$
`ADAPTER` on $g$ through $\Pi_\alpha$: $\Pi_\alpha\to g\to\operatorname{Cl}(T^*M,g)\to(S,\gamma,\nabla)$. `EXACT` [`U2:D09`, `MR#33`]: the spatial rotor $\exp(\tfrac\theta2\gamma^2\gamma^3)$ lifts a rotation by $\theta$ and at $\theta=2\pi$ equals $-I$. The oriented, time-oriented Spin$^c(3,1)$ lift and its determinant line are `EXACT` for the monopole packet of §3.5 and `IF[global]` beyond it (I7).

### 3.5 Charged Dirac field on Witness A′

`EXACT` [`MR#44`, `U2:E04`]. With orientation $-d\vartheta\wedge d\varphi$, $\int_{S^2}F=4\pi\chi r_2^2$, and a charge-$q$ field is single-valued on two patches exactly when
$$
n=2q\chi r_2^2\in\mathbb Z .
\tag{3.4}
$$
`EXACT` [`K42:K23–K26`]: for $q\chi>0$ the sphere operator has $n$ zero modes of one chirality, and the levels $k=1,2$ have $\mu^2r^2=k(k+n)$ with the counts $n+2$ and $n+4$; the plane then carries a Dirac field of mass $M^2=m^2+\mu^2$. The general spectrum $k(k+n)/r^2$ is the monopole-harmonic result (`EXTERNAL[Wu–Yang 1976]`). This is a test Dirac field on the Einstein–Maxwell background of (2.2a); its own current $j$ is not fed back, so the background does not solve (2.2b) with that source. The radius $r/\ell_P=1/(2\sqrt\alpha)=5.853$ at $\alpha^{-1}=137.035999177$ is a numerical line (`K42:K23b`), with $\alpha$ `EXTERNAL[measured]`.

`EXACT` [`FP:SC01–SC13`]. Two integer lines are kept apart. The charge line is the transition function $t_{NS}=e^{in\varphi}$ of the charged field on the overlap of the two patches, $A_N-A_S=n\,d\varphi$, with $F=\tfrac n2\sin\vartheta\,d\vartheta\wedge d\varphi$ on both patches and $\int_{S^2}F=2\pi n$: its Chern number is $c_1=n$, and $n=2q\chi r_2^2$ as in (3.4); $t_{NS}$ closes around the equator exactly for $n\in\mathbb Z$, and for $n=\tfrac12,\tfrac13,\tfrac32$ it does not (`SC01–SC05, SC08`). The Spin$^c$ determinant line is a second line, $c_1(\det)=2n$. Here $e(TS^2)=2$ gives $w_2(S^2)=0$, $\mathrm{AdS}_2$ is contractible, so $w_2(\mathrm{AdS}_2\times S^2)=0$ and every integer $n$ gives a Spin$^c$ structure with even $c_1(\det)$ (`SC07`). The sign of $n$ is the orientation convention: with the opposite orientation the same $F$ integrates to $-2\pi n$ (`SC06`). $\mathrm{AdS}_2\times S^2$ is oriented, and $\partial_\tau$ is a global timelike field with $g(\partial_\tau,\partial_\tau)=-r_1^2\cosh^2\rho<0$, which fixes the time orientation (`SC09–SC10`). The Dirac eigenvalue is $(j+\tfrac12)^2-(n/2)^2=k(k+n)$ with degeneracy $n+2k$ for $j=(n-1)/2+k$ (`SC11`); at $k=0$ the zero modes are the $n$ binary forms of degree $n-1$, sections of $\mathcal O(n-1)$ on $\mathbb{CP}^1$ (`SC12`). The count $n$ is the charge line $c_1=n$, and the index theorem that gives it for every $n$ is `EXTERNAL[Atiyah–Singer 1968]`. For a global solution with nonconstant flux the good cover, lifted transition functions and determinant line are `IF[global]` (I7).

### 3.6 Source of gravity

`EXACT` [`FP:DS01–DS09`]. On the flat background the stress $T_{\mu\nu}=-\tfrac14\big[\bar\psi\gamma_\mu D_\nu\psi+(\mu\leftrightarrow\nu)-\overline{D_\nu\psi}\gamma_\mu\psi-(\mu\leftrightarrow\nu)\big]$ is symmetric identically, has trace $T^\mu{}_\mu=-m\bar\psi\psi$ on the Dirac shell (zero at $m=0$), and has $T_{00}=+m\psi^\dagger\psi$ for a positive-energy solution at rest, which fixes its sign. On the shell $\partial^\mu T_{\mu\nu}=-F_{\nu\lambda}j^\lambda$, the Lorentz force on the Dirac current; with the Maxwell stress, $\partial^\mu(T^\psi_{\mu\nu}+T^{\rm em}_{\mu\nu})=F_{\nu\alpha}(\partial_\mu F^{\mu\alpha}-j^\alpha)$, so the total stress is conserved exactly when (2.2b) holds.

`EXACT` [`FP:OT01–OT11`]. Row O-22 closes at first order about a flat constant coframe. With $N$ the frame of §1.2, $N^{\mathsf T}GN=\operatorname{diag}(-1,1)$ and $\det N=1/\sqrt5$, the matrix $\Lambda=N^{-1}\oplus I_2$ gives the orthonormal tetrad $e=\Lambda\Pi$ with $e^{\mathsf T}\eta e=\Pi^{\mathsf T}\widehat\eta\Pi=g$ and $\sqrt{-g}=\sqrt5\lvert\det\Pi\rvert$. For every coframe variation $\delta\Pi=X\Pi$, $X\in\mathfrak{gl}(4)$, the pairing satisfies $\langle T_\Pi,\delta\Pi\rangle=\tfrac12T^{\mu\nu}\delta g_{\mu\nu}$ on the Dirac shell; the $\widehat\eta$-antisymmetric part of $X$ (local Lorentz, $\delta g=0$) contributes $0$, as do the two stabilizer generators of $(\widehat\eta,\widehat C)$, so the descent respects $\operatorname{Stab}(\widehat\eta,\widehat C)=O(1,1)\times SO(2)$. The tetrad stress is symmetric on the shell and not off it, and the balance $\partial^\mu T_{\mu\nu}=-F_{\nu\lambda}j^\lambda$ holds for the descended stress.

The ordinary $g$-metric stress on a curved background is `EXTERNAL[standard; Belinfante–Rosenfeld]`. Descent at a coframe other than the flat constant one is `APERTURE[new; searched: Unified Field Theory v4.1, §3.6; this edition, §3.6; Unified Field Theory, version 1.0 of 2 December 2026 (unified_field_theory_11.tex in this bundle), field realization; Einstein-Dirac-Higgs-Yukawa standard-form record v0.1 (edhy_check.py in this bundle)]`, and the self-sourced Einstein–Maxwell–Dirac system is row O-14 (§8.3).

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

The same triple is the finite helicity algebra of the two-polarization reader (§7.4). The physical weak gauge choice $SU(2)_L$, its action on the field content, the couplings and the hypercharge are `DECLARED` (I4, I5).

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

`EXACT` [`SRC:SR09a–c`]. Transport into the flavor basis (row O-27). The centralizer of $\{H,S\}$ in $M_2(\mathbb R)$ is the scalars. For the rotation $U_\psi=\cos\psi\,I+\sin\psi\,C_1$, $\lVert U_\psi HU_\psi^{\mathsf T}-H\rVert_F^2=8\sin^2\psi$, and the pair $U_\psi HU_\psi^{\mathsf T}$, $U_\psi SU_\psi^{\mathsf T}$ keeps the relations of §1.1: two anticommuting traceless symmetric involutions with product $U_\psi C_1U_\psi^{\mathsf T}=C_1$. A transport of the root plane into a flavor plane is an isometry, so the transports form a one-parameter family modulo $\pi$, and the root selects no member. In the standard parametrization (`EXTERNAL[Maki, Nakagawa and Sakata 1962; Chau and Keung 1984]`), $\lvert U_{\mu3}\rvert^2=\sin^2\theta_{23}\cos^2\theta_{13}$ and $\lvert U_{\tau3}\rvert^2=\cos^2\theta_{23}\cos^2\theta_{13}$; they are equal exactly when $\theta_{23}=45^\circ$ for $\cos\theta_{13}\ne0$ (`OVL:O07`). A member of the family, and with it a value of $\theta_{23}$, is selected by the Yukawa matrix $Y_e$ and the neutrino mass operator, which are inputs (I5). The measured value is `EXTERNAL[Esteban et al. 2024]`, whose analysis reports the octant of $\theta_{23}$ as unresolved. This edition refuses the transport as a construction; the overlap $\tfrac12$ of §1.7 does not select it.

---

## 6. Color and Yang–Mills

### 6.1 Gauge ledger

`CARRIED[Root-to-Physics Composition Continuation 011, entry 011f / S-03, root-aware gauge/matter trunk; proofs/GaugeMatterTrunk011f.lean, index proofs/011_ROOT_TO_PHYSICS_INDEX.md; and QFT + Standard Model + Electroweak + QCD: Field-Source Ownership, Constrained Dynamics, Control, and Receipt v0.1, 28 August 2026, §D, The 28-Seam Color-Bracket Adapter; papers/09 QFT_STANDARD_MODEL_ELECTROWEAK_QCD_Field_Source_Ownership_v0_1.md]`, with the color-bracket adapter audit verdict ADMIT recorded by the author: $\mathfrak{su}(3)\oplus\mathfrak{su}(2)\oplus\mathfrak u(1)$ has dimension $8+3+1=12$; the alternating-pair carrier has dimension $\binom{12}2=66$ with bracket image of dimension 11 and kernel 55; the electroweak block maps $\binom42=6\to3$ and the color block $\binom82=28\to8$ with kernel 20. The arithmetic is replayed (`U2:G01`); the bracket images are carried (`EH:E22`, numeric rank on exact generators). The 28 alternating pairs of the color block are the edges of $K_8$, and the seven matchings $\mathsf M_a=\{\{\infty,a\}\}\cup\{\{a+b,a-b\}:b=1,2,3\}$, $a\in\mathbb Z/7$, partition them (`SRC:SR08`).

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
| Riemann | Metric and curvature of $g$: Ricci, Einstein tensor, $\mathrm{AdS}_2\times S^2$; the functional equation of $\xi$ and the reflection $J$ (§7.5); the reader relation is replayed | `U2:E02–E03`, `CLC:C01–C03`, `K42:K21–K22` |
| Hodge | ${\star}_g$, $d{\star}F={\star}j$, the form-to-flux sequence (2.5) | §2.1, §2.7 |
| Noether | Symmetry to current and stress: $\nabla_\mu G^\mu{}_\nu=0$, $\nabla_\mu j^\mu=0$, (2.4) | `U2:N01–N02` |

### 7.1 Recognition and address

`EXACT` [`U2:R06`]. For $U_\theta=\cos\theta\,I+\sin\theta\,C_1$: $U_\theta^{\mathsf T}GU_\theta-G=GM_\theta$ with $M_\theta=(\cos2\theta-1)I+\sin2\theta\,C_1$ and $\det M_\theta=4\sin^2\theta$. Since $G$ is invertible, the difference vanishes exactly when $\sin\theta=0$, that is $\theta\in\pi\mathbb Z$. The step $U_\pi=-I$ keeps $G$, keeps every line, and retains a difference ($\Delta_v=-2v$); §9.3 types this as the root-plane/coframe return, separate from the spinorial central lift of §3.4.

`EXACT` [`U2:R07`]. $137$ is prime, $137\equiv1\pmod 4$, and $(\iota,s)\mapsto137\iota+4s$ is a bijection $\mathbb Z/4\oplus\mathbb Z/137\to\mathbb Z/548$ with $\iota\equiv n\pmod4$. The finite reader $\rho_t(\lambda)=e^{(t\lambda/2)C_1}$ with phase return and axial advance typed separately is replayed in `K42:K21–K22`; the Riemann cosine form of K21 is a numerical line at $t=0,5,14$ to 30 digits (`K42:K21c`).

### 7.2 Bounded reader interface

The read (R) itself is typed in §9; this section keeps the measurement interface downstream of it.

A measurement is a map $\rho\mapsto(\Pr_\rho(B),\rho_B)$: a probability record with a conditional returned state; the admitted instrument declares the read seam (`EXTERNAL[standard quantum measurement]`). Its construction from the finite reader and the field content is `APERTURE[new; searched: Unified Field Theory v4.0, §7.2; Quantum Mechanics + Measurement + Dirac: Field-Source Ownership, Control, Return, and Refusal v0.1, 28 August 2026, papers/08 QUANTUM_MECHANICS_MEASUREMENT_DIRAC_Field_Source_Ownership_v0_1.md]`. The finite helicity and reader algebra on the boundary carrier is `CARRIED[Ultraviolet Fixed-Point Closure: Gaussian Carrier and Minimum TT Reader v0.6, 25 September 2026; papers/Ultraviolet_Fixed_Point_Closure_Minimum_TT_Reader_v0_6 (1).md]` and is realized by the root pair (§7.4); the concrete overlap $\beta_\pm(\mathfrak P_{\rm TT})\ne0$ is `OPEN-OVERLAP[Ultraviolet Fixed-Point Closure: Gaussian Carrier and Minimum TT Reader v0.6, 25 September 2026; papers/Ultraviolet_Fixed_Point_Closure_Minimum_TT_Reader_v0_6 (1).md]`.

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

The Linear Infinity records carry Hodge/de Rham, Noether and Bell constructions whose cited verifier scripts are absent from the retained tree. The root, weld, carriage, projective chart and quotient lift are replayed in `HZ02` (§1.6); the Hodge/de Rham, Noether and Bell constructions are `APERTURE[new; searched: Linear Infinity canonical v0.1, papers/LINEAR_INFINITY_CANONICAL_v0_1.pdf; the retained tree of papers/ on origin/main; this edition, §7.3]`, and they are recovered and hash-pinned before they are presented as receipts of this paper. No biological or experiential object is identified here with $C_1$, $G$ or $\Phi$.

### 7.4 The finite helicity reader

`EXACT` [`TTR#1–8`]. On $r=(1,-\mathrm i)^{\mathsf T}/\sqrt2$ in the complexified root plane, $(r,Hr)$ is an orthonormal basis, and in it
$$
H=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad S=\begin{pmatrix}0&-\mathrm i\\ \mathrm i&0\end{pmatrix}.
$$
With $L_x,L_y$ the spin-1 matrices, $Q_+=L_x^2-L_y^2$ and $Q_\times=L_xL_y+L_yL_x$ send $\lvert1,1\rangle$ to $\lvert1,-1\rangle$ and $\mathrm i\lvert1,-1\rangle$, and have exactly these matrices on $(\lvert1,1\rangle,\lvert1,-1\rangle)$. Then $\langle H\rangle_r=\langle S\rangle_r=0$, $\langle HS\rangle_r=+\mathrm i$ and $\langle SH\rangle_r=-\mathrm i$; on $\lvert1,1\rangle$ the expectations $\langle Q_+\rangle=\langle Q_\times\rangle=0$, the symmetrized covariance $\delta_{AB}$ and $\langle Q_AQ_B\rangle_c=\delta_{AB}+\mathrm i\varepsilon_{AB}$ replay. $HS=C_1$ and $[H,S]=2C_1$. Also $C_1r=\mathrm i\,r$ and $C_1Hr=-\mathrm i\,Hr$: $r$ and $Hr$ are the two eigenvectors of $C_1$, exchanged by $H$.

`EXACT` [`TTR#9–11`]. For a real unit vector $u$ at angle $t$, $2uu^{\mathsf T}-I=\cos2t\,\operatorname{diag}(1,-1)+\sin2t\begin{pmatrix}0&1\\1&0\end{pmatrix}$. A turn of $u$ through $\pi$ reverses $u$ and returns the tensor. $H$ and $S$ are real symmetric, traceless and independent, so they span the traceless symmetric $2\times2$ matrices.

`EXACT` [`TTR#15–18`]. For $X=aH+bS$, the map $X\mapsto U(\alpha)^{\mathsf T}XU(\alpha)$ is $R(\alpha)=\cos2\alpha\,I-\sin2\alpha\,C_{\rm TT}$ on $(a,b)$; $R(\alpha)=e^{-2\alpha C_{\rm TT}}=D_{\rm TT}(\alpha)$ with $C_{\rm TT}^2=-I$ and $R(\pi)=I$. The map $X\mapsto HXH$ is $(a,b)\mapsto(a,-b)$: $H_{\rm TT}^2=I$ and $H_{\rm TT}C_{\rm TT}H_{\rm TT}=-C_{\rm TT}$. The operators $\Pi_{\pm2}=\tfrac12(I\mp\mathrm iC_{\rm TT})$ are complementary rank-one projectors, exchanged by $H_{\rm TT}$.

`EXACT` [`SRC:SR07a, SR07d`]. The frame $T_1=\tfrac12\Omega$, $T_2=\tfrac{\mathrm i}{2}H$, $T_3=\tfrac{\mathrm i}{2}S$ of §4 satisfies $[T_a,T_b]=\varepsilon_{abc}T_c$ and $-2\operatorname{tr}(T_aT_b)=\delta_{ab}$. The helicity algebra above is this frame: $H=-2\mathrm iT_2$, $S=-2\mathrm iT_3$, $C_1=-2T_1$, and $[T_2,T_3]=T_1$ is $[H,S]=2C_1$. The ordered products of the two involutions are mutually inverse: $HS=C_1$ and $SH=C_1^{-1}$.

`CHART`. Reading the root plane as the plane transverse to a momentum, and $H$, $S$ as polarization tensors, is a choice of plane; the algebra above does not depend on it.

The helicity pair acts through the little group $SO(2)$ at helicity $\pm2$; the weak triple of §4 acts on the left-chiral doublets. No physical identification of the two is made here; the adapter (4.1) is the coordinate adapter of §4. The overlap $\beta_{\rm TT}\ne0$ of the packet with the polarization is `OPEN-OVERLAP[Ultraviolet Fixed-Point Closure: Gaussian Carrier and Minimum TT Reader v0.6, 25 September 2026; papers/Ultraviolet_Fixed_Point_Closure_Minimum_TT_Reader_v0_6 (1).md]`, unchanged.

### 7.5 The critical seam

`EXACT` [`CLC:C01–C03`, `SRC:SR06a–c`]. On $\mathbb C$ put $J(s)=1-\bar s$ and $d_J^2(s)=\lvert s-J(s)\rvert^2$. Then $J^2=\mathrm{id}$, $d_J^2(\sigma+\mathrm it)=(2\sigma-1)^2$, and $\operatorname{Fix}(J)=\{\operatorname{Re}s=\tfrac12\}$. Let $\xi(s)=s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s)$, the entire function whose zeros are the nontrivial zeros of $\zeta$ (`EXTERNAL[Riemann 1859]`). The functional equation $\xi(s)=\xi(1-s)$ and the reality $\xi(\bar s)=\overline{\xi(s)}$ give
$$
\xi(J(s))=\overline{\xi(s)},\qquad \xi(s)-\xi(J(s))=2\mathrm i\operatorname{Im}\xi(s).
\tag{7.1}
$$
The check holds at 20 seeded points (`CLC:C02`) and at five test points to 60 digits (`SRC:SR06c`). $\xi$ is real on $\operatorname{Re}s=\tfrac12$, so $\xi(J(s))=\xi(s)$ there (`CLC:C03`). The first 30 zeros have $\operatorname{Re}s=\tfrac12$ and $d_J^2=0$ (`CLC:C04`, numeric `CHART`).

`EXTERNAL[Alpöge 2026]`: every zero of $\xi$ has $\operatorname{Re}s=\tfrac12$. Then $Z(\xi)\subset\operatorname{Fix}(J)$ and, with (7.1), `EXACT` given that theorem: every zero is its own $J$-image; each $J$-orbit meeting $Z(\xi)$ has one point; every two-point orbit $\{\rho,J(\rho)\}$, $\rho\ne J(\rho)$, contains no zero; and $\xi(J(\rho))=\xi(\rho)=0$ at each zero.

`EXACT` [`SRC:SR06b`]. $J$ restricted to $\mathbb R$ is $p\mapsto1-p$ with the one real fixed value $\tfrac12$: the involution of the overlap weights (§1.7) and the involution $x\mapsto1-x$ of the spectrum of $Q$ (§1.6). The inclusion $\mathbb R\subset\mathbb C$ intertwines the two involutions. This is a statement about the form of the law, an involution with fixed value $\tfrac12$ on each carrier; the construction of a map from the overlap weights, or from the spectrum $\{\Phi,\Psi\}$, to the zeros of $\xi$ is a row of §8.3.

### 7.6 Covariant loop quantum gravity on the root

Four lines of covariant loop gravity end on the same finite data. `EXTERNAL[Engle, Pereira and Rovelli 2007; Perez 2013]`: the Lorentzian EPRL amplitude puts $SU(2)$ spin networks on the boundary. `EXTERNAL[Dittrich and Kogios 2023]`: the Area Regge continuum limit gives the linearized graviton with two transverse-traceless polarizations. `EXTERNAL[Bruno, Colafranceschi, Mele and Rovelli 2026]`: strong convergence of refined amplitudes gives a topological limit, so the physical space is a distributional quotient $\overline{\mathcal D/\ker P}$. `EXTERNAL[Han 2026]`: the complete amplitude has an ultraviolet fixed point whose leading bulk is topological and whose first propagating order is $A_{\rm cut}^{-1}$. The finite data they share are a boundary reader of spin two, a compatibility closure that leaves the curvature free, and a physical residue of the spin-two pole. The root supplies each exactly, in this order.

*The spin-two plane.* `EXACT` [`TTR#15–18`, `MIN:P01–P03`]. $U(\theta)$ turns $(H,S)$ by $2\theta$ (§1.8), so $\operatorname{span}\{H,S\}$, the traceless symmetric tensors, is a plane of helicity $\pm2$ with $D_{\rm TT}$, $\Pi_{\pm2}=\tfrac12(I\mp\mathrm iC_{\rm TT})$ and the mirror $H_{\rm TT}$ (§7.4). The Lorentzian $G$ and the involutions $H,S$ are fixed by the minimum of §1.9.

*The boundary reader.* `EXACT` [`TTR#1–8`, `LQG:L05`, `RTC:T01–T08`]. The smallest boundary representation with spin two is $j=1$, $\lvert\Psi\rangle=\lvert1,1\rangle$. On its active doublet $(\lvert1,1\rangle,\lvert1,-1\rangle)$ the shears $Q_+=L_x^2-L_y^2$ and $Q_\times=L_xL_y+L_yL_x$ are $\sigma_x$ and $\sigma_y$, which are $H$ and $S$ on $(r,Hr)$. The ordered covariance $\langle Q_AQ_B\rangle_c=\delta_{AB}+\mathrm i\varepsilon_{AB}$ of $r$ is $2\Pi_{-2}$ and that of $\bar r$ is $2\Pi_{+2}$; the mirror exchanges them and their mean is $\delta_{AB}$. A second script replays the adapter and agrees with `TTR` and `OVL`. On $\lvert j,j\rangle$, $Q^{(2)}_{zz}=\tfrac13j(2j-1)$ and $\lVert Q_+\lvert j,j\rangle\rVert^2=j(2j-1)$, which vanish at $j=0,\tfrac12$ and are positive for $j\ge1$ (`EXACT` [`LQG:L02`]).

*The compatibility closure.* `CARRIED[Continuum Closure in Covariant Loop Quantum Gravity, version 1.1 of 2 September 2026 (papers/continuum-closure-covariant-lqg/continuum-closure-covariant-lqg-v1.1.tex), §3–§8]`: a discretization closes when its compatibility defects vanish, $\mathcal F_{\rm comp}=0$ (the cocycle defects $C_{\alpha\beta\gamma}=G_{\alpha\beta}G_{\beta\gamma}G_{\gamma\alpha}=I$ and the transported bivector and induced-geometry residuals), and the physical limit keeps the spin-two mode: the transverse-traceless two-point function has a pole $P_{\rm TT}/(Z_hk^2)$ at $k^2\to0$, and its residue $\mathcal W_2[\mathcal G]=\lim_{k^2\to0}k^2P_{\rm TT}\,\mathcal G\,P_{\rm TT}$ satisfies $\mathcal W_2[\mathcal G_{\rm phys}]\ne0$. On a connected, simply connected two-complex whose face products $\overrightarrow{\prod_{e\subset\partial f}}G_e$ are $I$, the edge data are pure gauge, $G_e=s_vs_u^{-1}$, with vertex frames unique up to a common right factor. The face holonomy $H_f^{\rm phys}=\overrightarrow{\prod}U_e$ of the physical connection is not constrained by this: $\mathcal F_{\rm comp}=0$ does not imply $H_f^{\rm phys}=I$. `EXACT` [`LQG:L03–L04`]: on a six-triangle fan with every face product $I$, the tree frames reproduce every edge and differ from the originals by one common right factor; a perturbed boundary edge breaks the face product of its triangle; and an $SU(2)$ transport $U_e$ on the same complex has a face holonomy other than $I$.

*The residue.* `CARRIED[Ultraviolet Fixed-Point Closure: Gaussian Carrier and Minimum TT Reader v0.6, 25 September 2026; papers/Ultraviolet_Fixed_Point_Closure_Minimum_TT_Reader_v0_6 (1).md, §3–§8]`: the gauge-fixed transverse Hessian of the fixed point is $-\mathbb H_t=C_2\,d_1^{*}d_1\otimes I_3$ with $C_2=(d_{k_0}^2-1)/(12E_{k_0})$, and under rotational covariance the residue has the form $Z_+^{-1}\Pi_{+2}+Z_-^{-1}\Pi_{-2}$. `EXACT` [`LQG:L01`]: $C_2=\tfrac1{12}$ on the spectrum $E_k=k(k+2)$, $d_k=k+1$, so the first covariance is $G_{t,1}=12\,(d_1^{*}d_1)^{-1}\otimes I_3$. With the root's $\Pi_{\pm2}$ of the paragraph above, mirror invariance of the packet gives $Z_+^{-1}=Z_-^{-1}=Z_h^{-1}=12\beta_{\rm TT}^2/\alpha_{\rm ref}$, and $\mathcal W_2\ne0$ exactly when $\beta_{\rm TT}\ne0$.

The root fixes the reader, the closure form and the helicity structure of the residue. The one finite number left is $\beta_{\rm TT}$ on the selected packet $\mathfrak P_{\rm TT}$ (the `OPEN-OVERLAP` row of §8.3); the packet includes the physical quotient and $\alpha_{\rm ref}$. The coframe $\Pi$ of (R) is the classical read of the action (8.1), and the quantum object of this section is the boundary reader.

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
`DECLARED` shorthand: the table of §5.1 decides which connection acts on each chiral sector, and `FP:CH01–CH14` close the form field by field on the fermion sector. The sign of $\mathcal L_Y$ is fixed by §5.4: at the vacuum $\mathcal L_Y=-m_f\bar\psi\psi$ matches the Dirac mass term. In the residual Abelian QED test sector, variation with respect to $A_{\rm em}$ gives (2.2b) with that sector's total electromagnetic current. `U2:D13` fixes the fermion-current reality and sign convention, and `FP:CH09–CH13` replay this Euler–Lagrange variation (below). The $W^\pm$ gauge-boson part of the total current, the Higgs kinetic term and the color factor of the full broken-phase $W,B\to(A_{\rm em},Z)$ variation are the row `G-01` of §8.3. The joint is `DECLARED` (I1–I5); no independent variation with respect to $\Pi$ is claimed by the shorthand, and the variation to a sourced metric equation is `EXTERNAL`.

`EXACT` [`FP:CH01–CH14`]. On the fermion sector of the table of §5.1 the chiral form is closed. $Q=T_3+Y/2$ for every component (with $Y$ in doubled units: $u$ at $\tfrac23$, $d$ at $-\tfrac13$, $\nu$ at $0$, $e$ at $-1$, $\Phi$ at $(1,0)$), and $gT_3W_3+g'(Y/2)B=eQA+(g/c)(T_3-s^2Q)Z$, so the photon couples to $Q$ and the $Z$ to $T_3-s^2Q$ (`CH01–CH02`). The charged-current block is $W_1T_1+W_2T_2=(W^+T^++W^-T^-)/\sqrt2$ (`CH03`). $\Phi_{\rm vac}=(0,v/\sqrt2)$ sits in the $Q=0$ slot and $\tilde\Phi=\Omega\Phi^*$ is a doublet with its vacuum in the upper slot (`CH04`, `CH06`); every $SU(2)$-singlet contraction $\bar Q_L\Phi d_R$, $\bar Q_L\tilde\Phi u_R$, $\bar L_L\Phi e_R$ is charge neutral component by component (`CH05, CH07`) and gives $m_f=yv/\sqrt2$ at the vacuum (`CH08`). The Euler–Lagrange equation in $A_\nu$ of $-\tfrac14F^2+\bar\psi\gamma^\mu(D^L_\mu P_L+D^R_\mu P_R)\psi$ is $\partial_\mu F^{\mu\nu}=j^\nu$ with $j^\nu=i\bar\psi\gamma^\nu(q_LP_L+q_RP_R)\psi$, and $q_L=q_R=q$ gives (2.2b) and the Dirac form of (3.1) (`CH09, CH13`). Equal chiral charges give a vector current and unequal charges an axial part; every charged Dirac field of §5.1 has equal charges on its two chiralities, and $\nu_L$ has $Q=0$ and drops out (`CH10, CH14`). The local $U(1)$ covariance holds with the shift $A\to A+d\alpha$ and fails without it (`CH11–CH12`). The $SU(3)_c$ factor of $D^L,D^R$, the $W^\pm$ term of the total current from the Yang–Mills action and the Higgs kinetic term in the broken phase are `APERTURE[new; searched: Unified Field Theory v4.1, §5.3, §6.3 and §8.1; QFT + Standard Model + Electroweak + QCD: Field-Source Ownership, Constrained Dynamics, Control, and Receipt v0.1, 28 August 2026, §D; papers/09 QFT_STANDARD_MODEL_ELECTROWEAK_QCD_Field_Source_Ownership_v0_1.md]`.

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
| Residual QED variation, Euler–Lagrange in $A_\nu$ with equal chiral charges | `EXACT` | `FP:CH09–CH13`, §8.1 |
| $W^\pm$ term of the total current, Higgs kinetic term, color factor of $D^L,D^R$ | `APERTURE[new; searched: this edition, §8.1 and row G-01 of §8.3]` | §8.1, row `G-01` of §8.3 |
| Bianchi and stress conservation on the witness | `EXACT` | `U2:N01` |
| Noether/Bianchi on the declared action | `EXTERNAL` | (2.4) |
| Hodge, Gauss, flux integer | `EXACT` / `IF[global]` | `U2:E04–E05`, (2.5) |
| Flux-quantized sphere: radius equation (2.6) and existence bound | `EXACT` / `IF[global]` | `U2:E12`, §2.7 |
| Signature display map | `EXACT` | `EH:E24–E25` |
| Dirac carrier, mass shell, Hamiltonian form, chirality | `EXACT` | `U2:D01–D09`, `EH:E26` |
| Real Clifford algebra in the root, tree-level $g=2$ | `EXACT` | `U2:D10–D12` |
| Dirac current and Yukawa sign | `EXACT` | `U2:D13–D14` |
| Chiral covariant derivative, field by field, fermion sector | `EXACT` | `FP:CH01–CH14`, (3.2), (8.1) |
| Two-component display; $T\gamma_5T^{-1}=iw$ | `EXACT` | `FP:WY01–WY13`, §3.2 |
| Curved Dirac equation | `ADAPTER` | (3.3) |
| Charged Dirac on Witness A′: flux integer | `EXACT` | `MR#44`, `U2:E04` |
| Charged Dirac on Witness A′: zero modes, levels | `EXACT` | `K42:K23–K26`, §3.5 |
| Monopole packet: charge line $c_1=n$, determinant line $c_1(\det)=2n$, orientation, time orientation | `EXACT` | `FP:SC01–SC13`, §3.5 |
| Dirac stress on the flat background and its balance law | `EXACT` | `FP:DS01–DS09`, §3.6 |
| Coframe stress descent at first order about a flat constant coframe | `EXACT` | `FP:OT01–OT11`, §3.6 |
| Closure entries K1–K26 of version 1.0 | `EXACT` | `K42:K01–K26` |
| Reciprocal axial chart: $W=\xi_{\rm ax}^{-1}$, $L$, $Q$, $H$ | `EXACT` / `CHART` | `HZ05a–HZ11`, `HZ20–HZ28`, §1.6 |
| Central fibre of the $\Theta$ bridge | `EXACT` | `HZ02–HZ03`, `HZ16–HZ19`, §9.3.2 |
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
| Null lines, the mirror $H$, one reversal and its fixed set on each carrier | `EXACT` / `CHART` | `MFS:F01–F09`, `HZ05a–HZ28`, §1.6 |
| Overlap $\tfrac12$ of $S$ and $H$; $HS=C_1=R(\pi/2)$; mutually unbiased eigenbases | `EXACT` | `OVL:O01–O05, O08–O10`, §1.7 |
| Mass-ratio arithmetic $m_h/v=\sqrt{2\lambda}$; the root fixes neither $y_\ell$ nor $\lambda$ | `EXACT` / `EXTERNAL[measured]` | `OVL:O06`, §1.7 |
| Half-turn $U(\pi)=-I$, doubling of $G$, rotation law of traceless symmetric tensors | `EXACT` | `MCR:M01–M07`, §1.8 |
| Finite helicity reader on the root pair; the helicity algebra is the frame of §4 | `EXACT` | `TTR#1–11, 15–18`, `SRC:SR07a, SR07d`, §7.4 |
| Choice of the polarization plane | `CHART` | §7.4 |
| $J(s)=1-\bar s$, $\operatorname{Fix}(J)$, $\xi(J(s))=\overline{\xi(s)}$ | `EXACT` | `CLC:C01–C03`, `SRC:SR06a–c`, §7.5 |
| Zeros of $\xi$ on $\operatorname{Fix}(J)$ | `EXTERNAL[Alpöge 2026]` | §7.5 |
| Projective normal form, record of a half-turn, oriented return of order 18, no homomorphism extension of the sign character | `EXACT` / `DECLARED` (the map of covers) | `SRC:SR01a–SR05d`, `TTR#12–14, 19`, `MCR:M06`, `HZ16–HZ19`, §9.3.2 |
| Flavor transports form a one-parameter family modulo $\pi$; the root selects none | `EXACT` | `SRC:SR09a–c`, §5.8 |
| Edges of $K_8$ partitioned by seven matchings | `EXACT` | `SRC:SR08`, §6.1 |

### 8.3 What remains, typed

Each source relation has one present lane, one named owner and one exit object. A `HORIZON` row moves to closed when its exit object carries a replayable receipt; a `FIXED` row carries a sourced external input or a declared boundary; a `GATE` row carries a finite convention or global-data packet; a `RECOVERY` row carries retained source bytes and an executable receipt. A row that carries an O-number is addressed by it: O-14, O-22, O-25 and O-27. The register assigns all 24 relations of the closure horizon.

| Row | Relation | Mark | Lane | Owner: exit object |
|---|---|---|---|---|
| `F-01` | Einstein equation from the root | `EXTERNAL[Lovelock 1971]` as the form; constants $\kappa,\Lambda$ declared | Fixed external | `LOV-01`: a source-and-hypothesis record for the Lovelock form and the parameter-table address for $\kappa,\Lambda$. The form is forced on any metric by the theorem under its hypotheses; the constants are inputs. |
| `F-02` | Gauge algebra, representations, three generations | `DECLARED` (I4) | Declaration boundary | A selection-principle candidate record with one carrier, representation content, anomaly conditions and an observable discriminator; each candidate owns an address. |
| `F-03` | 19 parameters, $\kappa$, $\Lambda$ | `EXTERNAL[measured]` | Fixed external | `PAR-19`: versioned values, units, source date, uncertainty convention and retrieval receipt. |
| `G-01` | Four-component chiral action bridge and broken-phase electromagnetic variation | Fermion sector `EXACT` (`FP:CH01–CH14`); the $W^\pm$ term of the total current, the Higgs kinetic term and the color factor of $D^L,D^R$: `APERTURE[new; searched: Unified Field Theory v4.1, §5.3, §6.3 and §8.1; QFT + Standard Model + Electroweak + QCD: Field-Source Ownership, Constrained Dynamics, Control, and Receipt v0.1, 28 August 2026, §D; papers/09 QFT_STANDARD_MODEL_ELECTROWEAK_QCD_Field_Source_Ownership_v0_1.md]` | Finite gate; fermion sector closed | `CHIRAL-01` remainder: the $SU(3)_c$ factor with `COLOR-01`, the $W^\pm$ term from the Yang–Mills action, and the broken-phase Higgs kinetic term. |
| `G-02` | Global $\mathrm{Spin}^c$ monopole packet | `EXACT` for $\mathrm{AdS}_2\times S^2$ (`FP:SC01–SC13`); `IF[global]` beyond it; the index is `EXTERNAL[Atiyah–Singer 1968]` | Global gate; packet closed | `SPINC-01` remainder: good cover, lifted transition functions and determinant line for a global solution with nonconstant flux, entering with `EYMHD-01`. |
| `F-04` | Ordinary $g$-metric Dirac stress | `EXACT` on the flat background (`FP:DS01–DS09`); curved background `EXTERNAL[standard; Belinfante–Rosenfeld]` | Import; flat case closed | `DSTRESS-g-01`: the flat-background replay is closed; the curved-background formula is imported with its source. |
| `H-01` | Dirac stress tensor in the root frame (row O-22) | `EXACT` at first order about a flat constant coframe (`FP:OT01–OT11`); descent at another coframe: `APERTURE[new; searched: Unified Field Theory v4.1, §3.6; this edition, §3.6; Unified Field Theory, version 1.0 of 2 December 2026 (unified_field_theory_11.tex in this bundle), field realization; Einstein-Dirac-Higgs-Yukawa standard-form record v0.1 (edhy_check.py in this bundle)]` | Horizon; first-order descent closed | `O22-01` remainder: descent from the coframe stress of (3.1) to the metric stress, and the balance identity, at a coframe other than the flat constant one. |
| `H-02` | Higgs and gauge stress for nonconstant fields in the root frame (row O-25) | `APERTURE[new; searched: papers/ on origin/main (96 md and tex files); Unified Field Theory v4.0 and v4.1; Continuum Dynamics v0.5.5; Scope Recognition metric minimum]` | Horizon | `O25-01`: the $\Phi,W,B,\mathcal F$ stress multiplet, coframe descent and balance identities. The source audit `O25-00` is the search recorded in the mark. |
| `H-03` | Self-sourced Einstein–Maxwell–Dirac system (row O-14) | `APERTURE[new; searched: Unified Field Theory v4.1, §3.6 and §9.3.1; Unified Field Theory, version 1.0 of 2 December 2026 (unified_field_theory_11.tex in this bundle), field realization; Einstein-Dirac-Higgs-Yukawa standard-form record v0.1 (edhy_check.py in this bundle); Language Mechanics – Formal Form 007, Memory Return: Return, Lift, Difference, and Recoverable Occurrence, 29 August 2026, §5; The Dihedral Phase Constraint: Inversion, phase closure, and the central turning lift, canonical edition 22 August 2026, §V]` | Horizon | `O14-01`: a local solution or existence result with Einstein source $T_\psi$, charged Maxwell source and the record $R_{n+1}=\operatorname{snoc}(R_n,r_n)$, $r_n=(\Theta_n,x_n)$ (§9.3.1). Depends on the `O22-01` remainder and `O25-01`. |
| `H-04` | Einstein–Yang–Mills–Higgs–Dirac solution | `APERTURE[new; searched: Unified Field Theory v4.0 and v4.1]` | Horizon | `EYMHD-01`: one concrete global solution with global bundles, declared content, source terms and the full field-equation replay. Depends on `O14-01`, `O25-01`, the `SPINC-01` remainder and `GGROUP-01`. |
| `H-05` | Generic rank-four electromagnetism, electromagnetic $\theta$-density, duality-rotated fields | `APERTURE[new; searched: Unified Field Theory v4.0 and v4.1, §1.2, the coframe read]` | Horizon carrier | `EM4-01`: a rank-four carrier, action, Hodge read, duality convention and $F\wedge F$ receipt. §1.2 fixes the present rank-two simple-form boundary. |
| `H-06` | Varying couplings (fine-structure drift) | `APERTURE[new; searched: Unified Field Theory v4.0 and v4.1]` | Horizon action | `COUP-01`: couplings promoted to fields with their equations of motion, a declared units convention for $q$, and an observable. |
| `M-01` | Neutrino mass carrier and transport into the flavor basis (row O-27) | `APERTURE[new; searched: Unified Field Theory v4.1, §5 and §5.8; Einstein-Dirac-Higgs-Yukawa standard-form record v0.1 (edhy_check.py in this bundle); this edition, §5.8]` | Horizon packet | `NU-01`: one selected Dirac, Majorana/Weinberg or seesaw mass operator, the $Y_e$-basis transport, the PMNS observables, and the selection of one transport of the root plane. Row O-27 keeps its typed horizon: the refusal of the transport as a construction (§5.8) stands, and the operator choice enters with `NU-01`. |
| `M-02` | Native color completion | `APERTURE[new; searched: Unified Field Theory v4.1, §6.2; QFT + Standard Model + Electroweak + QCD: Field-Source Ownership, Constrained Dynamics, Control, and Receipt v0.1, 28 August 2026, §D; papers/09 QFT_STANDARD_MODEL_ELECTROWEAK_QCD_Field_Source_Ownership_v0_1.md]` | Horizon packet | `COLOR-01`: the remaining five color directions, the connection, matter, quantization and gauge-invariant observables. §6.2 fixes the $\mathfrak{su}(2)\hookrightarrow\mathfrak{su}(3)_c$ port. |
| `G-03` | Global gauge group | `EXTERNAL` | Fixed external | `GGROUP-01`: a sourced declaration of $\Gamma\le\mathbb Z_6$, with the common kernel of §6.4 (`U2:G02`). |
| `G-04` | Two-component Weyl display | `EXACT` (`FP:WY01–WY15`) | Finite adapter; closed | `WEYL-01`: the declared $\sigma^\mu,\bar\sigma^\mu$ convention, the chiral-block map and the Clifford-block check of §3.2. |
| `F-05` | Yang–Mills mass gap | `EXTERNAL[Jaffe and Witten, Clay Millennium problem]` | Fixed external | `YM-GAP-01`: an external-problem entry with source, current status and interface boundary. Not a closure target of this paper. |
| `F-06` | Strong-CP origin | `EXTERNAL[measured bound]` | Fixed external | `SCP-01`: a measured-bound receipt and a separately typed candidate-mechanism register. |
| `R-01` | Instrument, state update and record channel downstream of the reader | `APERTURE[new; searched: Unified Field Theory v4.1, §7.2; Quantum Mechanics + Measurement + Dirac: Field-Source Ownership, Control, Return, and Refusal v0.1, 28 August 2026, papers/08 QUANTUM_MECHANICS_MEASUREMENT_DIRAC_Field_Source_Ownership_v0_1.md]` | Horizon interface | `INST-01`: a declared state, instrument, Born rule, update map and append-only record. The root pair supplies the two-setting algebra, the overlap and the doubling circle (§1.7, §1.8, §7.2); the paper stops at (R). |
| `R-02` | TT boundary overlap $\beta_\pm$ | `OPEN-OVERLAP[Ultraviolet Fixed-Point Closure: Gaussian Carrier and Minimum TT Reader v0.6, 25 September 2026; papers/Ultraviolet_Fixed_Point_Closure_Minimum_TT_Reader_v0_6 (1).md]` | Open physical response | `TTB-01`: a concrete $\mathfrak P_{\rm TT}$, $\mathcal B_2(0)$, quotient, response map and explicit evaluation. The finite algebra of the reader is checked in §7.4 and §7.6. |
| `R-03` | Overlap weight $\tfrac12$ of §1.7 read as a physical ratio | `APERTURE[new; searched: Unified Field Theory v4.1, §5.3 and §5.4; this edition, §1.7]` | Horizon map | `HALF-01`: a declared map from the overlap weights, including $p=\tfrac12$, to one input or observable of I5; $m_h/v=\sqrt{2\lambda}$ equals $\tfrac12$ exactly when $\lambda=\tfrac18$ (§1.7). |
| `R-04` | A map from the overlap weights, or from the spectrum $\{\Phi,\Psi\}$, to the zeros of $\xi$ | The reciprocal chart is `EXACT` (§1.6); the map to the zeros: `APERTURE[new; searched: Unified Field Theory v4.1, §1.6 and §7.5; this edition, §1.7]` | Horizon spectral map | `XI-01`: a carrier map carrying $p\mapsto1-p$ or $x\mapsto1-x$ to $s\mapsto1-s$, the spectral data and the map to the zero set, with replay. `XI-01` begins at spectral transport; root, carriage and chart are closed. |
| `Q-01` | Linear Infinity verifier scripts | `EXACT` replay (`HZ02`, 45 checks, five mutation controls); source `CARRIED[Linear Infinity, canonical v0.1, papers/LINEAR_INFINITY_CANONICAL_v0_1.pdf, SHA-256 16b6bd00db89619dc0212c41727b4dd535ec9f6c085ce4a86eaed6f66fa07825; papers/unified-field-theory/ledgers/closure-horizon/linear_infinity_recovery_check.py]` | Recovery replay complete | `linear_infinity_recovery_check.py` and its receipt: root, weld, carriage, projective chart, quotient lift and the $137/548$ companion arithmetic. The Hodge/de Rham, Noether and Bell constructions of those records are `APERTURE[new; searched: Linear Infinity canonical v0.1, papers/LINEAR_INFINITY_CANONICAL_v0_1.pdf; the retained tree of papers/ on origin/main; this edition, §7.3]`. |
| `Q-02` | Closure checker of version 1.0, K1–K26 | `EXACT` (`K42:K01–K26`, 57 checks, 33 mutation controls); historical pair `CARRIED[Unified Field Theory, version 1.0 of 2 December 2026 (unified_field_theory_11.tex in this bundle), check_uft.py SHA-256 fa0872804c950c56175e05e69a33e6761d6a04d51d044f05a9c82193596b5cc7 and RESULTS.txt SHA-256 b3c5374e6dda448e8e70934c3d23cf29289ad897a45f3b8014ca6b273475140a, 129 pass / 0 fail; the bytes are not in this bundle]` (`UFT1:`) | Recovery / revision split; v4.2 receipt closed | `uft_k_check.py`: the K index of this edition, bound to the SHA-256 of unified_field_theory_11.tex, with its dated receipt `K42_Receipt.json`. The historical pair is a distinct revision, named and pinned by hash, and is not replayed here. |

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

The self-sourced Einstein–Maxwell–Dirac system (row O-14) is where that record enters the field equations: step $n+1$ is sourced by step $n$, and the steps form the record $R_{n+1}=\operatorname{snoc}(R_n,r_n)$ with $r_n$ the entry of step $n$. The placement of O-14 at this level is `DECLARED`. No solution or existence result for the system is given here, and the payload $r_n=(\Theta_n,x_n)$ has the typed form of §0, with $x_n$ the declared local fields, currents, stress terms and source data. The stress terms of $x_n$ are `EXACT` for the Dirac and Maxwell fields at first order about a flat constant coframe (§3.6); the Higgs and gauge stress is row O-25, and the solution is fixed by the construction that closes row O-14. Row O-14 keeps its mark (§8.3).

### 9.3.2 The projective read and the oriented return

`EXACT` [`SRC:SR01a–c`, `MCR:M01, M07`]. $U(\pi)=-I$ keeps $I$ and $G$, keeps every line and reverses every vector; $U(\pi)-I=-2I\ne0$ and $I+U(\pi)=0$ (§1.8).

`EXACT` [`SRC:SR02a–e`, `SRC:SR03a–c`]. With $P=\begin{pmatrix}1&2+\sqrt5\\0&\sqrt5\end{pmatrix}$, $PHP^{-1}=M=\begin{pmatrix}1&0\\1&-1\end{pmatrix}$, $M^2=I$ and $\det M=-1$. The fixed addresses $[0{:}1]$ and $[2{:}1]$ of the map $x\mapsto x/(x-1)$ of $M$ are the images of the two eigenlines of $H$, with eigenvalues $-1$ and $+1$, and each eigenline of $H$ meets each eigenline of $S$ at $\pi/4$. The boost $L_M=PL_{\log\Phi}P^{-1}=\begin{pmatrix}1+\sqrt5&-2-\sqrt5\\1&-1\end{pmatrix}$ satisfies $ML_MM=L_M^{-1}$ and keeps $G_M=P^{-\mathsf T}GP^{-1}$. The matrix $U=\mathrm iM$ has $U^2=-I$, $U^4=I$ and $U=ZC_1Z^{-1}$ with $Z=\begin{pmatrix}1&\mathrm i\\0&\mathrm i\end{pmatrix}$; $K=(Z^{-1})^\dagger Z^{-1}=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}$ is positive definite and $U^\dagger KU=K$. The matrices $\mathrm iH$ and $C_1$ have the same spectrum $\{\mathrm i,-\mathrm i\}$.

`EXACT` [`SRC:SR04a–b`]. For unit $m,r\in\mathbb R^2$ with $a=m^{\mathsf T}r$ and $D=mr^{\mathsf T}-rm^{\mathsf T}$: $r=am+D^{\mathsf T}m$ and $a^2+D_{12}^2=1$. For $r=U(\theta)m$, $(a,D_{12})=(\cos\theta,\sin\theta)$. At $\theta=\pi$, $D=0$ and $a=-1$; at $\theta=0$, $D=0$ and $a=+1$. The read of a line identifies $r$ with $-r$; the pair $(a,D)$ separates them.

`EXACT` [`SRC:SR05a–c`, `TTR#12–14, 19`, `MCR:M06`]. $g=U(11\pi/9)$ has order exactly 18 and $g^9=-I$. For $v_0\ne0$, $v_m=g^mv_0=(-1)^mU(2\pi m/9)v_0$; so $v_{m+9}=-v_m$ and $v_{m+18}=v_m$, the 18 vectors are distinct, they lie on 9 distinct lines, and $[v_{m+9}]=[v_m]$. The pair $(a_m,D_m)$ separates all 18 points, and the line separates 9. The square $\mathbb Z/18\to\mathbb Z/9$, $v\mapsto[v]$, commutes with $m\mapsto g^mv_0$ for every $v_0\ne0$. With $k=m\bmod9$ and $o_m=(-1)^m$, the return is $(k,o)\mapsto(k+1\bmod9,-o)$ from $(0,+1)$, $v_m=o_m\,U(2\pi k_m/9)\,v_0$, and at $m=9$ the state is $k=0$ with $o=-1$. The map $m\mapsto-m$ fixes $\{0,9\}$ on $\mathbb Z/18$, and $-I$ is not in the cyclic group of order 9 generated by $U(2\pi/9)$. The map $m\mapsto g^mv_0$ between the cover $\mathbb Z/18\to\mathbb Z/9$ and the cover $\mathbb R^2\setminus\{0\}\to P(\mathbb R^2)$ is `DECLARED` here.

`EXACT` [`SRC:SR05d`]. The sign character $\chi(g^m)=(-1)^m$ takes $-I$ to $-1$. Since $-I=U(\pi/2)^2$ with $U(\pi/2)\in SO(2)$ and every homomorphism $SO(2)\to\mathbb Z/2$ sends a square to $0$, no homomorphism on $SO(2)$ restricts to $\chi$. The orbit map is a map of $\mathbb Z/2$-covers and not the restriction of a group map. The Pin/Spin adapter of §9.3 keeps its mark.

`EXACT` [`RTC:T07–T09`]. The oriented carriers $\mathbb Z/18\to\mathbb Z/9$ and $\mathbb Z/548\to\mathbb Z/274$ have the common form $C_n=\mathbb Z/2n$ over $\mathbb Z/n$ with $\kappa_n(m)=m+n$ and $\iota_n(m)=-m$, and $\operatorname{Fix}(\iota_n)=\{0,n\}$ for $n=9$ and $n=274$ (compare `MFS:F09`). The carriers have $\gcd(18,548)=2$, so a group homomorphism between them has an image of order dividing $2$.

`EXACT` [`HZ16–HZ19`, `HZ03`]. The central fibre is closed. The map $\jmath:C_{18}\to C_{548}$, $[m]\mapsto[274m]$ is well defined, with $\jmath(0)=0$, $\jmath(9)=274$, $\ker\jmath=\{0,2,\dots,16\}\cong C_9$ and image $\{0,274\}\cong C_2$, and $\jmath\circ\iota_9=\iota_{274}\circ\jmath=\jmath$. $\operatorname{Hom}(\mathbb Z/18,\mathbb Z/548)=\{0,274\}$: a group map carries the sign and nothing of the position. $\mathbb Z/18\to\mathbb Z/9$ has a homomorphic section and $\mathbb Z/548\to\mathbb Z/274$ has none. The parity tags $\epsilon^{\rm rec}_n=[n]_2$ and $\epsilon^{\rm wheel}_n=[m_n]_2$ keep separate owners. A map of the nine-line wheel into the 548-state address that carries position, with its preservation law, is `APERTURE[new; searched: this edition, §1.6 and §9.3.2]`; by `HZ17` it is not a group homomorphism.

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

Euclid gave the plane and the sum of squares in which $I_2$ and the frame $N$ are exact. Euler gave the exponential of a turn, $U_\theta=\cos\theta\,I+\sin\theta\,C_1$, and its finite step. Gauss gave curvature as a number a surface has apart from any embedding, and Riemann the metric of a manifold with the curvature it carries, and in 1859 the function $\xi$ with its functional equation; Alpöge gave the theorem that places its zeros on the critical line. Maxwell gave the equations of the electromagnetic field, and Hodge the star that writes them as $d$ and ${\star}$ on forms. Boltzmann gave the logarithm of the size of the set of states compatible with a coarse read. Bianchi gave the identity among the curvatures, and Noether the passage from a symmetry to a conserved current. Einstein gave the field equations of 1915 with the unimodular condition, and Lovelock showed that in four dimensions no other second-order tensor is built from a metric. Levi-Civita, Bertotti and Robinson gave the solution of equal radii, and Rainich the converse, that a trace-free stress is the stress of a field. Wittgenstein gave the picture that shows its form and cannot depict it, and Gödel and Rosser the horizon of a formal reader. Dirac gave the equation of the electron and Weyl its two-component chiral display; Belinfante and Rosenfeld gave the symmetric stress of a spinor field. Yang and Mills gave the non-abelian gauge field, Aharonov and Bohm the phase a potential leaves, Wu and Yang the monopole harmonics, and Atiyah and Singer the index of the Dirac operator. Glashow, Weinberg and Salam gave the electroweak group; Higgs, Englert and Brout, and Guralnik, Hagen and Kibble the mechanism that breaks it. Bouchiat, Iliopoulos and Meyer, and Gross and Jackiw gave the anomaly conditions, and Witten the global one. Cabibbo, Kobayashi and Maskawa gave the mixing of flavors; Maki, Nakagawa and Sakata gave the mixing of neutrino flavors, and Chau and Keung the parametrization in which its angles are read. Weinberg in 1979 gave the operator that gives a neutrino a mass without a new particle, and Esteban and coauthors the global analysis of the measured angles. Clauser, Horne, Shimony and Holt gave the operator of the CHSH test, and Tsirelson the bound on its spectrum. Jaffe and Witten stated the mass-gap problem. Engle, Pereira and Rovelli gave the vertex amplitude of covariant loop gravity, and Perez its review; Bruno, Colafranceschi, Mele and Rovelli gave the distributional continuum limit, Han the ultraviolet fixed point of the complete amplitude, and Dittrich and Kogios the graviton of the Area Regge limit. Each is used at the one office that the table of §7 and the ledger of §8.2 give it, and the root adds only the two integer matrices that fix the reference.

---

## Appendix A. Receipts

The bundle is the twenty-one files

    Unified_Field_Theory.md
    uft2_check.py
    einstein_dirac_minimum_check.py
    edhy_check.py                      (26-check carried receipt; header v0.1)
    mirror_fixed_set_check.py          (9 checks; §1.6)
    overlap_half_check.py              (11 checks; §1.7)
    mercy_contact_check.py             (9 checks; §1.8, §9.3.2)
    tt_reader_check.py                 (19 checks; §7.4, §9.3.2)
    critical_line_check.py             (4 checks; §7.5)
    source_reads_check.py              (28 checks; §5.8, §6.1, §7.4, §7.5, §9.3.2)
    minimum_root_check.py              (8 checks; §1.9)
    lqg_interface_check.py             (6 checks; §7.6)
    root_tt_contact_adapter_check.py   (9 checks; §7.4, §7.6, §9.3.2)
    uft_k_check.py                     (57 checks, 33 mutation controls; K42:; §3.3, §3.5, §7)
    weyl_chiral_check.py               (29 checks; FP:WY, FP:CH; §3.2, §8.1)
    dirac_stress_check.py              (20 checks; FP:DS, FP:OT; §3.6)
    spinc_check.py                     (13 checks; FP:SC; §3.5)
    horizon_custody_check.py           (38 checks; HZ; pinned here, replayed from the clone root)
    K42_Receipt.json                   (the dated receipt of uft_k_check.py)
    unified_field_theory_11.tex        (the source of K1–K26, replayed by uft_k_check.py)
    UFT2_SHA256SUMS

`uft2_check.py` verifies `UFT2_SHA256SUMS` (`M01`: the paper, itself, the eighteen pinned records), checks the pinned hashes of the earlier receipts (`M02`), reads the paper for its text gates (`M03`–`M04`, `M07`–`M08`, and `M06` for the typing of every status mark and every named citation), checks that the bundle root holds exactly these twenty-one files (`M05`), runs the other checks in exact rational and symbolic arithmetic, and replays fifteen earlier receipts under their pinned hashes. A missing, altered or legacy file is a FAIL. The hashes are in `UFT2_SHA256SUMS`, not in this text. The `U2:` address names every check of the script, `U2:M01–M08` included.

Run in the bundle directory: `python3 -I uft2_check.py` and `sha256sum -c UFT2_SHA256SUMS`. The checkers `critical_line_check.py`, `source_reads_check.py` and `uft_k_check.py` need `mpmath` beside `sympy`.

The custody of the release tree is a separate address. The tree is the merge of the branch `uft-v4-1` (head 6ff4b08, Unified Field Theory v4.1) and the branch of the closure-horizon ledger (head 558467c), and `horizon_custody_check.py` addresses its files by repo-relative path. In a fresh clone of the branch `uft-v4-2` the command `python3 -I papers/unified-field-theory/ledgers/closure-horizon/horizon_custody_check.py` prints `HORIZON_CUSTODY PASS=38 FAIL=0` with tree digest `TREE=b48fea0a320cb3abd83dbd6c2e8451deb2e764b61c1fa3e8145f8fedca9b670f`. The earlier staged-directory result of 24 checks is superseded by it. In the clone, `python3 -I papers/unified-field-theory/ledgers/closure-horizon/uft_k_check.py` prints `K42 PASS=57 MUTATIONS_REJECTED=33 FAIL=0`.

Result: 98 checks, 0 fail (75 `U2:` checks other than the gates, 8 gate checks `M01`–`M08`, and 15 replay checks). The earlier receipt `EH:E01` names the seam generator $S$ as $K$ in its printed $T_3$ line. The earlier receipts replay at 44, 26, 9, 11, 9, 19, 4, 28, 8, 6 and 9 checks, 0 fail, and the four checkers of this edition at 57 (with 33 mutation controls), 29, 20 and 13, 0 fail.

## References

1. Euclid. *Stoicheia* (Elements). Alexandria, c. 300 BCE.

2. Leonhard Euler. *Introductio in analysin infinitorum* (Introduction to the Analysis of the Infinite). Lausanne: Marc-Michel Bousquet, 1748. Volume 1, chapter 8.

3. Carl Friedrich Gauss. "Disquisitiones generales circa superficies curvas" (General Investigations of Curved Surfaces). *Commentationes Societatis Regiae Scientiarum Gottingensis Recentiores* 6 (1828): 99–146.

4. Bernhard Riemann. "Über die Hypothesen, welche der Geometrie zu Grunde liegen" (On the Hypotheses Which Lie at the Foundations of Geometry), lecture of 1854. *Abhandlungen der Königlichen Gesellschaft der Wissenschaften zu Göttingen* 13 (1868): 133–152. "Über die Anzahl der Primzahlen unter einer gegebenen Grösse" (On the Number of Primes Less Than a Given Magnitude). *Monatsberichte der Königlich Preußischen Akademie der Wissenschaften zu Berlin* (November 1859): 671–680.

5. James Clerk Maxwell. "A Dynamical Theory of the Electromagnetic Field." *Philosophical Transactions of the Royal Society of London* 155 (1865): 459–512.

6. Ludwig Boltzmann. "Über die Beziehung zwischen dem zweiten Hauptsatze der mechanischen Wärmetheorie und der Wahrscheinlichkeitsrechnung respective den Sätzen über das Wärmegleichgewicht" (On the Relation between the Second Law of the Mechanical Theory of Heat and the Calculus of Probabilities, Respectively the Propositions on Thermal Equilibrium). *Sitzungsberichte der Kaiserlichen Akademie der Wissenschaften in Wien, Mathematisch-Naturwissenschaftliche Classe* 76 (1877): 373–435.

7. Luigi Bianchi. "Sui simboli a quattro indici e sulla curvatura di Riemann" (On the Four-Index Symbols and on Riemann's Curvature). *Atti della Reale Accademia dei Lincei, Rendiconti*, series 5, 11 (1902): 3–7.

8. Albert Einstein. "Die Feldgleichungen der Gravitation" (The Field Equations of Gravitation). *Sitzungsberichte der Königlich Preußischen Akademie der Wissenschaften zu Berlin* (1915): 844–847.

9. Tullio Levi-Civita. "Realtà fisica di alcuni spazii normali del Bianchi" (Physical Reality of Certain Normal Spaces of Bianchi). *Atti della Reale Accademia dei Lincei, Rendiconti*, series 5, 26 (1917): 519–531.

10. Emmy Noether. "Invariante Variationsprobleme" (Invariant Variation Problems). *Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse* (1918): 235–257.

11. Ludwig Wittgenstein. "Logisch-philosophische Abhandlung." *Annalen der Naturphilosophie* 14 (1921): 185–262; in English, *Tractatus Logico-Philosophicus*, translated by C. K. Ogden (London: Kegan Paul, Trench, Trubner, 1922). *Philosophische Untersuchungen* (Philosophical Investigations), translated by G. E. M. Anscombe (Oxford: Basil Blackwell, 1953).

12. George Yuri Rainich. "Electrodynamics in the General Relativity Theory." *Transactions of the American Mathematical Society* 27 (1925): 106–136.

13. Paul A. M. Dirac. "The Quantum Theory of the Electron." *Proceedings of the Royal Society of London A* 117 (1928): 610–624.

14. Hermann Weyl. "Elektron und Gravitation I" (Electron and Gravitation I). *Zeitschrift für Physik* 56 (1929): 330–352.

15. Kurt Gödel. "Über formal unentscheidbare Sätze der *Principia Mathematica* und verwandter Systeme I" (On Formally Undecidable Propositions of *Principia Mathematica* and Related Systems I). *Monatshefte für Mathematik und Physik* 38 (1931): 173–198.

16. J. Barkley Rosser. "Extensions of Some Theorems of Gödel and Church." *Journal of Symbolic Logic* 1 (1936): 87–91.

17. Frederik J. Belinfante. "On the Current and the Density of the Electric Charge, the Energy, the Linear Momentum and the Angular Momentum of Arbitrary Fields." *Physica* 7 (1940): 449–474.

18. Léon Rosenfeld. "Sur le tenseur d'impulsion-énergie" (On the Energy-Momentum Tensor). *Mémoires de l'Académie Royale de Belgique, Classe des Sciences* 18, no. 6 (1940): 1–30.

19. W. V. D. Hodge. *The Theory and Applications of Harmonic Integrals*. Cambridge: Cambridge University Press, 1941.

20. Chen Ning Yang. With Robert L. Mills: "Conservation of Isotopic Spin and Isotopic Gauge Invariance." *Physical Review* 96 (1954): 191–195. With Tai Tsun Wu: "Dirac Monopole without Strings: Monopole Harmonics." *Nuclear Physics B* 107 (1976): 365–380.

21. Yakir Aharonov and David Bohm. "Significance of Electromagnetic Potentials in the Quantum Theory." *Physical Review* 115 (1959): 485–491.

22. Bruno Bertotti. "Uniform Electromagnetic Field in the Theory of General Relativity." *Physical Review* 116 (1959): 1331–1333.

23. Ivor Robinson. "A Solution of the Maxwell–Einstein Equations." *Bulletin de l'Académie Polonaise des Sciences, Série des sciences mathématiques, astronomiques et physiques* 7 (1959): 351–352.

24. Sheldon L. Glashow. "Partial-Symmetries of Weak Interactions." *Nuclear Physics* 22 (1961): 579–588.

25. Ziro Maki, Masami Nakagawa and Shoichi Sakata. "Remarks on the Unified Model of Elementary Particles." *Progress of Theoretical Physics* 28 (1962): 870–880.

26. Nicola Cabibbo. "Unitary Symmetry and Leptonic Decays." *Physical Review Letters* 10 (1963): 531–533.

27. Peter W. Higgs. "Broken Symmetries and the Masses of Gauge Bosons." *Physical Review Letters* 13 (1964): 508–509.

28. François Englert and Robert Brout. "Broken Symmetry and the Mass of Gauge Vector Mesons." *Physical Review Letters* 13 (1964): 321–323.

29. Gerald S. Guralnik, Carl R. Hagen and Thomas W. B. Kibble. "Global Conservation Laws and Massless Particles." *Physical Review Letters* 13 (1964): 585–587.

30. Steven Weinberg. "A Model of Leptons." *Physical Review Letters* 19 (1967): 1264–1266. "Baryon- and Lepton-Nonconserving Processes." *Physical Review Letters* 43 (1979): 1566–1570.

31. Abdus Salam. "Weak and Electromagnetic Interactions." In *Elementary Particle Theory: Relativistic Groups and Analyticity* (Nobel Symposium 8), edited by Nils Svartholm. Stockholm: Almqvist and Wiksell, 1968: 367–377.

32. Michael F. Atiyah and Isadore M. Singer. "The Index of Elliptic Operators: I." *Annals of Mathematics* 87 (1968): 484–530.

33. John F. Clauser, Michael A. Horne, Abner Shimony and Richard A. Holt. "Proposed Experiment to Test Local Hidden-Variable Theories." *Physical Review Letters* 23 (1969): 880–884.

34. David Lovelock. "The Einstein Tensor and Its Generalizations." *Journal of Mathematical Physics* 12 (1971): 498–501.

35. Claude Bouchiat, John Iliopoulos and Philippe Meyer. "An Anomaly-Free Version of Weinberg's Model." *Physics Letters B* 38 (1972): 519–523.

36. David J. Gross and Roman Jackiw. "Effect of Anomalies on Quasi-Renormalizable Theories." *Physical Review D* 6 (1972): 477–493.

37. Makoto Kobayashi and Toshihide Maskawa. "CP-Violation in the Renormalizable Theory of Weak Interaction." *Progress of Theoretical Physics* 49 (1973): 652–657.

38. Boris S. Tsirelson. "Quantum Generalizations of Bell's Inequality." *Letters in Mathematical Physics* 4 (1980): 93–100.

39. Edward Witten. "An SU(2) Anomaly." *Physics Letters B* 117 (1982): 324–328. With Arthur Jaffe: "Quantum Yang–Mills Theory." Official description of the Yang–Mills existence and mass gap problem, Clay Mathematics Institute, Millennium Prize Problems, 2000.

40. L.-L. Chau and W.-Y. Keung. "Comments on the Parametrization of the Kobayashi-Maskawa Matrix." *Physical Review Letters* 53 (1984): 1802–1805.

41. Ivan Esteban, M. C. Gonzalez-Garcia, Michele Maltoni, Ivan Martinez-Soler, João Paulo Pinheiro and Thomas Schwetz. "NuFit-6.0: Updated Global Analysis of Three-Flavor Neutrino Oscillations." *Journal of High Energy Physics* 12 (2024): 216. arXiv:2410.05380.

42. Levent Alpöge. Proof of the Riemann hypothesis, announced 20 November 2026 (alpo.ge/remark.pdf). Lean library certified by the Lean FRO and the Mathlib Initiative, "Lean verification of the Riemann Hypothesis," Lean community blog, 21 November 2026: https://leanprover-community.github.io/blog/posts/riemann-hypothesis/.

43. Jonathan Engle, Roberto Pereira and Carlo Rovelli. "The Loop-Quantum-Gravity Vertex Amplitude." *Physical Review Letters* 99 (2007): 161301. doi:10.1103/PhysRevLett.99.161301.

44. Alejandro Perez. "The Spin-Foam Approach to Quantum Gravity." *Living Reviews in Relativity* 16 (2013): 3. doi:10.12942/lrr-2013-3.

45. M. Bruno, E. Colafranceschi, F. M. Mele and C. Rovelli. "Structure of the Continuum Limit of Spin Foams." *Physical Review D*, accepted 5 August 2026. arXiv:2603.16999 [gr-qc]. doi:10.1103/7493-9nb7.

46. Muxin Han. "Ultraviolet Fixed Point in Covariant Loop Quantum Gravity." *Physical Review D* 114 (2026): 044040. doi:10.1103/d8s7-jqfl. arXiv:2602.18665.

47. Bianca Dittrich and Athanasios Kogios. "From Spin Foams to Area Metric Dynamics to Gravitons." *Classical and Quantum Gravity* 40 (2023): 095011. doi:10.1088/1361-6382/acc5d9. arXiv:2203.02409.
