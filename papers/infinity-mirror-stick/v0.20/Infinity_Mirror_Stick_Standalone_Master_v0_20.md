---
title: "Infinity Mirror Stick"
subtitle: "The Yang--Mills Mass-Gap Resolution: Exact Spectral Chain and Physical Falsifier"
author: "Anthony Vito Coppa"
date: "11 December 2026"
documentclass: article
papersize: letter
fontsize: 10pt
geometry: "top=22mm,bottom=23mm,left=24mm,right=24mm"
linestretch: 1.075
colorlinks: true
linkcolor: "black"
urlcolor: "blue"
header-includes:
  - \usepackage{tgpagella}
  - \usepackage{newpxmath}
  - \usepackage{microtype}
  - \usepackage{booktabs}
  - \usepackage{mathtools}
  - \usepackage{amssymb}
  - \usepackage{fancyhdr}
  - \usepackage{enumitem}
  - \usepackage{needspace}
  - \usepackage{longtable}
  - \pagestyle{fancy}
  - \fancyhead[L]{\footnotesize Infinity Mirror Stick}
  - \fancyhead[R]{}
  - \fancyfoot[C]{\footnotesize \thepage}
  - \setlength{\headheight}{14pt}
---


## Abstract

*Infinity Mirror Stick* gives a self-contained derivation through the root, its signed and axial transports, a selected Higgs--Dirac two-state contact, a four-dimensional coframe and regular classical Suture Hamiltonian, the complete eight-vertex curvature complex, the $D_4$-equivariant $\mathfrak{su}(3)$ color bracket, an interacting gauge-invariant $SU(2)$ plaquette Hamiltonian, its fixed-lattice representation-regulator convergence, and the conditional spectral-transfer and vacuum-cyclic observable theorems. The ultraviolet gravitational carrier and the transverse-traceless boundary test enter in their distinct physical sector. These statements meet at an affirmative physical prediction: the four-dimensional pure quantum Yang--Mills continuum is expected to have an isolated physical vacuum with a strictly positive mass gap for every compact simple gauge group. The manuscript gives the precise vanishing-energy and Euclidean-time falsifiers. Finite and conditional proofs retain their earned statuses, and the independent continuum claim is presented as the author's declared test. Every indispensable internal algebraic dependency is evaluated in the present text; external results are credited in a bibliography at the end.




## 0. Physical proposition, exact jurisdiction and falsifier

Fix the reading jurisdiction before typing the physical assertion:

$$
\Gamma_J=(\mathrm{Condition},\mathrm{Constraint},\mathrm{SourceAuthority},\mathrm{Namespace}),
\qquad \mathsf{Ad}(x)\Longrightarrow C_J(x).
\tag{0.1}
$$

The source namespace reserves $\varnothing=\mathsf{UNTYPEABLE}$ and $\emptyset_{\rm set}$ for set-theoretic emptiness. Here a *proof* means an inference established on its specified carrier. A *physical prediction* is an affirmative claim awaiting its complete target-theory test. Both keep a named source, an operation, a resolution, and a falsifier or proof obligation; no earlier receipt is overwritten.

**Physical prediction (IMS-PHY-01; author-asserted).** For every compact simple gauge group $G$, there exists a nontrivial axiomatic pure Yang--Mills theory on four-dimensional spacetime whose positive-energy physical Hamiltonian has one vacuum and a strictly positive excitation threshold:

$$
\boxed{\begin{gathered}
\forall G\in\mathsf{CompactSimple}:\quad
\mathsf E_G\ \land\ \exists\Delta_G>0,\\
H_G=H_G^*\succeq0,\qquad
\ker H_G=\mathbb C\Omega_G,\\
H_G\succeq\Delta_G(I-P_{0,G}),\qquad
P_{0,G}=|\Omega_G\rangle\langle\Omega_G|.
\end{gathered}}
\tag{13.2ae}
$$

The inequality is interpreted in the quadratic-form sense after gauge reduction and physical energy normalization. $\mathsf E_G$ includes construction of the nontrivial interacting continuum quantum theory and the accepted axiomatic quantum-field requirements. This article **claims** the physical proposition posed in the original quantum Yang--Mills specification [1], with the non-Abelian field carrier inherited from [2]; the exact finite and conditional theorems below give its mathematical route. No unconditional proof of the universal continuum proposition is in the current source packet.

**Decisive spectral falsifier.** Within the same specified physical continuum realization, the strict-gap predicate fails exactly when the positive-energy vacuum is accompanied by a normalized sequence of vacuum-orthogonal physical states with vanishing energy expectation:

$$
\boxed{\begin{gathered}
\exists G,\quad \exists(\psi_n)_{n\ge1}
\subset\mathcal Q(H_G)\cap\Omega_G^\perp,\\
\|\psi_n\|=1,\qquad
\langle\psi_n,H_G\psi_n\rangle\longrightarrow0.
\end{gathered}}
\tag{13.2af}
$$

For a fixed nonnegative self-adjoint $H_G$ with a rank-one kernel, (13.2af) is equivalent to $\inf\operatorname{spec}(H_G|_{\Omega_G^\perp})=0$. A different, unrelated continuum theory does not falsify an existential statement about a specified admissible realization. The same physical theory and its physical quotient must be tested.

The exact-read resolution separates the work into **root algebra**, **finite physical gauge witness**, **regulated spectral carriage**, and **continuum/observable admission**. Each arrow below is typed at entry.




## 1. Typed admission, source reference and non-erasing return

**Condition.** The fixed jurisdiction is (0.1), with the same declared reader and source/namespace context.

The present namespace reserves $\varnothing$ for **UNTYPEABLE** and $\emptyset_{\rm set}$ for set-theoretic emptiness. Native zeros of scalars, vectors, residuals, forms, and representations remain native to their respective carriers.

A claim is admissible at a stated resolution only if its objects and operations are typed, its transport preserves the promised relations, its reader is declared, and its evidence does not exceed the proof's scope. Language Mechanics fixes Form as held difference, Fit as witnessed compatibility, and Function as a continuing, recognizable operation:

$$
\mathrm{Form}\;\Lambda\;\mathrm{Fit}\;\Delta\;\mathrm{Function}.
\tag{0.2}
$$

For $r:X\to Y$, define $x\sim_r y$ precisely when $r(x)=r(y)$. If an admitted $T$ respects $\sim_r$, it induces $\bar T$ on $X/{\sim_r}$, and

$$
\boxed{r(Tx)=r(x)\quad\Longleftrightarrow\quad\bar T([x]_r)=[x]_r.}
\tag{0.3}
$$

**Constraint.** The quotient equality is a fixed-point test at the reader resolution. Full-state equality requires its own operator. The source address and comparison contract precede the occurrence record.

**Closed-phase statement (CP-01).** With an adequate source- and resolution-indexed receipt, the applicable return datum is

$$
\boxed{\begin{aligned}
r(T^k x)&=r(x),\\
\varepsilon_r(T^k;x)&=0,\\
\Delta_{\mathrm{carried}}&\text{ remains addressable},\\
M_{n+k}&\ne M_n.
\end{aligned}}
\tag{CP.1}
$$

Here $k>0$, the transport and comparison are admissible, and the record distinguishes occurrences. The carried difference may be zero or nonzero on a particular path; the guarantee is its typed availability, not a manufactured nonzero value. This is the source-defined distinction **CENTER CLOSES $\mid$ SCOPE OPENS**, preserved without promoting recorded succession to physical entropy production.

### 1.1. Operational measurement and continuation criteria

For a physical preparation $P$, transformation $\mathcal E_T$, and positive-operator-valued measurement $(E_a)_a$, the standard quantum measurement formula is

$$
p(a\mid P,T,M)=\operatorname{tr}\bigl(E_a\mathcal E_T(\rho_P)\bigr),
\qquad E_a\succeq0,\quad \sum_aE_a=I.
\tag{0.4}
$$

The International Vocabulary of Metrology (JCGM 200:2012) separately defines a measurand, measurement procedure, calibration, measurement uncertainty, metrological traceability and measurement model. The GUM (JCGM 100:2008) supplies the uncertainty-accounting convention. The mathematical residual in (CP.1) belongs to the chosen reader; empirical measurement uncertainty belongs to the instrument and calibration.

For a constrained transition $F:X\times U\to X$ with viable domain $V$, the admissible-action set is the standard controlled-dynamics relation

$$
U_V(x)=\{u\in U:F(x,u)\in V\}.
\tag{0.5}
$$

The measurement and viability readings carry their specified empirical and controlled-dynamics conditions.


### 1.2. Minimum physical reads: mode, interval, invariant, cyclic read, return

The names below denote relations in their stated carriers. A mode requires a field and a wave-vector; an interval requires a metric and a curve; an invariant requires a group action and its fixed datum; a cyclic read requires a selected state and a period; memory return requires a reference, two addresses, and an invertible receipt operation on the recorded sequence.

| Term | Minimum equation | Carrier and scope |
|---|---|---|
| Light: null mode | $F_{\mu\nu}$, $k\ne0$, $g(k,k)=0$ | Maxwell field; geometric-optics null direction (§7). |
| Time: metric interval | $c^2d\tau^2=-g_{\mu\nu}dx^\mu dx^\nu$ | Timelike curve and future orientation (§7); null curves have $d\tau=0$. |
| Higgs: nonzero invariant | $u_*=\mathcal H_{\rm vac}^\dagger\mathcal H_{\rm vac}>0$, $U_{\rm em}\mathcal H_{\rm vac}=\mathcal H_{\rm vac}$ | Electroweak scalar and neutral stabilizer (§1). |
| Clock: cyclic read | $P_R(s+2\pi/\sqrt5)=P_R(s)$, $\mathcal A_Q(P_R(s))=P_c$ | Specified Dirac mode (§8); physical preparation PREP-01. |
| Memory: addressed return | $r_j=(\Theta_j,u_j)$, $\Delta u=u_1-u_0$, $M_{j+1}=\operatorname{snoc}(M_j,r_{j+1})$ | Contact comparison and recoverable occurrence; physical recording INST-01. |

The complete neutral-vacuum operation is the following typed specialization. The electromagnetic group and the root-plane rotation occupy distinct representation spaces:

$$
\boxed{\begin{aligned}
\mathrm{Field:}\quad&\mathcal H_0=\mathcal H_{\rm vac},\qquad u_j=\mathcal H_j^\dagger\mathcal H_j,\\
\mathrm{Turn:}\quad&\mathcal H_1=U_{\rm em}(\theta)\mathcal H_0=\mathcal H_0,\quad
U_{\rm em}(\theta)=e^{i\theta Q_{\rm em}},\\
\mathrm{Fit:}\quad&\Delta u=u_1-u_0=0,\\
\mathrm{Memory:}\quad&r_j=(\Theta_j,u_j),\qquad
M_{n+1}=\operatorname{snoc}(M_n,r_1),\quad r_0\in M_n.
\end{aligned}}
\tag{0.6}
$$

Equation (0.6) proves the **scalar comparison** for the specified vacuum rotation, using (1.3). The `snoc` equation defines the **occurrence record**, whose prefix and last entry are recoverable. The actual coupling, outcome and storage medium of a laboratory measurement retain INST-01. For general nontrivial lifts, the occurrence construction additionally records the path, represented difference and lifted endpoint; those data are not replaced by the scalar $u$.




## 2. The neutral Higgs contact and four-law constraint

The scalar vacuum and its electroweak placement have the classical source lineage of Higgs, Englert--Brout and Weinberg [19--21]. For the electroweak doublet $\mathcal H\in\mathbb C^2$, set $u=\mathcal H^\dagger\mathcal H$ and, under the specified renormalizable potential,

$$
V(u)=-\mu_H^2u+\lambda_Hu^2,
\qquad \mu_H^2,\lambda_H>0.
\tag{1.1}
$$

The stationary vacuum magnitude satisfies

$$
\partial_uV=0\quad\Longrightarrow\quad
\boxed{u_*=\frac{\mu_H^2}{2\lambda_H}>0.}
\tag{1.2}
$$

In the chosen neutral vacuum, with the electroweak charge operator $Q_{\rm em}$,

$$
\boxed{Q_{\rm em}\mathcal H_{\rm vac}=0,
\qquad e^{i\alpha Q_{\rm em}}\mathcal H_{\rm vac}=\mathcal H_{\rm vac}.}
\tag{1.3}
$$

In the Standard Model Higgs doublet with hypercharge $Y_{\mathcal H}=1$, the generators are $T_3=\operatorname{diag}(1,-1)/2$ and $Q_{\rm em}=T_3+Y_{\mathcal H}I/2=\operatorname{diag}(1,0)$. The representative $\mathcal H_{\rm vac}=(0,v/\sqrt2)^{\mathsf T}$ with $v^2/2=u_*$ satisfies (1.3) by direct multiplication. This fixes the electromagnetic vacuum identity within the doublet representation, not the separate root-plane rotation.

The vacuum magnitude is nonzero and its electromagnetic stabilization residual vanishes. The electroweak couplings retain their measured/input coordinates (the electroweak representation and coupling inputs specified here).


### 2.1. Chiral orientation and the Higgs-marked root turn

In the fixed Standard Model lepton representations, the electron Yukawa term and its central signs are

$$
\mathcal L_{Y,e}=-y_e\overline L_L\mathcal H e_R+\mathrm{h.c.},\qquad
\begin{array}{c|cccc}
&\overline L_L&\mathcal H&e_R&\overline L_L\mathcal H e_R\\\hline
\text{spatial }2\pi&-&+&-&+\\
\text{weak center }-I_2&-&-&+&+
\end{array}.
\tag{1.4}
$$

Fix the row order (spatial turn, weak center), fermion column order $(\overline L_L,e_R)$, and the rule that a negative factor sign is $1$ and a positive sign is $0$. The operation-to-fermion incidence matrix and its shared-sign count are

$$
A=\begin{pmatrix}1&1\\1&0\end{pmatrix},\qquad
K=AA^{\mathsf T}=\begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad K-I=A.
\tag{1.5}
$$

The bipartite sign graph is the four-vertex path $e_R-s-\overline L_L-w$, with $s$ the spatial turn and $w$ the weak center. The only graph automorphisms are identity and full reversal; the reversal is the unique side-exchanging automorphism pairing vertices of equal degree. Hence the degree-identified endomorphism is $Q_Y=A$. The weak-center Higgs sign mark and the ordered commutators give

$$
\boxed{
Q_Y=Q=\begin{pmatrix}1&1\\1&0\end{pmatrix},\quad
P_{H,\rm sign}=\operatorname{diag}(0,1),\quad
[Q,P_{H,\rm sign}]=\Omega,\quad
[Q,\Omega]=G.
}
\tag{1.6}
$$

The chiral sign difference fixes the Higgs-marked root-plane turn $C_1=-\Omega$ under the stated degree pairing and factor order. Reordering both bases simultaneously conjugates the representation, preserving its typed orientation. The free Dirac equality $A_1=Q$ is derived independently in §8 at the marked observer-relative contact.

The five-office thermodynamic form is

$$
\mathcal T_{\rm cal}=(A,G_{\rm gate},C,B,\Pi_{\rm contact}),
\tag{2.1}
$$

where address, gate, carrier, boundary and contact specify the reading of a law. Every physical law additionally retains its classical premise.

**Zeroth law.** A transitive equilibrium relation provides a temperature coordinate within a declared calibration domain: $x\sim_Ty\iff T(x)=T(y)$.

**First law.** For a closed system with heat into the system and work performed by the system,

$$
\boxed{\Delta U=Q_{\rm heat}-W.}
\tag{2.2}
$$

An autonomous Hamiltonian additionally has $\dot H=\{H,H\}+\partial_tH=0$.

**Second law.** Under the declared reservoir/process hypotheses,

$$
\boxed{\Delta S_{\rm th}-\int\frac{\delta Q_{\rm heat}}{T}=S_{\rm gen}\ge 0.}
\tag{2.3}
$$

At an isolated boundary $\Delta S_{\rm th}\ge0$. The inequality orders actual thermodynamic processes; it is not inferred from a sequence index alone.

**Third law.** In the Nernst domain,

$$
\boxed{\lim_{T\to0^+}[S_{\rm th}(T,x_2)-S_{\rm th}(T,x_1)]=0.}
\tag{2.4}
$$

The four laws supply the equilibrium, exchange, entropy and limiting-reference conditions (*Thermodynamics Inside Constraint*, §§1–6). Physical recording enters through the instrument condition INST-01.




## 3. The integer root, mirror extensions, and axial transport

Let
\[
1\longrightarrow K\longrightarrow\widetilde G
\xrightarrow{\rho_G}G\longrightarrow1,\qquad
K\subseteq Z(\widetilde G),
\tag{3.1}
\]
be a central extension. For \(A,x\in\widetilde G\), set
\[
R_A(x)=A^{-1}xA,\qquad
\lambda_A(x)=x^{-1}A^{-1}xA.
\tag{3.2}
\]
On the inverse image of the centralizer of \(\rho_G(A)\),
\[
x\in\rho_G^{-1}(C_G(\rho_G(A))),
\quad
\rho_G(R_A(x))=\rho_G(x),
\quad
\rho_G(\lambda_A(x))=e_G,
\quad
\lambda_A(x)\in K.
\tag{3.3}
\]
The group identity \(R_A(x)=x\lambda_A(x)\) and centrality of \(K\) give, for the specified second-order update,
\[
x_{n+1}=R_A(x_n)x_{n-1}
=x_nx_{n-1}\lambda_A(x_n),
\qquad
\bar x_{n+1}=\bar x_n\bar x_{n-1},
\quad \bar x_n=\rho_G(x_n).
\tag{3.4}
\]
The last equality follows from the homomorphism law for \(\rho_G\).

**An explicit standard model of the group calculation.**
Take the real Heisenberg group \(\mathsf H_3=\mathbb R^2\times\mathbb R\) with multiplication
\[
(u,z)(v,w)=
\left(u+v,z+w+\tfrac12\omega(u,v)\right),
\qquad
\omega(u,v)=u_1v_2-u_2v_1.
\tag{3.5}
\]
Its center is \(\{(0,z)\}\), and the quotient is \((\mathbb R^2,+)\). For fixed \(A=(a,\alpha)\) and \(x=(u,z)\), direct multiplication gives
\[
R_A(u,z)=(u,z+\omega(u,a)),\qquad
\boxed{\lambda_A(u,z)=(0,\omega(u,a)).}
\tag{3.6}
\]
Thus the central residue may be nonidentity. For \(a=(1,0)\) and \(u=(0,1)\), it is \((0,-1)\).

The quotient of (3.4) is the connected, simply connected abelian Lie group \(\mathbb R^2\); its universal covering homomorphism is the identity. The same specified recurrence therefore has the exact additive form
\[
u_{n+1}=u_n+u_{n-1},
\qquad
\begin{pmatrix}u_{n+1}\\u_n\end{pmatrix}
=
\underbrace{\begin{pmatrix}1&1\\1&0\end{pmatrix}}_{Q}
\begin{pmatrix}u_n\\u_{n-1}\end{pmatrix}.
\tag{3.7}
\]
For a general quotient \(G\), the same additive step holds if the trajectory lies in a **connected abelian Lie subgroup \(H\le G\)** and \(p:\mathfrak h\to H\) is its universal covering homomorphism. This is precisely the content of the previously named Abelian-cover hypothesis, now stated at the point of use. Directly,
\[
p(X_n+X_{n-1})=p(X_n)p(X_{n-1})=\bar x_{n+1}.
\tag{3.8}
\]
The characteristic equation \(\det(\lambda I-Q)=\lambda^2-\lambda-1\) gives \(\Phi=(1+\sqrt5)/2\) and \(-\Phi^{-1}\).

The Heisenberg extension is the conventional symplectic example of a central extension. Magnetic translations of a charged particle in an electromagnetic field provide an established quantum-field application of central phase factors. The **second-order update (3.4) is a specified dynamical rule**; the group law alone does not prescribe that update. Independently, the ordered Yukawa-sign incidence fixes \(Q\) as a root matrix, and §7 constructs the marked helicity-resolved Dirac operator using that matrix. Equality of the two matrix displays follows from their specified constructions; the physical selection is retained at PREP-01.

---

On $\mathbb R^2$, set

$$
\Omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad
C_1=-\Omega,\quad G=[Q,\Omega]=\begin{pmatrix}-2&1\\1&2\end{pmatrix},
\quad H=\frac{G}{\sqrt5},\quad S=\frac{2Q-I}{\sqrt5}.
\tag{4.1}
$$

Direct multiplication yields

$$
\boxed{G^2=5I,\quad C_1^2=-I,\quad H^2=S^2=I,\quad HC_1=S,\quad HSH=-S.}
\tag{4.2}
$$

The compact and axial groups are respectively

$$
U_\theta=e^{\theta C_1}=\cos\theta\,I+\sin\theta\,C_1,
\qquad L_t=e^{tS}=\cosh t\,I+\sinh t\,S.
\tag{4.3}
$$

Their exact relations include

$$
\boxed{U_\pi=-I,\quad H U_\theta H=U_{-\theta},\quad
L_t^{\mathsf T}GL_t=G,\quad H L_tH=L_{-t}.}
\tag{4.4}
$$

For $\ell=\log\Phi$,

$$
\boxed{L_\ell=\frac{Q+2I}{\sqrt5},\qquad L_{2\ell}=Q^2.}
\tag{4.5}
$$

Here $\ell$ is the scalar step, $L_\ell$ is a **matrix**, and $Q^2$ is an integer transport. Their types remain distinct. $G$ has signature $(1,1)$; hence $G\oplus I_2$ has one negative and three positive eigenvalues, matching the mostly-plus spacetime convention $(-,+,+,+)$.

The trigonometric coordinates $a=\cos\theta$, $d=\sin\theta$ satisfy $a^2+d^2=1$, $a'=-d$, $d'=a$. The tangent $d/a$ is a local projective chart where $a\ne0$. Its chart horizon occurs at $\theta=\pi/2+k\pi$; antipodal cancellation occurs at $\theta=\pi$; full circular return occurs at $\theta=2\pi$. (The turning equations are evaluated explicitly above.)


### 3.1. Modular geodesic, Riemannian metric and the Levi-Civita lift

For $Q^2=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)\in SL(2,\mathbb Z)$, $\operatorname{tr}(Q^2)=3$, the least absolute trace of a hyperbolic integer element in $SL(2,\mathbb Z)$. Its projective fixed points are $\Psi,\Phi$, the roots of $z^2-z-1=0$. In the Poincaré upper half-plane $\mathbb H=\{x+iy:y>0\}$, define the connecting geodesic $\mathcal A_{\sqrt5}:=\{x+iy\in\mathbb H:(x-\tfrac12)^2+y^2=\tfrac54\}$. Then

$$
\boxed{\left(x-\frac12\right)^2+y^2=\frac54,\qquad i\in\mathcal A_{\sqrt5}.}
\tag{4.6}
$$

The translation length, determined by the hyperbolic trace formula, is

$$
\ell_{\mathbb H}(Q^2)
=2\operatorname{arcosh}\frac32=4\log\Phi,
\qquad \ell_{\mathbb H}(L_{\log\Phi})=2\log\Phi.
\tag{4.7}
$$

The Möbius map $\chi_{\rm ax}(z)=(\Phi-z)/(z-\Psi)$ rectifies the geodesic action:

$$
\chi_{\rm ax}(L_{\log\Phi}z)=\Phi^{-2}\chi_{\rm ax}(z),\qquad
\Lambda(z)=\log\frac{\Phi}{|\chi_{\rm ax}(z)|},
\qquad \Lambda(L_{\log\Phi}z)=\Lambda(z)+2\log\Phi.
\tag{4.8}
$$

In Fermi coordinates $(\delta,\Lambda)$ about this geodesic, the Riemannian Poincaré metric and its orthonormal coframe read

$$
\begin{aligned}
 ds_{\mathbb H}^2&=d\delta^2+\cosh^2\delta\,d\Lambda^2,\\
 e^1&=d\delta,\qquad e^2=\cosh\delta\,d\Lambda.
\end{aligned}
\tag{4.9}
$$

Cartan's torsion-free first structure equation in this oriented coframe gives the skew-symmetric Levi-Civita connection, with $C_1=-\Omega$:

$$
\boxed{\omega_{\rm LC}=\sinh\delta\,d\Lambda\,C_1,\qquad
 de^a+\omega^a{}_b\wedge e^b=0.}
\tag{4.10}
$$

For the projective quotient $\mathcal M_{\rm ax}=\langle L_{\log\Phi}\rangle\backslash\mathbb H$, the invariant one-form $d\Lambda$ descends to a closed nonexact harmonic form $\bar\alpha$, with period

$$
\boxed{\oint_{\rm core}\bar\alpha=2\log\Phi.}
\tag{4.11}
$$

Along the core $\delta=0$, the displayed local tangent connection is zero while the harmonic period is positive. The Riemannian projective quotient and the unwrapped Lorentzian axial time coordinate are separately typed. This is the geodesic-to-$Q$ and metric-to-skew-connection calculation of *Metric Mirror Symmetry: Riemann's $i$ Machine*; the related physical frame and photon comparisons retain their respective spacetime metric and electromagnetic connection.

### 3.2. Noether--Klein mirror grading and scalar supersymmetry

On the real matrix algebra $\mathcal A=M_2(\mathbb R)$, let $S_{\rm raw}=2Q-I$, $i=C_1=-\Omega$, and $\alpha(X)=HXH$. Under this involutive grading,

$$
\mathcal A_{\bar0}=\operatorname{span}_{\mathbb R}\{I,G\},\quad
\mathcal A_{\bar1}=\operatorname{span}_{\mathbb R}\{S_{\rm raw},i\},\quad
\mathcal A_{\bar p}\mathcal A_{\bar q}\subseteq\mathcal A_{\overline{p+q}}.
\tag{4.12}
$$

The odd Clifford relations are $S_{\rm raw}^2=5I$, $i^2=-I$, $S_{\rm raw}i=-iS_{\rm raw}$. Thus $\mathcal A\cong\operatorname{Cl}(1,1)\cong\operatorname{End}(\mathbb R^{1|1})$. The scalar odd nilpotents, written $A_\pm$ in the original Noether--Klein source, are denoted $N_\pm$ here to distinguish them from the self-adjoint Dirac family $A_k$ of §13.2.1:

$$
N_\pm=S_{\rm raw}\pm\sqrt5\,i,\qquad
\boxed{N_\pm^2=0,\quad\{N_+,N_-\}=20I=2h_{\rm osc},\quad h_{\rm osc}=10I.}
\tag{4.13}
$$

They define the $0+1$-dimensional scalar fermionic oscillator of the Noether--Klein construction. The real matrix grading is exact. A spacetime field-supersymmetry representation would additionally require Poincaré supercharges, translation closure and a physical supermultiplet; those field-theoretic interfaces remain distinct from (4.12)--(4.13). Noether's theorem separately gives a conserved current whenever a physical action admits the stated continuous variational symmetry.




## 4. The simultaneous coframe and helicity-resolved Dirac operator

The spacetime and electromagnetic operators have the established Einstein--Hilbert and Maxwell sources [17, 22, 23]; the following simultaneous read is directly constructed here. Fix a rank-four local coframe $\Pi$, signature $(-,+,+,+)$, and the simultaneous symmetric and alternating outputs

$$
\boxed{g=\Pi^{\mathsf T}(G\oplus I_2)\Pi,
\qquad f=\chi\Pi^{\mathsf T}(0\oplus C_1)\Pi.}
\tag{7.1}
$$

Its local coframe image for the stated fixed nonzero $\chi$ is characterized by a simple two-form and fixed invariant magnitude:

$$
f\wedge f=0,
\qquad\tfrac12 f_{\mu\nu}f^{\mu\nu}=\chi^2>0.
\tag{7.2}
$$

### 4.1. Exact local image of the two coframe forms

The preceding equations have a converse on a four-dimensional Lorentzian chart. For a given Lorentzian metric $g$, real two-form $F$ and fixed $\chi\in\mathbb R^\times$, an invertible real coframe $\Pi$ with

$$
g=\Pi^{\mathsf T}(G\oplus I_2)\Pi,\qquad
F=\chi\Pi^{\mathsf T}(0\oplus C_1)\Pi
\tag{7.2a}
$$

exists locally if and only if $F\wedge F=0$ and $\tfrac12F_{\mu\nu}F^{\mu\nu}=\chi^2>0$. **Proof.** In the forward direction, $F$ is the wedge product of its two transverse coframe covectors, so its square wedge vanishes; orthonormality in the coframe metric gives the stated invariant. Conversely, on a four-dimensional space, $F\wedge F=0$ and $F\ne0$ imply $F=\alpha\wedge\beta$. Its positive Gram determinant under $g^{-1}$ identifies a positive-definite two-plane: signature $(-,+,+,+)$ admits no two-plane with two negative directions. Choose positive orthonormal covectors $(e^2,e^3)$ on that plane and a Lorentz-orthonormal pair $(e^0,e^1)$ on its complement, orienting so that $F=-\chi e^2\wedge e^3$. Any $N\in\operatorname{GL}(2,\mathbb R)$ satisfying $N^{\mathsf T}GN=\operatorname{diag}(-1,1)$ gives $\Pi=(N\oplus I_2)(e^0,e^1,e^2,e^3)^{\mathsf T}$. The two equations of (7.2a) follow. The proof uses only a local coframe and the chosen simple non-null sector. $\square$


The neutral Higgs vacuum fixes $Q_{\rm em}\mathcal H_{\rm vac}=0$; the mirror coframe reads $(g,f)$ at the same marked root contact. The selected $f$ is a simple non-null electromagnetic two-form; $g$ supplies the null geometry in which light is read. Physical identification $F_{\rm em}=f$ retains its selected branch, while Maxwell null radiation occupies its native field sector. A future-cone choice, distinct from the root-turn sign $C_1$, orients local causal time. The field action retains its native inputs.

A future-directed null signal satisfies $g(k,k)=0$, while an observer with unit future tangent $v$ measures frequency by $\omega_v=-g(v,k)>0$. The observer and signal meet at a declared contact event before their readings can be compared.

In the flat right-wedge Rindler chart,

$$
g_R=d\xi^2-\xi^2d\eta^2,
\qquad a_s=\frac{c^2}{\xi_s},\qquad d\tau_s=\frac{\xi_s}{c}\,d\eta,
\tag{7.3}
$$

and, for static radii $\xi_r,\xi_s>0$, $R=\xi_r/\xi_s$. A radial null ray obeys $d\eta=\pm d\log\xi$. The declared ideal static-mirror round trip therefore has

$$
T_{\rm echo}=\frac{2c}{a_s}|\log R|,
\qquad T_{a_s}=\frac{c\log\Phi}{a_s},
\tag{7.4}
$$

where $T_{a_s}$ is the *selected register-to-proper-time rate calibration* of this construction, not the universal period of an arbitrary electron mode. Consequently,

$$
\boxed{\frac{T_{\rm echo}}{T_{a_s}}=\frac{2|\log R|}{\log\Phi}=m
\quad\text{if }R=\Phi^{\pm m/2},\ m\in\mathbb N^+.}
\tag{7.5}
$$

This is a conditional null-echo/clock coincidence. The physical selection of a particular $R$, and selection of the register's phase rate by an instrument, remain additional physical obligations. The intrinsic helicity-resolved Dirac period and this reparameterized proper-time period have separate clock references. (This particular register/clock matching is a declared normalization.)

**Contact.** The free helicity sector fixes the two-state Hamiltonian; its marked observer-frame momentum fixes $A_1=Q$. The moving phase and stationary read are both intrinsic mathematical outputs. An actual detector supplies its independent measured record (INST-01).

For a free Dirac plane-wave mode in the chiral/Weyl basis, put $M=mc^2$ and $H_D=c\boldsymbol\alpha\cdot\mathbf p+\beta M=\left(\begin{smallmatrix}-c\boldsymbol\sigma\cdot\mathbf p&M I_2\\M I_2&c\boldsymbol\sigma\cdot\mathbf p\end{smallmatrix}\right)$. Restriction to the two L/R amplitudes at helicity $\boldsymbol\sigma\cdot\hat{\mathbf p}\,\xi_h=h\xi_h$ gives $H_h=\left(\begin{smallmatrix}-hpc&M\\M&hpc\end{smallmatrix}\right)$, equivalently the source's $U^\dagger H_h^{(0)}U$ for relative phase $U=\operatorname{diag}(1,i)$. Therefore

$$
\boxed{A_k:=\frac{H_h-hpc\,I}{M}
=\begin{pmatrix}-2hp/(mc)&1\\1&0\end{pmatrix},\quad
k=-\frac{2hp}{mc},\quad
(h,p)=(-1,mc/2)\Longrightarrow A_1=Q.}
$$

For this marked mode, the dimensionless parameter $s=Mt/\hbar$ gives

$$
P_R(s)=P_c+\frac{\cos(\sqrt5s)}5 G
+\frac{i\sin(\sqrt5s)}{\sqrt5}\Omega,
\qquad P_c=\frac{3I-Q}{5}.
\tag{8.1}
$$

Direct differentiation supplies

$$
P_R''+5(P_R-P_c)=0,
\qquad P_R(0)=\operatorname{diag}(0,1).
\tag{8.2}
$$

For the source's dephasing/period-average reader $\mathcal A_Q(X)=\tfrac12(X+SXS)$,

$$
\boxed{\mathcal A_Q(P_R(s))=P_c,
\quad\varepsilon_Q(s)=\|\mathcal A_Q(P_R(s))-P_c\|_{\rm HS}^2=0,
\quad\operatorname{Var}_{P_c}(Q)=1.}
\tag{8.3}
$$

**Frame/contact lemma.** At $p>0$, $E_h=\tfrac12(I_2+h\boldsymbol\sigma\cdot\hat{\mathbf p})$ has rank one and $\mathsf P_h=E_h\oplus E_h$ has rank two, with $[H_D,\mathsf P_h]=0$. Thus $\mathbb C^4$ splits into the two intrinsic helicity sectors. The observer-relative reduction gives $A_k$ for each momentum; at rest its spin-resolved limit is $A_0=\bigl(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\bigr)$, whereas the marked contact gives $A_1=Q$. This is no-privileged-frame compatibility in the displayed free-mode chart.

**Erasure witness.** The states $P_R(0)=P_c+G/5$ and $P_R(\pi/\sqrt5)=P_c-G/5$ satisfy $P_R(0)\ne P_R(\pi/\sqrt5)$ and $\mathcal A_Q(P_R(0))=\mathcal A_Q(P_R(\pi/\sqrt5))=P_c$. Consequently no reconstruction from $P_c$ alone exists (the fiber criterion of §11.2); $D(s)=P_R(s)-P_c$ supplies the required missing difference, and $\Theta_n$ distinguishes repeated occurrences.

The moving state and stationary coarse read are exact at the marked contact. PREP-01 denotes experimental selection/realization of that contact, and INST-01 denotes the calibrated outcome, update and durable record.

One mathematically admissible instrument interface would have completely positive maps $\mathcal I_y$, with $\sum_y\mathcal I_y$ trace-preserving:

$$
p(y)=\operatorname{Tr}\mathcal I_y(\rho),
\qquad\rho_y=\frac{\mathcal I_y(\rho)}{p(y)}\quad(p(y)>0),
\qquad M_{n+1}=\operatorname{snoc}(M_n,r_{n,y}).
\tag{8.4}
$$

Equation (8.4) specifies the outcome/update/record types. Their realization by one physical coupling, with calibrated errors and thermodynamic costs, remains the named construction target.




## 5. The eight-address exterior and Suture differential

Let \(\Pi:\mathbb R^4\to\mathbb R^8\) be a rank-four coframe map. Its dual \(\Pi^*:(\mathbb R^8)^*\to(\mathbb R^4)^*\) is surjective. Consequently the induced map on exterior squares is surjective:
\[
\Lambda^2\Pi^*:
\Lambda^2(\mathbb R^8)^*\longrightarrow\Lambda^2(\mathbb R^4)^*,
\quad
\operatorname{rank}\Lambda^2\Pi^*=\binom42=6,
\quad
\dim\ker\Lambda^2\Pi^*=\binom82-\binom42=22.
\tag{9.1}
\]
**Proof.** Any two one-forms on \(\mathbb R^4\) lift through the surjection \(\Pi^*\). Their exterior product is therefore the image of the exterior product of the chosen lifts. Since simple bivectors span \(\Lambda^2(\mathbb R^4)^*\), the exterior map is onto. Rank–nullity gives the kernel dimension.

For the simultaneously read metric and two-form, set
\[
\widehat\eta_8=G\oplus I_2\oplus I_2\oplus I_2,\qquad
\widehat C_8=C_1\oplus C_1\oplus C_1\oplus C_1,
\quad G=\begin{pmatrix}-2&1\\1&2\end{pmatrix},
\quad C_1=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\tag{9.2}
\]
Define the pointwise polynomial map
\[
\mathcal S(\Pi)=
\left(\Pi^{\mathsf T}\widehat\eta_8\Pi,\
\Pi^{\mathsf T}\widehat C_8\Pi\right).
\tag{9.3}
\]
Its codomain has ten independent symmetric and six independent alternating components. Its Fréchet derivative is
\[
D\mathcal S_\Pi[\dot\Pi]=
\left(
\dot\Pi^{\mathsf T}\widehat\eta_8\Pi+
\Pi^{\mathsf T}\widehat\eta_8\dot\Pi,\
\dot\Pi^{\mathsf T}\widehat C_8\Pi+
\Pi^{\mathsf T}\widehat C_8\dot\Pi
\right).
\tag{9.4}
\]
The derivative is a \(16\times32\) real matrix after choosing component orders.

At the following integer \(8\times4\) matrix, each quantity is directly computable:
\[
\Pi_\star=
\begin{pmatrix}
-1&-2&1&0\\
2&-1&1&0\\
-1&-2&1&-2\\
-1&1&-1&0\\
-1&0&0&-1\\
0&1&1&-1\\
2&2&1&-2\\
-1&-1&0&-1
\end{pmatrix}.
\tag{9.5}
\]
With symmetric entries ordered \(0\le m\le n<4\), alternating entries ordered \(0\le m<n<4\), and differential columns ordered \((A,k)\) with \(0\le A<8,\ 0\le k<4\), the sixteen selected column indices (zero-based) are
\[
(0,1,2,3,4,5,7,8,9,10,11,12,13,14,16,17).
\tag{9.6}
\]
Exact integer elimination yields
\[
\boxed{
\operatorname{rank}\Pi_\star=4,\quad
\det(\Pi_\star^{\mathsf T}\widehat\eta_8\Pi_\star)=-4474,\quad
\det D\mathcal S_{\Pi_\star}[:,(9.6)]=368640\ne0.
}
\tag{9.7}
\]
Hence \(\operatorname{rank}D\mathcal S_{\Pi_\star}=16\). Since the selected determinant is a nonzero polynomial in the entries of \(\Pi\), rank sixteen also holds on a nonempty Zariski-open subset of the coframe parameter space. This is a pointwise algebraic fact; it does not assert any particular field equation or dynamics for the eight-dimensional carrier.

The rank-six exterior map and the rank-sixteen differential are **different linear maps**. The integer 368640 is the determinant of the selected $16\times16$ differential minor; it has no canonical physical unit. As an optional arithmetic comparison against §6's finite register (whose modulus is a convention, not a Suture invariant), $368640\bmod548=384$. The ordinary Chinese-remainder residue is $(384\bmod4,384\bmod137)=(0,110)$; the *different* phase-address coordinates solve $137p+4s=384\pmod{548}$, giving $(p,s)=(0,96)$. Both encodings are bijective. Neither establishes a physical coupling.

The eight addressed positions and their \(\binom82=28\) pair comparisons are a specified finite register. The four-dimensional spacetime cotangent space and its six-dimensional exterior square are standard differential geometry. An eight-dimensional extension and selected reference coframe remain additional finite-algebra choices.

---




## 6. Constrained field dynamics: the regular Suture Hamiltonian

### Regular Suture reduction: from the eight-address map to a canonical Hamiltonian

The eight-dimensional coframe $\Pi^A{}_{\mu}$ reads the metric and antisymmetric field through the same explicit polynomial map $\mathscr S(\Pi)=(h(\Pi),f(\Pi))$ as (9.2)--(9.4), with the nonzero calibration $\chi$ included in the antisymmetric read. The exact $16\times16$ minor (9.7) proves the regular branch is a nonempty open locus, rather than a formal rank assumption without a witness. On that locus $D\mathscr S$ is onto the ten metric and six flux coordinates; the rank theorem supplies local normal coordinates $(q^I,\xi^a)$ with $I,a=1,\ldots,16$.

For a spacetime metric $g$, Abelian curvature $F=dA$, antisymmetric multiplier $B^{\mu\nu}$, and symmetric multiplier $\lambda^{\mu\nu}$, choose the classical constrained action

$$
\begin{aligned}
\mathcal S=\int_M\sqrt{-g}\,d^4x\,\Big[&\frac{c^3}{16\pi G_N}(R-2\Lambda_{\rm cos})
-\frac1{4\mu_0}F_{\mu\nu}F^{\mu\nu}\\
&+\frac12B^{\mu\nu}\big(F_{\mu\nu}-f_{\mu\nu}(\Pi)\big)
+\lambda^{\mu\nu}\big(g_{\mu\nu}-h_{\mu\nu}(\Pi)\big)\Big].
\end{aligned}
\tag{MS.1}
$$

Varying the two multipliers yields $F=f(\Pi)$ and $g=h(\Pi)$. To handle the Legendre transform, introduce an independent $\mathcal F_{\mu\nu}$ and a multiplier $Y^{\mu\nu}$ imposing $\mathcal F=dA$. Variation of $\mathcal F$ gives $Y+B=\mu_0^{-1}\mathcal F$. In the normal coordinates the multiplier Lagrangian is $\sqrt{-g}\,m_I(X^I-q^I)$, where $X=(g,\mathcal F)$ and $m=(\lambda,B/2)$ (with the symmetric/antisymmetric component multiplicities accounted for).

The primary auxiliary constraints and their stabilizations pair as

$$
(P_{qI},q^I-X^I),\qquad(P_{mI},m_I),
\quad P_{\xi a}\approx0.
\tag{MS.2}
$$

The first two pairs form a $64\times64$ canonical Darboux bracket block

$$
\left\{(P_q,q-X;P_m,m),(P_q,q-X;P_m,m)\right\}
=\begin{pmatrix}
0&-I_{16}&0&0\\I_{16}&0&0&0\\0&0&0&-I_{16}\\0&0&I_{16}&0
\end{pmatrix}\delta^3(x-y),
\tag{MS.3}
$$

which is invertible. The sixteen $P_{\xi a}$ are first class and generate vertical suture motion. Lapse and shift are metric components; their naive momenta have brackets with $q-X$. On the regular chart the corrected combinations $\widetilde\pi_a=\pi_a+(\partial X^I/\partial n^a)P_{qI}$ commute with the normal constraint block. This is the explicit lapse/shift repair of the expanded source edition, needed to retain the standard gravitational constraint directions.

After Dirac reduction, elimination of the normal and multiplier coordinates and imposition of $\mathcal F=dA$ give

$$
\boxed{\mathcal S_{\rm red}=\int_M\sqrt{-g}\,d^4x
\left[\frac{c^3}{16\pi G_N}(R-2\Lambda_{\rm cos})
-\frac1{4\mu_0}F_{\mu\nu}F^{\mu\nu}\right],\quad F=dA.}
\tag{MS.4}
$$

This local reduction is on the regular, selected magnetic domain $b(g,F)<|\chi|$, where $b$ is the source's rest-frame magnetic invariant; the electric invariant is unrestricted by this calibration. The classical Einstein--Maxwell system has one Abelian gauge connection, so the reduced Gauss generator below has its **$U(1)$** carrier.

### The complete ADM scalar, momentum and Gauss generators

For lapse $N$, shift $N^i$, spatial metric $\gamma_{ij}$ and momentum $\pi^{ij}$, define

$$
K_{ij}=\frac1{2N}(\dot\gamma_{ij}-D_iN_j-D_jN_i),\qquad
\pi^{ij}=\frac{c^3\sqrt\gamma}{16\pi G_N}(K^{ij}-\gamma^{ij}K),
\quad E^i=-\frac{\sqrt{-g}}{\mu_0}F^{0i}.
\tag{MS.5}
$$

On the reduced phase space the total constrained Hamiltonian and its generators are

$$
\boxed{H_T=\int d^3x\,(N\mathcal H_\perp+N^i\mathcal H_i+A_0\mathcal G
+u_N\pi_N+u^i\pi_i+u_0E^0),}
\tag{MS.6}
$$

$$
\begin{aligned}
\mathcal H_\perp={}&\frac{16\pi G_N}{c^3\sqrt\gamma}
(\pi^{ij}\pi_{ij}-\tfrac12\pi^2)
-\frac{c^3\sqrt\gamma}{16\pi G_N}({}^{(3)}R-2\Lambda_{\rm cos})\\
&+\frac{\mu_0}{2\sqrt\gamma}\gamma_{ij}E^iE^j
+\frac{\sqrt\gamma}{4\mu_0}F_{ij}F^{ij},\\
\mathcal H_i={}&-2\gamma_{ik}D_j\pi^{jk}+F_{ij}E^j,
\qquad \mathcal G=-\partial_iE^i.
\end{aligned}
\tag{MS.7}
$$

Preserving the primary constraints $\pi_N,\pi_i,E^0$ yields $\mathcal H_\perp\approx0$, $\mathcal H_i\approx0$, and $\mathcal G\approx0$. Their canonical first-class brackets are the gravitational hypersurface-deformation and Abelian Gauss relations of the reduced action; the independent Suture rank calculation addresses the additional vertical and multiplier sectors.

In the direct-action chart there are $124$ phase coordinates, $26$ first-class constraints (ten Einstein--Maxwell plus sixteen vertical), and $64$ second-class auxiliary constraints. Hence

$$
\boxed{\mathrm{DoF}=\tfrac12[124-2(26)-64]=4
=2_{\rm gravity}+2_{\rm Maxwell}.}
\tag{MS.8}
$$

This is an exact **classical constrained Hamiltonian** closure on its stated branch. Its Maxwell curvature $F=dA$ and Abelian Gauss operator $\partial_iE^i$ remain distinct from the nonlinear $G$-valued pure Yang--Mills quantum Hamiltonian tested later. That separation is a positive type assignment, rather than a need to restate the whole classical proof at each gauge equation.




## 7. Exact finite Dirac and field-theory normalization

| Source-owned root relation | Exact status and downstream field location |
|---|---|
| $Q^2=Q+I$, $G=[Q,\Omega]$, $G^2=5I$ | **EXACT finite algebra**; the selected Yukawa-sign incidence and marked helicity-resolved Dirac block (§§1, 8). |
| $U_\theta=e^{\theta C_1}$, $L_s=e^{sS}$, $HL_sH=L_{-s}$ | **EXACT matrix rotation, boost, reversor**; Lorentzian root frame and modular axis (§4). $U_\theta$ acts on the root plane; $U_{\rm em}$ acts on the electroweak doublet. |
| $g=\Pi^{\mathsf T}(G\oplus I_2)\Pi$ | **EXACT coframe metric read** for invertible $\Pi$, signature $(-,+,+,+)$ (7.1; 13.1). Einstein–matter dynamics enter through the action below. |
| $f=\chi\Pi^{\mathsf T}(0\oplus C_1)\Pi$ | **EXACT selected two-form read**: $f\wedge f=0$, $\tfrac12f_{\mu\nu}f^{\mu\nu}=\chi^2$. Its identification with physical $F_{\rm em}$ is a *restricted* electromagnetic branch; a constrained variational branch requires its multiplier equations (MS.1)--(MS.8). |
| $r(T^kx)=r(x)$, $M_{n+1}=\operatorname{snoc}(M_n,r_{n+1})$ | **EXACT reader and record operations** with an adequate address/receipt. Physical instrument, outcome update, energy cost and calibration retain INST-01. |

Fix the **mass-normalized free Dirac carrier** of §7, with $M=mc^2>0$, $s=Mt/\hbar$, helicity $h\in\{-1,+1\}$, and observer-relative momentum $p\ge0$. In its declared $L/R$ basis,

$$
A_k=\begin{pmatrix}k&1\\1&0\end{pmatrix},\quad
k=-\frac{2hp}{mc},\quad
d_k=\sqrt{k^2+4},\quad
G_k=[A_k,\Omega]=\begin{pmatrix}-2&k\\k&2\end{pmatrix}.
\tag{13.2a}
$$

Cayley--Hamilton and direct multiplication give

$$
\boxed{G_k^2=d_k^2I,\qquad
\lambda_\pm(A_k)=\frac{k\pm d_k}{2},\qquad
\frac{\Delta E_{\rm Dirac}(k)}{M}=d_k=\sqrt{-\det G_k}.}
\tag{13.2b}
$$

For the rank-one right-slot projector $P_0=\operatorname{diag}(0,1)$, define the involutions and cyclic read

$$
\begin{gathered}
S_k=\frac{2A_k-kI}{d_k},\qquad H_k=\frac{G_k}{d_k},\qquad S_k^2=H_k^2=I,\\
P_k(s)=e^{isA_k}P_0e^{-isA_k},\quad
\mathcal A_k(X)=\tfrac12(X+S_kXS_k),\quad
P_c(k)=\mathcal A_k(P_0)=\tfrac12\left(I-\frac{k}{d_k}S_k\right).
\end{gathered}
\tag{13.2c}
$$

The full orbit decomposes into its stationary read and complementary difference:

$$
\boxed{\begin{aligned}
P_k(s)&=P_c(k)+\frac{\cos(d_ks)}{d_k^2}G_k
             +\frac{i\sin(d_ks)}{d_k}\Omega,\\
D_k(s)&=P_k(s)-P_c(k),\\
\mathcal A_k(D_k(s))&=0,\qquad
\|D_k(s)\|_{\rm HS}^2=\frac{2}{k^2+4},\\
\left(\frac{\Delta E_{\rm Dirac}(k)}{M}\right)^2
\|D_k(s)\|_{\rm HS}^2&=2.
\end{aligned}}
\tag{13.2d}
$$

**Proof.** The trace and determinant of $A_k$ are $k$ and $-1$, so its characteristic discriminant is $d_k^2=k^2+4$. The involution $S_k$ is the traceless normalized energy generator. The complementary matrices $G_k$ and $i\Omega$ are Hermitian, trace-orthogonal, anti-commute with $S_k$, and have squared Hilbert--Schmidt norms $2d_k^2$ and $2$, respectively. The orbit formula follows by diagonalizing $A_k$ or solving its adjoint commutator equation. Its cross term vanishes under the Hilbert--Schmidt trace, leaving $2(\cos^2(d_ks)+\sin^2(d_ks))/d_k^2$. The averaging map annihilates each complementary term. $\square$

In the **nonzero integer, infinite-order minimum class**, $|k|=1$ gives $d_k^2=5$. The marked observer-relative contact $h=-1$, $p=mc/2$ and Weyl phase convention give

$$
\boxed{A_1=Q,\quad G_1=G,\quad
\Phi-\Psi=\sqrt5=\frac{\Delta E_{\rm Dirac}(1)}{mc^2},\quad
\|D_1(s)\|_{\rm HS}^2=\frac25.}
\tag{13.2e}
$$

The same $S_k,H_k,\Omega$ matrices generate an $\mathfrak{su}(2)$ Lie triple for **every real $k$**:

$$
T_1=\tfrac12\Omega,\quad T_2=\tfrac i2H_k,\quad T_3=\tfrac i2S_k,
\qquad [T_a,T_b]=\epsilon_{abc}T_c.
\tag{13.2f}
$$

The source-defined block inclusion $\mathfrak{su}(2)\hookrightarrow\mathfrak{su}(3)$ preserves these brackets. The $k=1$ specialization belongs to the integer minimum and the marked observer-relative contact; the Lie bracket itself holds for every real $k$. Physical gauge couplings, color connections and state preparation retain their source-defined inputs.

**Spectrum types.** Equation (13.2b) is the energy separation of the **helicity-resolved two-state Dirac Hamiltonian**. The distinct continuum Yang--Mills mass-gap proposition is a bound on the gauge-invariant excitation spectrum of a physical quantum Yang--Mills Hamiltonian $H_{\rm YM}^{\rm phys}$:

$$
\boxed{\operatorname{spec}(H_{\rm YM}^{\rm phys})\subseteq
\{0\}\cup[\Delta_{\rm YM},\infty),\quad \Delta_{\rm YM}>0,
\quad \text{continuum gauge-invariant sector}.}
\tag{13.2g}
$$

The physical Yang--Mills spectrum is addressed by (13.2k), Appendix C, and the finite regulator witnesses of §13.2.4; the continuum condition retains its label **YM-GAP-01**. The result established here is the finite Dirac gap--reader identity and the exact Yang--Mills Lie-algebra embedding; their proof does not change the field-theoretic spectrum's type.

The $\binom82=28$ pair register, the rank-six exterior pullback, and the rank-sixteen Suture differential retain their independent pointwise certificates (§9). They specify finite-algebraic access to the coframe components; neither integer count supplies a field coupling constant. The gauge sector is $SU(3)_c\times SU(2)_L\times U(1)_Y$ (with the global quotient left to its stated convention); its representation assignments and measured couplings remain declared coupling and representation inputs.




## 8. Complete K8 curvature and physical gauge Hamiltonian

**Complete $K_8$ cochain reader.** Equip the complete eight-vertex two-skeleton with counting inner products, and choose its $28$ oriented edges and $56$ oriented triangles. Define $(d_0s)_{ij}=s_j-s_i$ and $(d_1u)_{ijk}=u_{ij}+u_{jk}-u_{ik}$ for $i<j<k$. Then $d_1d_0=0$, and direct edgewise calculation yields

$$
\boxed{d_0d_0^*+d_1^*d_1=8I_{28},\qquad
P_{\rm grad}=\frac18d_0d_0^*,\quad P_{\rm curv}=I-P_{\rm grad}.}
\tag{13.2o}
$$

The gradient image has rank seven. Its orthogonal complement has dimension $21$, and

$$
\boxed{d_1^*d_1=8P_{\rm curv},\qquad
\operatorname{spec}(d_1^*d_1)=\{0^{(7)},8^{(21)}\}.}
\tag{13.2p}
$$

This is an **EXACT FINITE** curvature-spectrum theorem on the chosen complete complex, extending the $28$-edge/$56$-triangle compatibility relation of the complete eight-address finite register. The seven four-edge perfect matchings are an independent lossless scheduling of the same $28$ edge addresses.

**Shared transverse quadratic carrier.** Place the normalized ultraviolet Hessian re-derived in (MU.2)--(MU.3) on this specific finite cochain complex and retain its declared Lie-algebra factor. For a separate $SU(2)$ Wilson magnetic potential with $U_e=\exp(-it_e^a\sigma_a/2)$ and $V=b_{\rm mag}\sum_f(2-\operatorname{Tr}U_f)$, expansion at the trivial connection gives

$$
\boxed{\begin{aligned}
K_{\rm UV}&=\tfrac1{12}d_1^*d_1\otimes I_3=\tfrac23P_{\rm curv}\otimes I_3,\\
K_{\rm YM,mag}&=\tfrac{b_{\rm mag}}2d_1^*d_1\otimes I_3
=6b_{\rm mag}K_{\rm UV},\\
K_{\rm UV}^{+}&=\tfrac32P_{\rm curv}\otimes I_3.
\end{aligned}}
\tag{13.2q}
$$

Here $+$ denotes the Moore--Penrose inverse; the $63$ curvature directions have stiffness $2/3$, and the $21$ gradient directions have zero stiffness in the unreduced three-color cochain presentation. This is an exact matrix correspondence at matched cochain, orientation, and normalization, between the ultraviolet gravitational **Gaussian Hessian** and the Yang--Mills **quadratic magnetic potential**. Their full dynamics and physical Hilbert spaces keep their native definitions.

**Root--TT representation.** For $C_1=-\Omega$, let $r=(1,-i)^{\mathsf T}/\sqrt2$, $b=Hr$. The unitary map $W:r\mapsto|1,1\rangle$, $b\mapsto|1,-1\rangle$ obeys, on the active spin-one doublet,

$$
\boxed{WHW^\dagger=Q_+=\sigma_x,\quad
WSW^\dagger=Q_\times=\sigma_y,\quad
WC_1W^\dagger=i\sigma_z.}
\tag{13.2r}
$$

The parity-balanced local state $\rho_{\rm pair}=(|1,1\rangle\langle1,1|+|1,-1\rangle\langle1,-1|)/2$ has a full complex two-polarization Gram matrix,

$$
\boxed{\operatorname{Tr}(\rho_{\rm pair}Q_AQ_B)=\delta_{AB},\qquad
\operatorname{rank}(\operatorname{Tr}(\rho_{\rm pair}Q_AQ_B))=2.}
\tag{13.2s}
$$

For physical projected response vectors $u_A=(P_T\otimes I_3)\mathcal B_2(0)^\dagger t_A$, the complete-amplitude two-polarization survival criterion is

$$
\boxed{\det W_{\rm TT}>0\quad\Longleftrightarrow\quad
\|u_+\|^2\|u_\times\|^2-|\langle u_+,u_\times\rangle|^2>0.}
\tag{13.2t}
$$

The finite adapter and the balanced local Gram are exact [25--26,28]. The physical response vector remains attached to the selected boundary packet $\mathfrak P_{\rm TT}$, its refinement, its rigging quotient, and its sector coefficients. The local calculation supplies a prepared two-direction test; the complete physical overlap is **OPEN-OVERLAP**.

**One-plaquette physical gauge witness.** In the standard Hamiltonian lattice normalization [4--6], fix a four-link square with open boundary, compact gauge group $SU(2)$, spatial spacing $a>0$, and $g>0$. After Gauss reduction, the physical class-function Hilbert space has orthonormal character basis $|n\rangle=\chi_{n/2}$, $n\ge0$. Put $\kappa=g^2/(2a)$, $b_{\rm mag}=1/(ag^2)$ and $S|n\rangle=|n+1\rangle$. Electric Casimirs and the fundamental-character multiplication rule give

$$
\boxed{H_\square=\kappa\operatorname{diag}_{n\ge0}[n(n+2)]
+2b_{\rm mag}I-b_{\rm mag}(S+S^*).}
\tag{13.2u}
$$

In the ordered, sign-marked two-state compression $(|1\rangle,-|0\rangle)$,

$$
\boxed{\frac{P_{01}H_\square P_{01}-2b_{\rm mag}I_2}{b_{\rm mag}}
=A_k=\begin{pmatrix}k&1\\1&0\end{pmatrix},
\quad k=\frac{3g^4}{2};\quad
g^4=\frac23\Longrightarrow A_k=Q.}
\tag{13.2v}
$$

The next character $|2\rangle$ couples magnetically to $|1\rangle$, so the compression retains a higher-sector self-energy in the full problem. For representation cutoffs $P_N=\sum_{n=0}^{N}|n\rangle\langle n|$, extend the finite cutoff to the common Hilbert space by keeping the complementary electric diagonal, and write $S_N=P_NSP_N$,

$$
\boxed{H_N=\kappa\operatorname{diag}[n(n+2)]+2b_{\rm mag}I
-b_{\rm mag}(S_N+S_N^*).}
\tag{13.2w}
$$

The $S_N$ are uniformly bounded and converge strongly to $S$. The electric diagonal has compact resolvent. The resolvent identity, together with compactness of $(H_\square+i)^{-1}$, proves $H_N\to H_\square$ in **norm-resolvent** sense. Each cutoff has a unique lowest-energy state; the limiting Jacobi operator has compact resolvent and a simple ground state. Therefore, for each fixed $a,g>0$, the vacuum-shifted family has converging rank-one vacuum projections and a common positive gap $\delta_{a,g}>0$. In the explicit strong-coupling region $3\kappa>2b_{\rm mag}$, min--max gives

$$
\boxed{\Delta_N\ge 3\kappa-2b_{\rm mag}
=\frac1a\left(\frac{3g^2}{2}-\frac2{g^2}\right)>0.}
\tag{13.2x}
$$

This is a **finite spatial-lattice representation-regulator** convergence theorem. The marked root $g^4=2/3$ satisfies the fixed-$a,g$ positive-gap theorem; the explicit inequality (13.2x) applies to the separate stronger-coupling region $g^4>4/3$.

**Refinement inheritance and fresh modes.** For isometric cochain maps $I_1,I_2$ with $d_{\lambda'}I_1=I_2d_\lambda$, the coarse curvature form survives exactly:

$$
\boxed{I_1^*d_{\lambda'}^*d_{\lambda'}I_1=d_\lambda^*d_\lambda.}
\tag{13.2y}
$$

Taking $d_\lambda=[1]$, $d_{\lambda'}=\operatorname{diag}(1,\epsilon)$ and $I_1=I_2:x\mapsto(x,0)$ gives the same commuting square with a new fine-scale stiffness eigenvalue $\epsilon^2\to0$. The uniform new-mode bound is therefore a distinct required condition. For a vacuum-preserving orthogonal low/high block decomposition with lower diagonal form bounds $d>0$, $\Lambda>0$ and bounded coupling of norm at most $\varepsilon$, the exact Schur/min--max estimate is

$$
\boxed{\Delta\ge\frac{d+\Lambda-\sqrt{(d-\Lambda)^2+4\varepsilon^2}}2,
\qquad \varepsilon^2<d\Lambda\Longrightarrow\Delta>0.}
\tag{13.2z}
$$

### Deriving the one-plaquette Jacobi operator and the cutoffs

Start with the canonical electric term and Wilson magnetic plaquette potential of the Hamiltonian lattice theory. On a four-link square with open boundary, Gauss reduction removes three independent link gauge transformations and leaves the plaquette holonomy modulo conjugation. The physical Hilbert space is therefore $L^2(SU(2))^{\rm Ad}$ with orthonormal characters $\chi_{n/2}$, $n\ge0$; orthogonality is with respect to Haar measure. The quadratic $SU(2)$ Casimir is $j(j+1)$, so summing four electric links gives $4j(j+1)=n(n+2)$. Multiplication by the fundamental character satisfies the Clebsch--Gordan rule

$$
\chi_{1/2}\chi_{n/2}=\chi_{(n+1)/2}+\chi_{(n-1)/2},\quad
\chi_{-1/2}=0.
\tag{ML.1}
$$

Since $\operatorname{Tr}_{1/2}U=\chi_{1/2}(U)$, the potential $b_{\rm mag}(2-\chi_{1/2})$ acts as $2b_{\rm mag}I-b_{\rm mag}(S+S^*)$ on the orthonormal character basis. This is exactly (13.2u), including its boundary at $n=0$.

For completeness, the operator domain is $\mathcal D(D)=\{c\in\ell^2:\sum_{n\ge0}n^2(n+2)^2|c_n|^2<\infty\}$. The bounded hopping $S+S^*$ is self-adjoint on $\ell^2(\mathbb N_0)$ with norm at most $2$; therefore $H_\square$ is self-adjoint on $\mathcal D(D)$ by bounded perturbation. Because $(D+i)^{-1}$ is compact and the perturbation is bounded, its resolvent remains compact.

Let $V_N=-b_{\rm mag}(S_N+S_N^*)$ and $V=-b_{\rm mag}(S+S^*)$. Then $V_N\to V$ strongly and $\sup_N\|V_N\|\le2b_{\rm mag}$. Using the resolvent identity at $z=i$, and compactness of $(H_\square-i)^{-1}$, gives

$$
\|(H_N-i)^{-1}-(H_\square-i)^{-1}\|
\le\|(H_N-i)^{-1}\|\,\|(V_N-V)(H_\square-i)^{-1}\|
\longrightarrow0.
\tag{ML.2}
$$

Every finite irreducible Jacobi block is positivity improving after a diagonal sign change; its lowest eigenvalue is simple. The decoupled electric tail has eigenvalues tending to infinity. The infinite half-line Jacobi operator has a simple bottom eigenvalue because a nontrivial eigenfunction is fixed by its first component and the irreducible recurrence. Norm-resolvent convergence isolates the lowest eigenpair for sufficiently large $N$, and the finitely many remaining cutoffs have positive gaps. That establishes (RG.1) at **fixed** $a,g$.

For the explicit strong-coupling estimate, the unperturbed electric diagonal has a difference of $3\kappa$ between $n=0$ and $n=1$. The bounded magnetic hopping has norm at most $2b_{\rm mag}$; the min--max argument yields (13.2x). It applies when $3\kappa>2b_{\rm mag}$, equivalently $g^4>4/3$. This is a sufficient explicit lower estimate, while the simple-ground-state theorem gives positivity at any fixed $a,g>0$. On a family with lattice spacing $a\downarrow0$, the units and coupling $g=g(a)$ must be renormalized before a physical threshold can be inferred.

### The new-mode Schur bound, with its positivity domain

Let $\mathcal H=\mathbb C\Omega\oplus\mathcal H_c\oplus\mathcal H_f$ carry a self-adjoint nonnegative Hamiltonian with a normalized zero-energy vacuum. On the vacuum orthogonal complement write

$$
H|_{\Omega^\perp}=\begin{pmatrix}A&B\\B^*&D\end{pmatrix},
\qquad A\succeq dI,\quad D\succeq\Lambda I,
\quad\|B\|\le\varepsilon,
\tag{ML.3}
$$

where the off-diagonal term is bounded, and the diagonal form domains are compatible. For a unit pair $(x,y)$, Cauchy--Schwarz gives

$$
\langle(x,y),H(x,y)\rangle
\ge d\|x\|^2+\Lambda\|y\|^2
-2\varepsilon\|x\|\|y\|.
$$

The minimum is the lesser eigenvalue of $\begin{psmallmatrix}d&-\varepsilon\\-\varepsilon&\Lambda\end{psmallmatrix}$, giving exactly (13.2z). The pointwise inequality $\varepsilon^2<d\Lambda$ is sufficient for positive energy at one regulator; the **continuum** transfer requires a common lower bound $\inf_\lambda\Delta_\lambda>0$ with the physical vacuum identified. This is the precise new-mode test inherited by §13.2.2.




## 9. Eight-address $SU(3)$ bracket and $D_4$ equivariant fit

### Native $SU(3)$ bracket: a complete twenty-eight-input proof

Let $\lambda_A$, $A=1,\ldots,8$, be the Gell--Mann matrices and set $C_A=-i\lambda_A/2$. For the real inner product $\kappa(X,Y)=-2\operatorname{tr}(XY)$, $\{C_A\}$ is orthonormal. Define the native alternating map

$$
b_c:\Lambda^2\mathfrak{su}(3)\longrightarrow\mathfrak{su}(3),\qquad
b_c(X\wedge Y)=[X,Y].
\tag{MC.1}
$$

With ascending triples and total antisymmetry, the independent nonzero structure constants are

$$
\begin{aligned}
f_{123}&=1,\\
f_{147}=f_{246}=f_{257}=f_{345}&=\tfrac12,\\
f_{156}=f_{367}&=-\tfrac12,\\
f_{458}=f_{678}&=\tfrac{\sqrt3}{2}.
\end{aligned}
\tag{MC.2}
$$

These are exact commutator coefficients, not guessed seam weights. The bracket is onto: $C_1=[C_2,C_3]$, $C_2=[C_3,C_1]$, $C_3=[C_1,C_2]$; also $C_4=-2[C_1,C_7]$, $C_5=2[C_1,C_6]$, $C_6=-2[C_1,C_5]$, $C_7=2[C_1,C_4]$, and $C_8=\frac2{\sqrt3}[C_4,C_5]-\frac1{\sqrt3}C_3$. Thus

$$
\boxed{\dim\Lambda^2\mathfrak{su}(3)=28,\quad
\operatorname{rank}b_c=8,\quad\dim\ker b_c=20.}
\tag{MC.3}
$$

**Jacobi and metric compatibility.** On the displayed anti-Hermitian matrices, associativity of matrix multiplication gives $[X,[Y,Z]]+[Y,[Z,X]]+[Z,[X,Y]]=0$. Cyclicity of the trace gives $\kappa([X,Y],Z)+\kappa(Y,[X,Z])=0$. Consequently the transported bracket of (13.2ab) is a metric Lie bracket for every orthogonal adapter, and its image/rank are preserved.

**The seven-round pair scanner.** Give the vertex set the address $\{\infty\}\cup\mathbb Z_7$. For each $r\in\mathbb Z_7$ define

$$
M_r=\{\{\infty,r\}\}\cup
\{\{r+j,r-j\}:j=1,2,3\},
\quad r\pm j\pmod 7.
\tag{MC.4}
$$

Each $M_r$ is a perfect matching on eight vertices: one endpoint is $\infty$, while the remaining six occur in three disjoint pairs. Given any two distinct finite vertices $a,b\in\mathbb Z_7$, the equation $a+b=2r$ has a unique solution $r\in\mathbb Z_7$ because $2$ is invertible modulo $7$. Thus each finite edge appears in exactly one matching, and the edge $\{\infty,r\}$ appears only in matching $M_r$. Therefore $\bigsqcup_{r\in\mathbb Z_7} M_r=E(K_8)$, with $7\cdot4=28$ edges. This completes the scheduling proof without assigning a physical color to an edge.

For the ordered Euclidean address space $A_8=\mathbb R^8$, use the metric lift $\sharp_2:\Lambda^2(A_8^*)\to\Lambda^2A_8$. The original positional fit is the declared orthonormal map $\alpha_0(e_{A-1})=C_A$, giving the exact commuting transport

$$
\boxed{\beta_0=\alpha_0^{-1}b_c(\Lambda^2\alpha_0)\sharp_2,
\quad \alpha_0\beta_0=b_c(\Lambda^2\alpha_0)\sharp_2.}
\tag{MC.5}
$$

The map $\alpha_0$ is selected by the ordered basis. The $D_4$-equivariant adapter used for the stronger Hodge identity is a separately selected orthogonal map, constructed next.

### The $D_4$-equivariant selection and its exact matrix witness

The root reflections $H,S$ generate the order-eight group $D_4$ acting on the eight flags of a square by left translation. The upper-block inclusion of the root Lie triple uses $T_1=\Omega/2$, $T_2=iH/2$, $T_3=iS/2$ and sends $T_a$ to $C_a$, $a=1,2,3$. The complementary $C_4,\ldots,C_8$ and their brackets are supplied by the native color algebra. Its adjoint $D_4$ action has the regular character: the identity has trace eight and each other group element trace zero. The regular flag module and the restricted adjoint module consequently admit an orthogonal intertwiner.

For a **fully reproducible selected member**, put $s=\sqrt2/4$ and $h=1/2$ and define the eight-by-eight matrix in the ordered Gell--Mann basis

$$
T_0=\begin{pmatrix}
s&-s&-s&s&s&-s&-s&s\\
s&s&-s&-s&-s&-s&s&s\\
s&-s&s&-s&-s&s&-s&s\\
0&-h&0&-h&h&0&h&0\\
h&0&-h&0&0&h&0&-h\\
0&-h&0&h&-h&0&h&0\\
-h&0&-h&0&0&h&0&h\\
s&s&s&s&s&s&s&s
\end{pmatrix}.
\tag{MC.6}
$$

A direct row-dot-product calculation gives $T_0^{\mathsf T}T_0=I_8$. The first column is the orbit seed $v_0=s(C_1+C_2+C_3+C_8)+h(C_5-C_7)$. The other columns are its $D_4$ translates in the fixed flag order. Thus $T_0\lambda(g)=\rho(g)T_0$, where $\lambda$ is left-regular translation and $\rho$ is the adjoint action of the selected upper-block lift. This is an *existence witness* for the interwiner, with the source-defined equivariant family left at its declared selection freedom.

Set $J_{z,ij}=\delta_{i+j,7}$ in zero-based indices. Then $J_z^2=I_8$, $\operatorname{tr}J_z=0$, and

$$
\boxed{T_0J_z=Z_{\rm col}T_0,\quad
Z_{\rm col}=\operatorname{diag}(1,1,1,-1,-1,-1,-1,1).}
\tag{MC.7}
$$

The eight-flag antipodal involution is therefore carried to the adjoint action of $z=\operatorname{diag}(-I_2,1)$. The fixed color algebra is $\mathfrak u(2)$ of dimension four and its odd complement also has dimension four. The earlier lower-dimensional $SU(2)$ turning lift retains its central sign in this exact upper-block embedding; the embedding is chosen, and its physical use is not assumed.

### Hodge--color Gram computation with every coefficient fixed

Let $E=\{(i,j):0\le i<j<8\}$ be the ordered edge basis. Define $B$ by

$$
B_{c,(i,j)}=f_{i+1,j+1,c+1},\qquad
B_D=T_0^{\mathsf T}B\,(\Lambda^2T_0).
\tag{MC.8}
$$

The exterior-square matrix here is the one induced on the ordered oriented edge basis, $(\Lambda^2T_0)_{(a,b),(i,j)}=T_{ai}T_{bj}-T_{aj}T_{bi}$. From (MC.2), summing over *unordered* pair indices gives $BB^{\mathsf T}=\frac32I_8$; orthogonality of $T_0$ therefore gives $B_DB_D^{\mathsf T}=\frac32I_8$.

Write $\sigma=\sum_{j=0}^7T_0e_j$. By the definition $(d_0s)_{ij}=s_j-s_i$ and antisymmetry of the bracket, the $i$th column of $B_Dd_0$ is $-T_0^{\mathsf T}[T_0e_i,\sigma]$. Substituting the eight columns of (MC.6) and the nine triples (MC.2) yields, *entry by entry*,

$$
\frac18(B_Dd_0)(B_Dd_0)^{\mathsf T}
=\frac38(I_8-J_z).
\tag{MC.9}
$$

This is also a short exact verification algorithm: compute the $8\times28$ bracket matrix from (MC.2), multiply by the $28\times8$ incidence matrix, and check the eight-by-eight residual vanishes. Because $P_{\rm grad}=d_0d_0^{\mathsf T}/8$, subtracting (MC.9) from $B_DB_D^{\mathsf T}=3I_8/2$ gives the curvature identity (13.2ac); the two eigenvalues are $3/2$ and $3/4$ with multiplicity four each. The rank and kernel of (13.2ad) follow from positivity and rank--nullity. These identities are finite, and are independent of the continuous Yang--Mills energy spectrum.


**Common central contact.** The previously fixed root--TT unitary adapter and the nine-ray/eighteen-step oriented wheel are established by the displayed unitary adapter. The source-pinned Theta finite mirror bridge gives an exact homomorphism on the two *finite address* carriers:

$$
\boxed{\jmath:C_{18}\longrightarrow C_{548},\quad
\jmath([m]_{18})=[274m]_{548},\quad
\ker\jmath\cong C_9,\quad\operatorname{im}\jmath=\{0,274\}\cong C_2.}
\tag{13.2aa}
$$

In particular $\jmath(9)=274$, and $\jmath(m+9)=\jmath(m)+274$ modulo $548$. The record $\Theta_n=(n,m_n,a_n)$ retains its nonperiodic occurrence index and its two finite labels separately. This map carries the **common central mirror fiber**; it does not compress the nine-ray position into a faithful 548-address representation. The full coframe/spin and wheel-to-color state maps remain owned by their source interfaces.

**Eight-address bracket and the chosen equivariant adapter.** Let $A_8$ be the real eight-flag $D_4$ regular carrier and identify its exterior square with the oriented $K_8$ edge carrier of (13.2o). Fix the orthogonal $D_4$-equivariant adapter $T_0:A_8\to\mathfrak{su}(3)$ explicitly displayed in (MC.6), with $\kappa(X,Y)=-2\operatorname{tr}(XY)$ and $C_A=-i\lambda_A/2$. The transported color bracket is

$$
\boxed{B_D:\Lambda^2 A_8\longrightarrow A_8,\quad
B_D=T_0^{-1}\circ[\ ,\ ]\circ(\Lambda^2T_0),\qquad
B_DB_D^{\mathsf T}=\tfrac32 I_8.}
\tag{13.2ab}
$$

Here $\Lambda^2 A_8$ is identified with the covariant seam carrier by the declared Euclidean metric. The bracket has rank eight and kernel dimension twenty, as proved in (MC.3). The adapter $T_0$ is a *selected* member of a source-defined equivariant family; the bare eight-address carrier does not select the native $\mathfrak{su}(3)$ bracket.

Let $z=\operatorname{diag}(-I_2,1)\in SU(3)$ be the embedded central square of the root turning lift. It acts in the color adjoint by $Z_{\rm col}=\operatorname{Ad}_z$, with $+1$ on $\operatorname{span}(C_1,C_2,C_3,C_8)$ and $-1$ on $\operatorname{span}(C_4,C_5,C_6,C_7)$. Its eight-flag representation $J_z$ pairs each flag with its antipode, and $T_0J_z=Z_{\rm col}T_0$. Thus $J_z^2=I_8$ and each sign eigenspace has dimension four. With the **existing** Hodge projections $P_{\rm grad}=d_0d_0^{\mathsf T}/8$ and $P_{\rm curv}=I-P_{\rm grad}$, direct structure-constant computation yields

$$
\boxed{\begin{aligned}
B_DP_{\rm grad}B_D^{\mathsf T}&=\tfrac38(I_8-J_z),\\
B_DP_{\rm curv}B_D^{\mathsf T}&=\tfrac98I_8+\tfrac38J_z.
\end{aligned}}
\tag{13.2ac}
$$

**Proof.** Write $\sigma=\sum_{j=0}^7T_0e_j$. The $i$th column of $B_Dd_0$ is $-T_0^{\mathsf T}[T_0e_i,\sigma]$. The nine independent normalized $SU(3)$ structure constants in (MC.2), evaluated on the explicit $T_0$ orbit, give $(B_Dd_0)(B_Dd_0)^{\mathsf T}/8=3(I-J_z)/8$. For the complete graph $P_{\rm grad}=d_0d_0^{\mathsf T}/8$, proving the first line. The identity $B_DB_D^{\mathsf T}=3I_8/2$ follows from $f_{acd}f_{bcd}=3\delta_{ab}$ with unordered pair indices; subtracting the gradient term gives the second line. This proof is independently replayed with exact rational and quadratic arithmetic by the exact matrix computation (MC.8)--(MC.9).

The output spectrum and quotient rank now close without a new bound assumption:

$$
\boxed{\begin{gathered}
\operatorname{spec}(B_DP_{\rm curv}B_D^{\mathsf T})
=\{(\tfrac32)^{(4)},(\tfrac34)^{(4)}\},\\
B_DP_{\rm curv}B_D^{\mathsf T}\succeq\tfrac34I_8,
\quad\operatorname{rank}(B_D|_{\operatorname{im}P_{\rm curv}})=8,\\
\dim\ker(B_D|_{\operatorname{im}P_{\rm curv}})=21-8=13.
\end{gathered}}
\tag{13.2ad}
$$

The same 28 seam addresses thus admit two **separately defined** exact functions: the $K_8$ curvature cochain map $d_1$ and the $D_4$-equivariantly transported color bracket $B_D$. Removing the seven gradient directions preserves all eight bracket output directions in this selected finite adapter. The result is a **finite Form--Fit--Function certificate**. The local color bracket carries no Hamiltonian positivity or regulator-to-continuum Yang--Mills spectral estimate by itself; those physical premises remain at YM-GAP-01 and REF-YM in the single register below.

**Physical scope, once.** Equations (13.2ae)--(13.2af) give the asserted pure Yang--Mills continuum prediction and its falsifier. Equation (13.2k) is the conditional transfer contract. The model-specific physical TT boundary amplitude is specified by (MU.9)--(MU.10), with its overlap criterion (13.2t). The classical suture Hamiltonian is (MS.6)--(MS.8). These physical offices retain their separate operators and constraints.


## 10. Ultraviolet curvature, TT response, and refinement

### The complete ultraviolet Gaussian calculation

The boundary Hilbert carrier is the covariant spin-foam setting of the EPRL vertex [24], with the 2026 ultraviolet calculation of Han [11]. Fix a simply connected interior complex $\mathcal K_-$, a sufficiently small Immirzi parameter $\gamma$, a uniform large internal cutoff $A_{\rm cut}$, and an even spin label $k_0\ge2$. At the specified Han saddle, the leading complete-amplitude expansion has finite boundary blocks $B_{\boldsymbol\varsigma}$ with coefficients $b_{\boldsymbol\varsigma}$ and a first relative correction of order $A_{\rm cut}^{-1}$:

$$
\mathscr A(A_{\rm cut})
=\sum_{\boldsymbol\varsigma}b_{\boldsymbol\varsigma}B_{\boldsymbol\varsigma}
\bigl[1+O(A_{\rm cut}^{-1})\bigr].
\tag{MU.1}
$$

The leading bulk is topological. The first correction is carried by the gauge-fixed internal connection fluctuation $t_e=t_e^a(-iL^a)$. Let $d_1$ be the oriented face-edge coboundary. At even $k_0$, the source sign becomes $+1$ and the real transverse Hessian has the quadratic form

$$
t^{\mathsf T}\mathbb H_t t=-C_2\sum_h\|(d_1t)_h\|^2,
\qquad -\mathbb H_t=C_2d_1^*d_1\otimes I_3.
\tag{MU.2}
$$

The source constants obey

$$
C_2=\frac{d_{k_0}^{\,2}(d_{k_0}-1)(d_{k_0}+1)}{12C_0},
\quad C_0=d_{k_0}^{\,2}E_{k_0},
\quad E_k=k(k+2),\quad d_k=k+1.
$$

Thus $E_k=d_k^2-1$ and **exactly** $C_2=1/12$ on the declared block. The Gaussian saddle uses a Laplace-type $e^{S}$ sign convention with $\operatorname{Re}S\le0$. For the real negative Hessian block

$$
S_A(t)=S_{A,*}-\tfrac{A_{\rm cut}}2\,t^{\mathsf T}K_tt
+O(A_{\rm cut}\|t\|^3),\quad K_t=\tfrac1{12}d_1^*d_1\otimes I_3,
$$

and the connected Gaussian covariance coefficient is

$$
\boxed{G_{t,1}=\lim_{A_{\rm cut}\to\infty}A_{\rm cut}
\langle tt^{\mathsf T}\rangle_c
=12(d_1^*d_1)^{-1}\otimes I_3}
\tag{MU.3}
$$

on the gauge-reduced transverse subspace. The inverse is taken only where the gauge-fixed coboundary is invertible; a full-space inverse would retain gauge zeros. The K8 finite identity (13.2q) is the selected-model **quadratic placement** of the same coefficient. It does not identify the K8 abstract complex with Han's entire dynamical spin-foam refinement family.

### Continuum transport, rigging and curvature-bearing holonomy

Let $\lambda\preceq\lambda'$ denote a directed geometric refinement and $I_{\lambda\lambda'}$ its declared transport on geometric boundary data. The two naturality conditions are

$$
I_{\lambda\lambda'}T_\lambda
=T_{\lambda'}I_{\lambda\lambda'},
\qquad
r_{\lambda'}I_{\lambda\lambda'}
=\overline I_{\lambda\lambda'}r_\lambda.
\tag{MU.4}
$$

They say that both the geometry and the chosen observable give the same answer along either route through the refinement square. The compatibility transport compares local frames and shared-face bivectors; its tree-trivial compositions are distinct from curvature-bearing face holonomy of the physical connection. In particular, the exact compatible local gluing of a Lorentzian and Maxwell example can coexist with nonzero local curvature, independently tunable global holonomy, and unequal proper times. No flatness constraint on the physical curvature is imposed by comparing descriptions across a compatibility tree.

For the boundary test space $\mathcal E_\Sigma\subset\mathcal H_{\Sigma,\rm kin}\subset\mathcal E_\Sigma'$, let the distributional cylinder amplitude induce a rigging map $\eta_\Sigma:\mathcal E_\Sigma\to\mathcal E_\Sigma'$. With the reality, positivity and null hypotheses, its physical quotient is

$$
\mathcal H_{\Sigma,\rm phys}
=\overline{\mathcal E_\Sigma/\ker\eta_\Sigma}.
\tag{MU.5}
$$

Any first-variation boundary kernel $K_{1,\Sigma}$ descends to this quotient precisely when it annihilates the null space in each argument:

$$
\boxed{K_{1,\Sigma}(n,\phi)=0=K_{1,\Sigma}(\phi,n),\qquad
n\in\ker\eta_\Sigma.}
\tag{MU.6}
$$

*Proof.* If $\phi$ is replaced by $\phi+n$, the kernel changes by $K(n,\psi)$. The second argument is identical. Hence (MU.6) is necessary and sufficient for independence of quotient representatives. This is the physical descent test; it carries the observable rather than imposing its value.

### Non-Abelian compatibility and the tree transport lemma

For a finite good cover with local transition maps $G_{\alpha\beta}$, frame compatibility on a triple overlap is the equation

$$
\boxed{C_{\alpha\beta\gamma}
:=G_{\alpha\beta}G_{\beta\gamma}G_{\gamma\alpha}=I.}
\tag{MU.4a}
$$

Under a local frame re-choice $G_{\alpha\beta}\mapsto h_\alpha G_{\alpha\beta}h_\beta^{-1}$, the defect is conjugated by $h_\alpha$; hence its identity locus is invariant. This is a condition on comparison transitions.

**Lemma (finite sparse-complex factorization).** Let $K_0$ be a connected simply connected two-dimensional cell complex whose oriented edge assignments $G_e\in G$ obey $G_{\bar e}=G_e^{-1}$ and whose ordered face-boundary words all have transport $I$. Then there exist vertex frames $s_v$ with

$$
\boxed{G_{e:u\to v}=s_v s_u^{-1};
\quad\{s_v\}\text{ is unique up to a common right factor}.}
\tag{MU.4b}
$$

*Proof.* Choose a base vertex and spanning tree. For every vertex define $s_v$ as ordered transport along the unique tree path. The equation holds for each tree edge by construction. For any nontree edge, its closure with the two tree paths is a loop. Because every face-boundary transport equals the identity, transport factors through the fundamental groupoid. Simple connectivity makes this loop trivial, so its transport equals $I$ and the same edge factorization follows. Two choices of vertex frames differ by one common right factor because the complex is connected. $\square$

On neighboring cells $v,v'$ meeting in a face $f$, bivector and intrinsic-geometry agreement are independent residual equations:

$$
\Delta^B_{vv'f}=B_{v'f}-\epsilon_{vv'f}\operatorname{Ad}_{G_{v'v}}B_{vf},
\qquad
\Delta^q_{vv'f}=q_{f}^{(v')}-q_{f}^{(v)}.
\tag{MU.4c}
$$

Choose strictly positive weights on the squared norms of the cocycle, bivector and shape defects. Then the sum $\mathcal F_{\rm comp}$ vanishes **if and only if** every constituent defect vanishes. This is an exact finite zero-locus equivalence. The physical curvature-bearing connection uses a separate transport $U_e$ and face holonomy $H_f^{\rm phys}=\overrightarrow{\prod}_{e\subset\partial f}U_e$. The lemma never imposes $H_f^{\rm phys}=I$: it concerns the comparison transitions $G_e$. The exact Lorentzian Maxwell construction in *Motion and Difference* supplies the relevant existence example with compatible local gluing, nonzero curvature, nontrivial relative holonomy and unequal proper time. This preserves the curvature degree of freedom in the compatible continuum description.


### Spin-one transverse-traceless representation and the two physical helicities

Set $r=(1,-i)^{\mathsf T}/\sqrt2$, $b=Hr$. On the active spin-one doublet $\mathcal H_{\rm act}=\operatorname{span}\{|1,1\rangle,|1,-1\rangle\}$, choose the shear operators

$$
Q_+=\tfrac12(L_+^2+L_-^2)=\sigma_x,
\qquad Q_\times=\tfrac1{2i}(L_+^2-L_-^2)=\sigma_y.
\tag{MU.7}
$$

The unitary $W:r\mapsto|1,1\rangle$, $b\mapsto|1,-1\rangle$ obeys $WHW^\dagger=\sigma_x$, $WSW^\dagger=\sigma_y$, $WC_1W^\dagger=i\sigma_z$. Its parity-balanced state $\rho_{\rm pair}=(|1,1\rangle\langle1,1|+|1,-1\rangle\langle1,-1|)/2$ has $\operatorname{Tr}(\rho_{\rm pair}Q_AQ_B)=\delta_{AB}$, so the local two-direction Gram has rank two.

On the physical TT polarization plane let $\Pi_{\rm TT}^{(2)}$ be the projector and $\mathcal B_2(p;\mathfrak P_{\rm TT})$ the derivative of the actual boundary metric observable in the chosen physical amplitude. Under a regular refinement symbol

$$
\widehat{d_1^*d_1}(p)=\alpha_{\rm ref}p^2P_T(p)+O(p^4),
\quad\alpha_{\rm ref}>0,
\tag{MU.8}
$$

and continuity of $\mathcal B_2$ at zero momentum, the physical TT pole residue is

$$
\boxed{W_{\rm TT}=\frac{12}{\alpha_{\rm ref}}
\Pi_{\rm TT}^{(2)}\mathcal B_2(0)
(P_T\otimes I_3)\mathcal B_2(0)^\dagger
\Pi_{\rm TT}^{(2)}.}
\tag{MU.9}
$$

This is positive semidefinite because it is the Gram of the projected response map. With rotation covariance the two helicity projectors diagonalize $W_{\rm TT}$, and the coefficients are

$$
Z_\pm^{-1}=\frac{12}{\alpha_{\rm ref}}\beta_\pm^2,
\quad
\beta_\pm=\|(P_T\otimes I_3)\mathcal B_2(0)^\dagger t_\pm\|.
\tag{MU.10}
$$

If the selected packet also obeys the parity condition $H_{\rm TT}W_{\rm TT}H_{\rm TT}=W_{\rm TT}$, then $\beta_+=\beta_-=\beta_{\rm TT}$ and $W_{\rm TT}=(12\beta_{\rm TT}^2/\alpha_{\rm ref})\Pi_{\rm TT}^{(2)}$. The remaining physical test is the complete connected two-insertion calculation of $\mathcal B_2(0;\mathfrak P_{\rm TT})$ and the full-rank criterion (13.2t). It is an explicit model-dependent endpoint, not a missing definition.

The packet is the tuple $(\mathcal K_-,\Gamma_\Sigma,k_0,\gamma,\lambda_{\rm Han},b_{\boldsymbol\varsigma},\Psi_\Sigma,Q_+,Q_\times,\eta_\Sigma,\alpha_{\rm ref})$. In this expression the selected boundary graph has two probed locations, the test state has minimum $j=1$, and the other entries carry the chosen saddle, sector coefficients, quotient and physical momentum normalization. The mathematical local reader is complete. A positive full-amplitude pole remains contingent on the packet's actual overlap.


This section composes the axial return of Section 3, gravitational compatibility and quotient defined in (MU.4)--(MU.6), the ultraviolet Gaussian carrier derived from (MU.1)--(MU.3), and the separately typed Yang--Mills spectral-transfer contract.

**The axial quotient.** Put $L_{\rm ax}=L_{\log\Phi}$, $T=2\log\Phi$, and choose the Möbius coordinate of §4.1. The exact return and its independently readable lift are

$$
\boxed{\begin{aligned}
\chi_{\rm ax}(L_{\rm ax}z)&=\Phi^{-2}\chi_{\rm ax}(z),
&\Lambda(L_{\rm ax}z)&=\Lambda(z)+T,\\
[\Lambda+T]&=[\Lambda],
&\oint_{\rm core}\bar\alpha&=T>0.
\end{aligned}}
\tag{13.2h}
$$

The equality in the quotient and the difference on the covering coordinate are exact consequences of the same action; neither is an excitation-energy statement. The distinguished $i$-contact has $\Lambda(i)=0$. This carries the original *Linear Infinity* theorem into the present comparison without a new physical identification.

**The covariant gravitational quotient.** For overlap transitions $G_{\alpha\beta}$ with $G_{\beta\alpha}=G_{\alpha\beta}^{-1}$, and neighboring cells $v,v'$ meeting at face $f$, define

$$
\begin{aligned}
C_{\alpha\beta\gamma}&=G_{\alpha\beta}G_{\beta\gamma}G_{\gamma\alpha},\quad
\Delta^B_{vv',f}=B_{v'f}-\epsilon_{vv',f}\,\operatorname{Ad}_{G_{v'v}} B_{vf},\quad\epsilon_{vv',f}=\pm1,\\
\Delta^q_{vv',f}&=q_f^{(v')}-q_f^{(v)}\quad
\text{(both face metrics in one transported frame)},\\
\mathcal F_{\rm comp}&=\sum_{\alpha\beta\gamma}w_{\alpha\beta\gamma}\|C_{\alpha\beta\gamma}-I\|^2
+\lambda_B\sum_{vv',f}\|\Delta^B_{vv',f}\|^2+\lambda_q\sum_{vv',f}\|\Delta^q_{vv',f}\|^2.
\end{aligned}
$$

Here the sums range over the specified finite overlap/face complex, and all weights $w_{\alpha\beta\gamma},\lambda_B,\lambda_q$ are strictly positive. Therefore

$$
\boxed{\mathcal F_{\rm comp}=0
\iff \bigl(C_{\alpha\beta\gamma}=I,
\ \Delta^B_{vv',f}=0,\ \Delta^q_{vv',f}=0\bigr)
\text{ on every declared overlap and face}.}
\tag{13.2i}
$$

This finite compatibility equivalence is a sum-of-squares identity. It concerns compatibility transport. Physical gravitational face holonomy $H_f^{\rm phys}$ can differ from $I$. Under the stated *distributional refinement hypotheses*, a rigging map $P_\Sigma:\mathcal D_\Sigma\to\mathcal D'_\Sigma$ defines the physical quotient $q_{\rm grav}:\mathcal D_\Sigma\to\mathcal D_\Sigma/\ker P_\Sigma$, followed by Hilbert completion. The readout/transport refinement squares must commute, as in [22, Eqs. (30)--(31)].

The separate observable condition is the nonvanishing massless gravitational spin-two residue. On a fixed spatial slice with nonzero Fourier wavevector $\mathbf p$, let $\pi_{ij}(\mathbf p)=\delta_{ij}-p_ip_j/|\mathbf p|^2$. The standard three-space transverse--traceless projector on symmetric tensors is

$$
(P_{\rm TT}(\mathbf p))_{ij,kl}=
\tfrac12(\pi_{ik}\pi_{jl}+\pi_{il}\pi_{jk})-\tfrac12\pi_{ij}\pi_{kl},
\qquad P_{\rm TT}^2=P_{\rm TT}.
$$

In the two-point function below $p^2$ is the *Lorentzian four-momentum square*, while $P_{\rm TT}(p)$ abbreviates this spatial projector after the specified gauge and slicing. Han's ultraviolet fixed-point amplitude is topological at leading order, and its first nontrivial corrections are $O(A^{-1})$ (as evaluated above). An independent coefficient $Z_1^{\rm UV}$ is defined only where the required asymptotic limit exists. The source-level ultraviolet matching condition can therefore be stated as

$$
\boxed{\begin{gathered}
\mathcal A(A)=\mathcal A_*+O(A^{-1}),
\qquad
\mathcal F_{\rm comp}=0,\\
\mathcal W_2[G_{\rm grav,phys}]
:=\lim_{p^2\to0}p^2P_{\rm TT}(p)G_{\rm grav,phys}(p)P_{\rm TT}(p)
\ne0.
\end{gathered}}
\tag{13.2j}
$$

The first relation describes the published ultraviolet asymptotic sector. The second is the exact compatibility condition; the last is the **physical survival criterion**, whose application to the complete ultraviolet amplitude and its subleading deformation remains model-specific in the selected boundary amplitude. The graviton's massless pole is a gravitational observable. A positive **pure Yang--Mills** mass gap refers instead to the gauge-invariant excitation spectrum after its own constraints, vacuum projection and continuum limit. In a coupled theory containing massless photons or gravitons, a positive gap for the *entire* total Hamiltonian would be the wrong spectral predicate; the pure-gauge sector must be selected explicitly.

**Spectral-transfer lemma (exact, conditional).** Let $H_a\ge0$ be self-adjoint regulated **physical Yang--Mills Hamiltonians**, each transported to a common Hilbert-space reference with its physical energy normalization. Suppose their unique vacuum projections $P_{0,a}$ converge strongly to a rank-one vacuum projection $P_0$, their operators converge in the **strong-resolvent** sense to a self-adjoint $H_{\rm YM}^{\rm phys}$, and a single $\delta>0$ obeys

$$
\boxed{
H_a\succeq\delta(I-P_{0,a})
\quad\text{for every regulator }a.
\quad\Longrightarrow\quad
\operatorname{spec}(H_{\rm YM}^{\rm phys})
\subseteq\{0\}\cup[\delta,\infty).
}
\tag{13.2k}
$$

*Proof.* Choose a continuous compactly supported function $f$ with support inside $(0,\delta)$. The regulator bound implies $f(H_a)=0$. Strong-resolvent convergence gives $f(H_a)\to f(H_{\rm YM}^{\rm phys})$ strongly; hence $f(H_{\rm YM}^{\rm phys})=0$. Since such functions exhaust $(0,\delta)$, the limit has no spectrum there. Nonnegative operator limits have no negative spectrum. Choose also a continuous bounded function $g$ supported in $(-\delta/2,\delta/2)$ with $g(0)=1$; the same functional calculus gives $g(H_a)=P_{0,a}\to g(H_{\rm YM}^{\rm phys})=P_0$ strongly, fixing the zero eigenspace under the stated convergence assumptions. $\square$

**Exact boundary witness.** Set $M=mc^2>0$ and

$$
\mathscr H=\mathbb C\Omega_0\oplus\mathbb C e_D\oplus\ell^2(\mathbb N_0),
\quad H\Omega_0=0,
\quad He_D=M\sqrt5\,e_D,
\quad He_n=\frac{M}{n+1}e_n.
\tag{13.2l}
$$

The two-dimensional invariant summand has the same vacuum-shifted spectral separation $M\sqrt5$ as the selected Dirac block $A_1=Q$. Its full Hamiltonian has a unique vacuum and positive excited eigenvalues tending to zero. Therefore no $\delta>0$ satisfies (13.2k) on the full carrier. This is an exact non-entailment example; the separate non-Abelian Gauss-constraint witness of the explicit Gauss-algebra counterexample of *Minimum Mechanics 010q* further shows why gauge-algebra closure alone cannot enforce the bound. Neither example is asserted to be an interacting four-dimensional pure Yang--Mills theory.

The contract is (13.2k); the complete pure-gauge existence and positive-gap conditions are printed in Appendix C. The next section supplies finite curvature and physical-lattice witnesses for this transfer architecture.




## 11. Physical measurement and stationary field equations

Two explicit finite quantum constructions fix the preparation and instrument operators:

**Dirac boundary-state witness.** On the three-torus of side length $L=4\pi\hbar/(mc)$, the normalized periodic mode

$$
\boxed{\varphi_R(x)=L^{-3/2}e^{2\pi i x^1/L}|R,h=-1\rangle,
\qquad p=\frac{2\pi\hbar}{L}=\frac{mc}{2},
\quad k=-\frac{2hp}{mc}=1,\quad A_k=Q.}
\tag{13.2m}
$$

The finite periodic box and mode number one are **chosen boundary conditions**. The displayed state has unit norm and the marked free Dirac internal block, with the two energy signs of the right-slot state. The selected experimental source, observer preparation and observed consequences retain PREP-01.

**Two-outcome instrument witness.** Let $P_L=|L\rangle\langle L|$, $P_R=|R\rangle\langle R|$, and let $X$ interchange two orthogonal pointer states $|0\rangle,|1\rangle$. The controlled operator

$$
\boxed{\begin{aligned}
U_{\rm int}&=P_L\otimes I+P_R\otimes X,
&U_{\rm int}^{\dagger}U_{\rm int}&=I,\\
\mathcal I_j(\rho)&=P_j\rho P_j,
&p_j&=\operatorname{tr}\mathcal I_j(\rho),\\
\rho_j&=\frac{\mathcal I_j(\rho)}{p_j}\quad(p_j>0),
&M_{n+1}&=\operatorname{snoc}(M_n,(\Theta_{n+1},j,p_j)).
\end{aligned}}
\tag{13.2n}
$$

is a unitary dilation of a two-outcome projective instrument: $\mathcal I_L+\mathcal I_R$ is trace-preserving, and each $\mathcal I_j$ is completely positive. Orthogonal pointer states separate the two outcomes, while the indexed sequence records the comparison in the declared mathematical record space. A specified detector Hamiltonian, physical coupling, calibrated uncertainty, material record, and thermodynamic balance remain the INST-01 physical interface. The model does not select the boundary-state witness as an experimentally enacted preparation.

The existing preparation and instrument equations retain their source-defined physical interfaces. Their scope is fixed in the final closure theorem.

Use the stationary Einstein--Standard Model action with $\mathcal H$ for the Higgs doublet, $\mathcal A=(\mathcal A_c,W,B)$ for the independent gauge connections, and a torsion-free spin connection associated with $\Pi$. For this display set $\hbar=c=1$ and $\kappa=8\pi G_N$. The cosmological parameter is $\Lambda_{\rm cos}$, distinct from the Language Mechanics $\Lambda$ operator and the axial coordinate $\Lambda_{\rm ax}$:

$$
\begin{aligned}
\mathcal L_{\rm SM}={}&-\tfrac14\mathcal F_c^A{}_{\mu\nu}\mathcal F_{c,A}^{\mu\nu}
-\tfrac14 W^a{}_{\mu\nu}W_a^{\mu\nu}
-\tfrac14 B_{\mu\nu}B^{\mu\nu}\\
&-(D_\mu\mathcal H)^\dagger D^\mu\mathcal H
-V(\mathcal H^\dagger\mathcal H)
+\mathcal L_{\rm ferm}^{\rm chiral}+\mathcal L_Y,\\
S_{\rm tot}={}&\int_{\mathcal M}d^4x\sqrt{-g}\,
\left[\frac{R(g)-2\Lambda_{\rm cos}}{2\kappa}+\mathcal L_{\rm SM}\right].
\end{aligned}
\tag{13.1}
$$

For compactly supported variations, the standard field equations are the functional Euler–Lagrange equations of this action. On the matter shell, independent coframe variation gives the Einstein--matter equation in the stated tetrad setting. Independent gauge, Higgs and chiral spinor variations retain their gauge representations, currents, and boundary conditions. The displayed action is the **classical/tetrad Einstein–Standard Model system** at the conventional field-theory level: its quantum Standard Model observables use the corresponding renormalized quantum theory; its gravitational sector retains the classical/effective domain [16, 17]. In particular, a finite root representation and a variational system are different levels of the result.

The **institutional comparison criterion** requires a specified action and field content, independently varied Euler–Lagrange equations, gauge/diffeomorphism and spin-frame constraints, and comparisons of gauge-invariant observables with calibrated data and uncertainty. The Particle Data Group [16] provides reference field-theory reviews; calibrated experimental results retain their own instruments and uncertainties. PREP-01, INST-01, the selected simple non-null $F_{\rm em}=f$ branch, global spin and gauge-bundle selection, root-to-physical parameter prediction, and quantum-gravitational completion retain the source-defined OPEN or external-input offices.

**Unified field-equation capstone — standard stationary-action form.** Let $\mathcal X=(\Pi,\mathcal A,\mathcal H^\dagger,\bar\psi)$, with each independent variable and its representation specified above. The compact final field equation is the vanishing of the full variational residual:

$$
\boxed{\begin{gathered}
\boldsymbol{\mathcal E}_{\rm EH+SM}[\mathcal X]
:=\frac1{\sqrt{-g}}
\begin{pmatrix}
\delta S_{\rm tot}/\delta\Pi\\
\delta S_{\rm tot}/\delta\mathcal A\\
\delta S_{\rm tot}/\delta\mathcal H^\dagger\\
\delta S_{\rm tot}/\delta\bar\psi
\end{pmatrix}
=\mathbf0,\\[3pt]
S_{\rm tot}=\int_{\mathcal M}\!d^4x\sqrt{-g}\,
\left(\frac{R(g)-2\Lambda_{\rm cos}}{2\kappa}+\mathcal L_{\rm SM}\right),\\[3pt]
g=\Pi^{\mathsf T}(G\oplus I_2)\Pi,
\qquad G=[Q,\Omega],\qquad Q^2=Q+I.
\end{gathered}}
\tag{13.2}
$$

**Result by carrier.** (13.2) supplies the stationary Einstein--Standard Model action; (13.2a)--(13.2n) preserve the original finite and conditional contacts; (13.2o)--(13.2ad) supply the finite curvature, TT, gauge-regulator, refinement, central-Theta, and $D_4$-color tests. Their physical boundary is fixed by the six-row register of §13.2.5.

---




## 12. The observable quotient and non-entailment boundary

*Exact quantum-mechanical observable quotient. $1+1=2$: refusal of erasure and strength inflation.*

**Proof by refusal (inherited).** A condition declares its candidates, permissible re-posing, and reader resolution: $D=(\Sigma,R,\rho)$. Its constraint declares the admissible continuations. In *Condition & Constraint: Structure Without Foundation*, Lemma 5.1 proves the following erasure obstruction. For histories $h_1,h_2$, a source chart $W$, and the required comparison quotient $\pi_\rho$,

$$
\boxed{
W(h_1)=W(h_2),\quad \pi_\rho(h_1)\ne\pi_\rho(h_2)
\ \Longrightarrow\
\nexists C:\ C\circ W=\pi_\rho
\text{ on both }h_1,h_2.
}
\tag{C.1}
$$

*Proof.* Every function $C$ assigns equal outputs to equal inputs, whereas the promised quotient assigns different outputs. $\square$

The result holds at the declared reader quotient; the namespace is fixed at (0.1).

**1. Original condition.** The original problem statement (*Quantum Yang--Mills Theory*, Jaffe--Witten, \S4, printed p. 6) reads:

> Prove that for any compact simple gauge group $G$, a non-trivial quantum Yang--Mills theory exists on $\mathbb R^4$ and has a mass gap $\Delta>0$.

The same official pose requires axiomatic quantum-field properties at least as strong as the named accepted frameworks. Its surrounding specification requires gauge-invariant local fields, the intended short-distance Yang--Mills behavior, a positive-energy vacuum, and a finite positive mass threshold. In the present type system, its two necessary offices are

$$
\boxed{
\forall G\in\mathsf{CompactSimple},\quad
\mathsf E_G\ \land\ \mathsf M_G,
\quad
\begin{cases}
\mathsf E_G:\ \text{nontrivial axiomatic continuum pure YM on }\mathbb R^4,\\
\mathsf M_G:\ \exists\Delta_G>0,\quad
\operatorname{spec}(H_G)\cap(0,\Delta_G)=\emptyset_{\rm set}.
\end{cases}}
\tag{C.2}
$$

Here $H_G\ge0$ is the self-adjoint physical time-translation generator of the *constructed* theory. Its normalized vacuum $\Omega_G$ obeys $H_G\Omega_G=0$; uniqueness of the vacuum is assumed for the quotient theorem below. This construction is for **pure Yang--Mills**, separately from the electron's electroweak Higgs--Dirac dynamics.

**2. Refusal of spectral substitution.** The finite helicity-resolved Dirac contact has the exact result

$$
\boxed{A_1=Q,\qquad \Delta E_{\rm Dirac}/(mc^2)=\sqrt5,
\qquad 5\|D_1(s)\|_{\rm HS}^2=2.}
\tag{C.3}
$$

It proves the complete spectral and reader relation of that two-state carrier. Equation (13.2l) gives a direct-sum Hamiltonian with the same distinguished finite separation and additional positive excitation energies $mc^2/(n+1)\to0$. Consequently a positive finite-block gap **does not entail** the positive gap of a larger Hamiltonian. The independent non-Abelian Gauss-algebra counterexample in *Minimum Mechanics 010q* refuses the same inference from classical constraint brackets alone. These counterexamples test **entailment**; their carriers are not asserted to be four-dimensional Yang--Mills field theories.

**3. Exact gauge-invariant observable quotient.** Fix a theory satisfying $\mathsf E_G$ and suppose it admits a unital $*$-algebra $\mathfrak A_G$ of bounded gauge-invariant observables on its physical Hilbert space $\mathcal H_G$. Write the vacuum functional and its null space as

$$
\begin{aligned}
\omega_G(A)&=\langle\Omega_G,A\Omega_G\rangle,\\
\mathcal N_{\omega_G}&=\{A\in\mathfrak A_G:\omega_G(A^*A)=0\},\\
\mathcal H_{\omega_G}&=\overline{\mathfrak A_G/\mathcal N_{\omega_G}},\quad
\langle[A],[B]\rangle=\omega_G(A^*B).
\end{aligned}
\tag{C.4}
$$

The map $U_G:[A]\mapsto A\Omega_G$ is an isometry onto $\overline{\mathfrak A_G\Omega_G}$. For any $A,B$,

$$
\boxed{\|[A]-[B]\|^2=\omega_G((A-B)^*(A-B))
=\|(A-B)\Omega_G\|^2.}
\tag{C.5}
$$

Thus the quotient identifies **exactly the null differences of vacuum-generated state vectors**. The observable operators retain their distinct actions on the full quotient representation. If the physical sector is vacuum-cyclic,

$$
\overline{\mathfrak A_G\Omega_G}=\mathcal H_G,
\qquad
\overline{\{(A-\omega_G(A)I)\Omega_G:A\in\mathfrak A_G\}}
=\Omega_G^\perp,
\tag{C.6}
$$

then $U_G$ is unitary and the quotient resolves the entire stated physical excitation space. **Cyclicity is a necessary premise for that full-space conclusion.** Without it, the theorem below applies only to the cyclic sector, and no low-energy state outside that sector may be discarded by calling it unread.

**4. Observable mass-gap theorem (exact equivalence).** Assume (C.4)--(C.6), $H_G\ge0$, $\ker H_G=\mathbb C\Omega_G$, and choose $\tau>0$ and $\Delta>0$. For $B=A-\omega_G(A)I$, $A\in\mathfrak A_G$, define the Euclidean-time spectral read

$$
\mathcal C_{\tau}(A)
:=\langle B\Omega_G,e^{-\tau H_G}B\Omega_G\rangle.
\tag{C.7}
$$

Then

$$
\boxed{\begin{aligned}
&\operatorname{spec}(H_G)\subseteq\{0\}\cup[\Delta,\infty)
\\[-1pt]
&\qquad\Longleftrightarrow\\[-1pt]
&\mathcal C_{\tau}(A)
\le e^{-\tau\Delta}\,\omega_G(B^*B)
\quad\text{for every }A\in\mathfrak A_G.
\end{aligned}}
\tag{C.8}
$$

*Proof.* Under the spectral inclusion, the spectral theorem gives $e^{-\tau H_G}\preceq e^{-\tau\Delta}I$ on $\Omega_G^\perp$, proving the inequality. Conversely, by (C.6) the centered observable vectors form a dense linear subspace of $\Omega_G^\perp$. Since $e^{-\tau H_G}$ is bounded and self-adjoint, the quadratic inequality extends to that whole subspace's closure. If the spectrum of $H_G$ met $(0,\Delta)$, a nonzero vector in the corresponding spectral subspace would have strictly larger Euclidean-time expectation than $e^{-\tau\Delta}$ times its norm squared, contradicting the inequality. The unique vacuum and positivity complete the inclusion. $\square$

The read in (C.7) is the Euclidean-time semigroup correlation of the constructed physical Hamiltonian. Equation (C.8) is the exact equivalence of its two spectral tests; (C.2) separately quantifies continuum existence over compact simple groups.

**5. Inverse return and proof carriage.** The exact inverse chain is

$$
\boxed{
\begin{gathered}
\text{original continuum existence }\mathsf E_G
\ +\ \text{positive spectral gap }\mathsf M_G\\
\Updownarrow\quad\text{(given a vacuum-cyclic physical theory)}\\
\text{complete observable quotient }\mathcal H_{\omega_G}\simeq\mathcal H_G
\ +\ \text{uniform read bound (C.8)}.
\end{gathered}}
\tag{C.9}
$$

The first equivalence is at the already constructed, vacuum-cyclic theory. It leaves the existence condition $\mathsf E_G$, the universal quantifier over compact simple groups, and the positive numerical estimate $\Delta_G$ fully visible. The separately proved strong-resolvent transfer contract (13.2k) specifies one sufficient route for carrying a uniform regulator bound to the continuum; its hypotheses remain to be demonstrated for the target gauge theories.

In the **proof-carriage mnemonic** $1+1=2$, the two units are the problem's *existence* and *gap* obligations. $1+1<2$ names deletion of a required distinction (erasure); $1+1>2$ names introduction of an unwitnessed inference (strength inflation). These names do not alter ordinary arithmetic or assert a new quantum spectrum. Their formal content is exactly the prior erasure lemma, the bounded spectral equivalence, and the refusal of the finite-to-continuum inference.

**Result.** The coherent observable quotient and mass-gap equivalence are **PROVED under (C.4)--(C.6)**. The finite Higgs--Dirac spectral/read identity and the two non-entailment witnesses retain their own exact carriers. Construction of the requisite nontrivial continuum Yang--Mills theory and its positive physical spectral bound for every compact simple $G$ retains the original condition **YM-GAP-01**. The theorem's mathematical strength is fixed by these equations; its final required witness remains the continuum construction and estimate.


## 13. Exact verification and source custody

The independently replayed finite controls are: complete K8/TT/refinement (24/0), one-plaquette regulator (22/0), D4/color and central Theta arithmetic (28/0), source-matched Color Bridge (84/0), and root--TT contact (9/0). These tests certify their exact matrix, cochain, representation, and finite regulator statements. The infinite Jacobi and functional-calculus steps are separately demonstrated in the text.

Parent equation addresses are retained on all reproduced results. The earlier v0.18 and v0.19 manuscripts remain fixed as archival sources. The classical Einstein--Maxwell ADM generator, Han's Gaussian TT carrier, and the pure-gauge quantum spectral prediction retain their different physical operators. The present work claims (13.2ae) and publishes (13.2af) as its falsification test.

## 14. Closure theorem and return to the root

**Theorem (exact deterministic carriage and conditional spectral transport).** With all objects on their stated carriers, the source-integrated chain is

$$
\boxed{\begin{gathered}
Q^2=Q+I,\qquad G=[Q,\Omega],\qquad G^2=5I,\\
A_1=Q,\qquad
(\Delta E_{\rm Dirac}/mc^2)^2\|D_1\|_{\rm HS}^2=2,\\
d_1^*d_1=8P_{\rm curv},\qquad
B_DP_{\rm curv}B_D^{\mathsf T}\succeq\tfrac34 I_8,\\
H_N\xrightarrow{\rm n.r.}H_\square\quad(a,g>0\ \mathrm{fixed}),\\
\left[\widehat H_\lambda\succeq\delta(I-P_{0,\lambda})\ \land\
\widehat H_\lambda\xrightarrow{\rm s.r.}H_G\ \land\
P_{0,\lambda}\xrightarrow{\rm s}P_{0,G}\right]\\
\Longrightarrow H_G\succeq\delta(I-P_{0,G})
\Longleftrightarrow q_G(\tau)\le e^{-\tau\delta}<1.
\end{gathered}}
\tag{FM.1}
$$

*Proof.* The first line follows from direct matrix multiplication. The second is the finite Dirac commutator/dephasing identity. The complete $K_8$ coboundary and the exact transported Gell--Mann coefficients produce the third line. The fourth follows from compact resolvent, Jacobi simplicity, and norm-resolvent cutoff convergence at fixed $a,g$. The implication on the last two lines is the strong-resolvent spectral-transfer theorem under the explicitly displayed **physical** hypotheses. The final equivalence is the vacuum-cyclic GNS semigroup criterion (C.8). Every arrow carries its own domain and proof; the authorial assertion (13.2ae) selects the positive physical side of the last equivalence and receives the falsifier (13.2af). $\square$

The classical Suture Hamiltonian (MS.6)--(MS.8) and the ultraviolet TT response (MU.9)--(MU.10) provide independently typed gravity/Maxwell and gravitational interfaces. Their proofs enter the master text directly. The invariant $\sqrt5$ belongs to the root and marked Dirac mode; the pure Yang--Mills continuum gap $\Delta_G$ has the physical energy units and remains the explicit prediction under test.

The final mathematical return is

$$
\boxed{\underbrace{Q^2=Q+I}_{\text{root recurrence}}
\Longrightarrow\underbrace{\Phi=1+\Phi^{-1}}_{\text{positive eigenline}},
\qquad
\underbrace{[\Lambda+2\log\Phi]=[\Lambda]}_{\text{quotient return}},
\quad\underbrace{\Lambda\mapsto\Lambda+2\log\Phi}_{\text{carried lift}}.}
\tag{FM.2}
$$

The proof has returned to its first reference. The continuum spectral claim has an explicit test; no further branch is needed to state the result.

**CENTER CLOSES $\mid$ SCOPE OPENS.**

\newpage
## References

### External foundations and physical sources

1. A. Jaffe and E. Witten, **“Quantum Yang--Mills Theory,”** in *The Millennium Prize Problems*, J. Carlson, A. Jaffe, and A. Wiles (eds.), Clay Mathematics Institute / American Mathematical Society (2006), pp. 129--152. <https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf>.

2. C. N. Yang and R. L. Mills, **“Conservation of Isotopic Spin and Isotopic Gauge Invariance,”** *Physical Review* **96**, 191--195 (1954). <https://doi.org/10.1103/PhysRev.96.191>.

3. P. A. M. Dirac, **“The Quantum Theory of the Electron,”** *Proceedings of the Royal Society of London A* **117**, 610--624 (1928). <https://doi.org/10.1098/rspa.1928.0023>.

4. K. G. Wilson, **“Confinement of Quarks,”** *Physical Review D* **10**, 2445--2459 (1974). <https://doi.org/10.1103/PhysRevD.10.2445>.

5. J. Kogut and L. Susskind, **“Hamiltonian Formulation of Wilson's Lattice Gauge Theories,”** *Physical Review D* **11**, 395--408 (1975). <https://doi.org/10.1103/PhysRevD.11.395>.

6. I. D'Andrea, C. W. Bauer, D. M. Grabowska, and M. Freytsis, **“New Basis for Hamiltonian SU(2) Simulations,”** *Physical Review D* **109**, 074501 (2024). <https://doi.org/10.1103/PhysRevD.109.074501>.

7. H. Fritzsch, M. Gell-Mann, and H. Leutwyler, **“Advantages of the Color Octet Gluon Picture,”** *Physics Letters B* **47**, 365--368 (1973). <https://doi.org/10.1016/0370-2693(73)90625-4>.

8. M. Reed and B. Simon, *Methods of Modern Mathematical Physics, Volume I: Functional Analysis*, revised and enlarged edition, Academic Press (1980).

9. T. Kato, *Perturbation Theory for Linear Operators*, second edition, Springer, Classics in Mathematics (1995). <https://doi.org/10.1007/978-3-642-66282-9>.

10. I. E. Segal, **“Irreducible Representations of Operator Algebras,”** *Bulletin of the American Mathematical Society* **53**, 73--88 (1947). <https://doi.org/10.1090/S0002-9904-1947-08742-5>.

11. M. Han, **“Ultraviolet Fixed Point in Covariant Loop Quantum Gravity,”** *Physical Review D* **114**, 044040 (2026). <https://doi.org/10.1103/d8s7-jqfl>.

12. M. Bruno, E. Colafranceschi, F. M. Mele, and C. Rovelli, **“Structure of the Continuum Limit of Spin Foams,”** *Physical Review D* **114**, 066005 (2026). <https://doi.org/10.1103/7493-9nb7>.

13. B. Dittrich and A. Kogios, **“From Spin Foams to Area Metric Dynamics to Gravitons,”** *Classical and Quantum Gravity* **40**, 095011 (2023). <https://doi.org/10.1088/1361-6382/acc5d9>.

14. J. R. Taylor, *Classical Mechanics*, University Science Books (2005), Hamiltonian and variational mechanics context.

15. JCGM, *International Vocabulary of Metrology: Basic and General Concepts and Associated Terms*, third edition, JCGM 200:2012 (2012), <https://www.bipm.org/en/committees/jc/jcgm/publications>; and JCGM, *Evaluation of Measurement Data: Guide to the Expression of Uncertainty in Measurement*, JCGM 100:2008 (2008), same institutional source.

16. Particle Data Group, S. Navas et al. (2024), **“Review of Particle Physics,”** *Physical Review D* **110**, 030001 (2024), and associated 2025 updates to the field reviews. <https://pdg.lbl.gov/>.

17. A. Einstein, **“Die Feldgleichungen der Gravitation,”** *Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften* (Berlin), 844--847 (1915).

18. E. Noether, **“Invariante Variationsprobleme,”** *Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse*, 235--257 (1918).

19. P. W. Higgs, **"Broken Symmetries and the Masses of Gauge Bosons,"** *Physical Review Letters* **13**, 508--509 (1964). <https://doi.org/10.1103/PhysRevLett.13.508>.

20. S. Weinberg, **"A Model of Leptons,"** *Physical Review Letters* **19**, 1264--1266 (1967). <https://doi.org/10.1103/PhysRevLett.19.1264>.

21. F. Englert and R. Brout, **"Broken Symmetry and the Mass of Gauge Vector Mesons,"** *Physical Review Letters* **13**, 321--323 (1964). <https://doi.org/10.1103/PhysRevLett.13.321>.

22. J. C. Maxwell, **"A Dynamical Theory of the Electromagnetic Field,"** *Philosophical Transactions of the Royal Society of London* **155**, 459--512 (1865). <https://doi.org/10.1098/rstl.1865.0008>.

23. D. Hilbert, **"Die Grundlagen der Physik (Erste Mitteilung),"** *Nachrichten von der Königlichen Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse*, 395--407 (1915). <https://resolver.sub.uni-goettingen.de/purl?PPN252457811_1915>.

24. J. Engle, E. Livine, R. Pereira, and C. Rovelli, **"LQG Vertex with Finite Immirzi Parameter,"** *Nuclear Physics B* **799**, 136--149 (2008). <https://doi.org/10.1016/j.nuclphysb.2008.02.018>.

25. H. Yukawa, **"On the Interaction of Elementary Particles. I,"** *Proceedings of the Physico-Mathematical Society of Japan* **17**, 48--57 (1935). <https://doi.org/10.11429/ppmsj1919.17.0_48>.

### Internal construction provenance (the proofs needed here are reproduced above)

26. A. V. Coppa, *Suture Field Dynamics: Regular Hamiltonian Reduction* (9 November 2026), SD.0--SD.30; expanded source edition, including SD.20f and the regular magnetic branch.

27. A. V. Coppa, *The 28-Seam Color-Bracket Adapter*, v0.1 (21 August 2026), and *Color Bridge Read* (6 December 2026), exact transported bracket and equivariant selector.

28. A. V. Coppa, *Scope Recognition: Metric Minimum* (31 October 2026), complete $K_8$ pair/triangle compatibility and seven matchings.

29. A. V. Coppa, *Continuum Closure in Covariant Loop Quantum Gravity*, v1.1 (2 September 2026), and *Contact Recognition Continuum*, edition 1.15 (24 September 2026).

30. A. V. Coppa, *Ultraviolet Fixed-Point Closure: Gaussian Carrier and Minimum TT Reader*, v0.6 (25 September 2026), and *Root--TT Contact Adapter Read* (5 December 2026).

31. A. V. Coppa, *Infinity Mirror Stick*, v0.18 complete archive (11 December 2026), and *Infinity Mirror Stick*, v0.19 exact spectral focused edition (11 December 2026). The present master is a source-integrated new edition and preserves parent equation addresses on reproduced statements.
