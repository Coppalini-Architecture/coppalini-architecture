# Euler’s Identity in the Electromagnetic Prism
*Three phase planes, one stress tensor*

Anthony Vito Coppa · Coppalini Architecture  
30 December 2026 · v1.0 publication candidate

**An electromagnetic field can turn while its gravitational stress remains exactly unchanged.**

In four-dimensional spacetime, an electromagnetic field has six independent components. The metric and orientation give these six components a quarter-turn; a null coframe sorts them into three planes. The three quarter-turns together give an exact physical-field representation of Euler's identity:

$$
e^{\pi\star}+I_6=0.
$$

Here $\star$ is the Lorentzian Hodge operator acting on real electromagnetic two-forms. The angle is an electromagnetic duality phase. A half-turn reverses the field; a full turn returns it. Throughout the turn, the electromagnetic stress tensor is invariant.

**The field turns. Its stress endures.**

## 1. The reference

The marked minimum of *The Geometry of Reference* [1, §2] begins with the integer operator and the order of its comparison:

$$
Q=\begin{pmatrix}1&1\\1&0\end{pmatrix},
\qquad P_H=\begin{pmatrix}0&0\\0&1\end{pmatrix}.
$$

Their commutators give the quarter-turn and the indefinite metric template:

$$
\begin{aligned}
\Omega&=[Q,P_H]=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\\
G&=[Q,\Omega]=\begin{pmatrix}-2&1\\1&2\end{pmatrix}.
\end{aligned}
\tag{1}
$$

$$
Q^2=Q+I_2,\qquad \Omega^2=-I_2,\qquad G^2=5I_2.
$$

The geometric lift is an oriented Lorentzian four-dimensional coframe $(\theta^0,\theta^1,\theta^2,\theta^3)$, with the metric

$$
g=\theta^T(G\oplus I_2)\theta.
$$

Let $\Phi=(1+\sqrt5)/2$. Its two normalized null covectors are

$$
\ell_+=\Phi\theta^0+\theta^1,
\qquad
\ell_-=-\Phi^{-1}\theta^0+\theta^1.
\tag{2}
$$

The inverse metric pairs each edge with itself to zero and pairs the two edges with one another to one. Writing $e^2=\theta^2$, $e^3=\theta^3$, the metric and its chosen volume are

$$
\begin{aligned}
g&=\ell_+\otimes\ell_-+\ell_-\otimes\ell_+
+e^2\otimes e^2+e^3\otimes e^3,\\
\mathrm{vol}_g&=\ell_+\wedge\ell_-\wedge e^2\wedge e^3
=\sqrt5\,\theta^{0123}.
\end{aligned}
\tag{3}
$$

The two null edges and the transverse plane are the reference frame. The physical coframe supplies the particular spacetime geometry [1, §3]. The value of $\Phi$ fixes the positions of the null edges in the marked $\theta$ coordinates; the Hodge and stress identities below depend only on the normalized null pairing and the oriented transverse metric.

## 2. The prism turns

Four directions give six independent two-forms. Write their geometric placements as

$$
\begin{aligned}
\mathcal E&=\ell_+\wedge\ell_-,&
\mathcal B&=e^2\wedge e^3,\\
a&=\ell_+\wedge e^2,&b&=\ell_+\wedge e^3,\\
c&=\ell_-\wedge e^2,&d&=\ell_-\wedge e^3.
\end{aligned}
$$

Edge with edge is electric. Across with across is magnetic. One edge with across is light-type.

The metric and the oriented volume define the Hodge operator uniquely by

$$
\alpha\wedge\star\beta
=\langle\alpha,\beta\rangle_{g^{-1}}\,\mathrm{vol}_g
\qquad(\alpha,\beta\in\Lambda^2T_p^*M).
\tag{4}
$$

The pairing here is the induced bilinear pairing on two-forms. Direct evaluation gives

| Plane | First turn | Second turn |
|---|---|---|
| Electric–magnetic | $\star\mathcal E=-\mathcal B$ | $\star\mathcal B=\mathcal E$ |
| Plus-edge polarization | $\star a=b$ | $\star b=-a$ |
| Minus-edge polarization | $\star c=-d$ | $\star d=c$ |

For example, $\mathcal E$ has squared norm $-1$ and $\mathcal B$ has squared norm $+1$. Their wedge product is the volume, so the first pair follows from (4). For the mixed forms, the only nonzero pairings among $a,b,c,d$ are $\langle a,c\rangle=\langle b,d\rangle=1$ and their reversals. Since $a\wedge d=-\mathrm{vol}_g$ and $b\wedge c=\mathrm{vol}_g$, (4) gives the remaining four images.

**Theorem 1 — The three quarter-turns.** In the ordered basis $(\mathcal E,\mathcal B; a,-b; c,d)$,

$$
\boxed{[\star]=\Omega\oplus\Omega\oplus\Omega.}
\tag{5}
$$

Consequently,

$$
\star^2=-I_6,\qquad
U(\vartheta)=e^{\vartheta\star}
=I_6\cos\vartheta+\star\sin\vartheta,
$$

$$
U(\pi)=-I_6,\qquad U(2\pi)=I_6.
\tag{6}
$$

*Proof.* The six images in the table give (5). Squaring each block gives $-I_2$. Separating even and odd powers of the exponential proves (6). ∎

Every real linear operator squaring to minus the identity admits a basis of quarter-turn blocks. The particular content of (5) is the explicit electromagnetic placement of those blocks: the electric–magnetic plane and the two null-edge polarization planes. The Hodge operator is the geometric realization of multiplication by $i$ on the real two-form space. The common phase acts on three independent real planes. The six field components therefore have two complementary organizations:

$$
\underbrace{1+4+1}_{\text{geometric placement}}
=
\underbrace{2+2+2}_{\text{phase planes}}
=6.
$$

The first reveals where the field lies in spacetime. The second reveals how its duality phase turns. The two null edges carry opposite senses of transverse polarization in the displayed transverse orientation.

The electric–magnetic plane also has a direct exterior-field example. At distances large compared with the nucleus, an ideal stationary alpha particle is modeled electrostatically as a point charge $+2e$. A radial reference frame places its Coulomb two-form in the time–radial plane, $F=E(r)\mathcal E$. Its mathematical duality orbit is

$$
F_\vartheta=E(r)(\mathcal E\cos\vartheta-\mathcal B\sin\vartheta).
$$

The electric source and boundary conditions select the physical member of this orbit. The turn is a relation among two-forms, not a mechanism for converting an alpha particle into a magnetic source.

## 3. Difference under the turn

Define the two signed invariants

$$
\mathcal I=\tfrac12F_{\mu\nu}F^{\mu\nu},
\qquad F\wedge F=2\mathcal J\,\mathrm{vol}_g.
$$

With $F_\vartheta=U(\vartheta)F$, the two invariant values turn at twice the field phase:

$$
\boxed{
\mathcal I(F_\vartheta)+2i\mathcal J(F_\vartheta)
=e^{2i\vartheta}\big(\mathcal I(F)+2i\mathcal J(F)\big).
}
\tag{7}
$$

Indeed, the induced pairing satisfies $\langle\star F,\star F\rangle=-\langle F,F\rangle$ and $\langle F,\star F\rangle=-2\mathcal J$. Expanding the square and wedge of $F_\vartheta$ yields (7). Thus $\mathcal I^2+4\mathcal J^2$ survives the turn. The null condition $\mathcal I=\mathcal J=0$ also survives.

A nonzero null electromagnetic field has one distinguished null direction. Choose the null coframe with $\ell_+$ along that direction, and the field sits on that edge alone. Indeed, $F\wedge F=0$ makes a nonzero $F$ simple, and $\mathcal I=0$ makes its two-plane degenerate under the induced metric. The radical is a unique null line in Lorentzian signature; a spacelike complement supplies the transverse polarization. An arbitrary, unadapted coframe may give the same field electric and magnetic components as well.

Within the mixed sector of a fixed null coframe, consider the general placement

$$
F=\ell_+\wedge(u_1e^2+u_2e^3)
+\ell_-\wedge(v_1e^2+v_2e^3).
$$

Its invariants are

$$
\mathcal I=2\mathbf u\cdot\mathbf v,
\qquad \mathcal J=-(u_1v_2-u_2v_1).
$$

If both vanish, the two transverse vectors have zero dot product and zero determinant. One must be zero. Thus a nonzero null field confined to this mixed sector uses one edge, and its duality turn stays on that edge while changing the transverse direction.

Every non-null field admits an adapted coframe where only the electric–magnetic phase plane is occupied [1, §3]. In such a frame, $F=E\mathcal E+B\mathcal B$ and

$$
\mathcal I=B^2-E^2,\qquad \mathcal J=EB.
$$

Equation (7) accounts for the changing electric and magnetic shares of the same duality orbit.

## 4. What gravity reads

Use rationalized natural units. At a fixed spacetime point the electromagnetic stress tensor is

$$
T_{\mu\nu}(F)=F_{\mu\alpha}F_\nu{}^\alpha
-\tfrac14g_{\mu\nu}F_{\alpha\beta}F^{\alpha\beta}.
$$

It can equally be written as a paired read:

$$
T_{\mu\nu}(F)=\tfrac12\left(
F_{\mu\alpha}F_\nu{}^\alpha+
(\star F)_{\mu\alpha}(\star F)_\nu{}^\alpha
\right).
\tag{8}
$$

The turn rotates the pair $(F,\star F)$ through an ordinary orthogonal rotation. The sum of their two contracted squares is unchanged. Therefore $T(F_\vartheta)=T(F)$ for every angle.

There is an exact converse, the pointwise algebraic electromagnetic reconstruction associated with Rainich [4].

**Theorem 2 — The complete stress read.** At a point with a fixed, oriented Lorentzian metric, for any real two-forms $F_1,F_2$,

$$
\boxed{
T(F_1)=T(F_2)
\quad\Longleftrightarrow\quad
F_2=e^{\vartheta\star}F_1
\text{ for some }\vartheta\in\mathbb R.
}
\tag{9}
$$

*Proof.* Choose an oriented orthonormal coframe of signature $(-+++)$, with electric and magnetic components defined by $E_i=F_{0i}$ and $F_{ij}=\epsilon_{ijk}B_k$. Let $w=T_{00}$ and $z=\mathbf E+i\mathbf B$. Direct contraction gives

$$
\begin{aligned}
w&=\tfrac12(|\mathbf E|^2+|\mathbf B|^2),\\
T_{0i}&=(\mathbf E\times\mathbf B)_i,\\
T_{ij}&=w\delta_{ij}-E_iE_j-B_iB_j.
\end{aligned}
$$

These are the covariant components in this convention. Together they recover the Hermitian matrix

$$
(zz^\dagger)_{ij}
=w\delta_{ij}-T_{ij}-i\epsilon_{ijk}T_{0k}.
\tag{10}
$$

If $w=0$, both fields vanish. Otherwise $zz^\dagger$ has rank one. Equality of two such matrices implies equality of their one-dimensional complex images, so $z_2=\lambda z_1$ for some $\lambda$ with $|\lambda|=1$. In this orientation $\star$ acts on the observer variables by $(\mathbf E,\mathbf B)\mapsto(\mathbf B,-\mathbf E)$; hence $z\mapsto -iz$. Writing $\lambda=e^{-i\vartheta}$ gives precisely $F_2=e^{\vartheta\star}F_1$. The reverse implication follows from (8), or directly from the invariance of (10). ∎

For a nonzero field the orbit is a circle. The stress read identifies that whole orbit, including its amplitude and every relation invariant under the common phase. The zero field has a one-point orbit.

Equivalently, the stress map is injective on the pointwise quotient $\Lambda^2T_p^*M/U(1)$ into its image. This is the exact recovery statement: the stress determines the orbit, while the additional duality angle selects the field.

In Einstein's equation, where the metric, cosmological term, coupling and other matter stresses are specified, the remaining curvature balance determines the electromagnetic stress. By (9) this gravitational read determines precisely the electromagnetic duality orbit pointwise. Maxwell's equations and source data govern the remaining phase and its variation from point to point.

## 5. The coupled wave

The smooth massless Einstein–Maxwell–Dirac pp-wave retained in *The Geometry of Reference* [1, §4; 2, §9.3.1; 3, §17] gives the prism an exact curved-spacetime instance:

$$
\begin{aligned}
\mathrm ds^2&=-2\mathrm du\,\mathrm dv+\mathrm dx^2+\mathrm dy^2
+H\mathrm du^2,\\
H&=-\kappa(x^2+x^4/4),\qquad
F=x\,\mathrm dx\wedge\mathrm du.
\end{aligned}
$$

Its two golden edges and transverse plane reduce to

$$
\ell_+=\mathrm du,\qquad
\ell_-=-\mathrm dv+\tfrac12H\mathrm du,
\qquad e^2=\mathrm dx,\quad e^3=\mathrm dy.
$$

Thus

$$
F=-x\ell_+\wedge e^2,\qquad
\star F=-x\ell_+\wedge e^3,
$$

and

$$
F_\vartheta=-x\ell_+\wedge(e^2\cos\vartheta+e^3\sin\vartheta).
\tag{11}
$$

Every member of the pointwise orbit has exactly the same stress,

$$
T^{\mathrm{EM}}=x^2\,\mathrm du\otimes\mathrm du.
$$

The original coupled solution has $T^{\mathrm{Dirac}}_{uu}=1+x^2/2$ in the source normalization. Its Einstein balance is

$$
R_{uu}
=-\tfrac12\Delta_\perp H
=\kappa(1+3x^2/2)
=\kappa(T^{\mathrm{Dirac}}_{uu}+T^{\mathrm{EM}}_{uu}).
\tag{12}
$$

Light occupies one null edge. The curvature profile is written into the opposite edge. The transverse Hessian of that profile supplies the curvature acting on passing motion. At the symmetry center $x=0$ the electromagnetic field vanishes, while the spinor stress sustains nonzero curvature.

**Light rides one edge and shapes the other.** The polarization turn of (11) leaves its electromagnetic contribution to that curvature balance unchanged.

## 6. Phase symmetry and physical continuation

The algebraic turn acts on the electromagnetic field at every point. Its admissibility as a transformation of physical solutions also requires the differential field equations.

In Maxwell form, write the electric current three-form as $J_e$ by the convention

$$
\mathrm dF=0,\qquad \mathrm d\star F=J_e.
$$

For a constant angle,

$$
\mathrm dF_\vartheta=\sin\vartheta\,J_e,
\qquad
\mathrm d\star F_\vartheta=\cos\vartheta\,J_e.
\tag{13}
$$

In a source-free region both expressions vanish; the constant phase turn is a symmetry of the local vacuum Maxwell equations and electromagnetic stress. Boundary conditions can select particular phases. With electric sources the transformation must respect their prescribed current and the absence of magnetic sources. For a variable angle, the two equations acquire the additional terms $\mathrm d\vartheta\wedge\star F_\vartheta$ and $-\mathrm d\vartheta\wedge F_\vartheta$, respectively.

In particular, the orbit in (11) establishes a family of equal electromagnetic stresses in the specified metric. The original current-coupled solution has $\mathrm d\star F\ne0$; arbitrary members of its algebraic orbit are therefore not asserted to solve the original sourced Maxwell and Dirac equations with the same matter.

The results are geometric and local. Equation (6) is a phase identity, not a law giving a field's rate of evolution in physical time. The geometry provides the possible return; the differential equations and data provide the physical motion.

## Reference and return

Euler's identity is familiar on a complex number. The electromagnetic prism gives it a six-component geometric representation in real spacetime. The standard Hodge-duality identity and the algebraic Rainich reconstruction are the established mathematical content; the contribution here is their explicit construction from the marked quarter-turn and golden coframe of [1], including the placement of the phase planes and the exact stress read of the coupled example.

The metric fixes the pairing. A single quarter-turn appears in three planes. Every common duality phase leaves the stress unchanged. The entire field orbit is recoverable from that stress.

**The field returns. The relation endures.**

### Formal lineage

Euler supplied the exponential phase; Maxwell the electromagnetic equations; Einstein the curvature balance; Rainich the reconstruction of electromagnetic stress; Hodge the metric-and-volume duality. Their historical addresses are preserved in the [Formal Reference Deck](https://eulershiddenl.ink/roster/): [5](https://eulershiddenl.ink/roster/#d5), [16](https://eulershiddenl.ink/roster/#d16), [26](https://eulershiddenl.ink/roster/#d26), [32](https://eulershiddenl.ink/roster/#d32), [52](https://eulershiddenl.ink/roster/#d52).

1. A. V. Coppa, [*The Geometry of Reference*](https://eulershiddenl.ink/geometry-of-reference/), 30 December 2026, §§2–4, especially equations (2–3), (6–10), and (11–13) in the numbered PDF edition.
2. A. V. Coppa, *Exact-Read Physical Field Theory*, Version 6, 8 December 2026, §9.3.1, p. 40. [doi:10.5281/zenodo.24992022](https://doi.org/10.5281/zenodo.24992022).
3. A. V. Coppa, [*The Minimum Formal Architecture*](https://eulershiddenl.ink/minimum-formal-architecture/), Kernel Reader Edition, 27 December 2026, §17, p. 21.
4. G. Y. Rainich, “Electrodynamics in the general relativity theory,” *Transactions of the American Mathematical Society* 27 (1925), 106–136. [Deck 32](https://eulershiddenl.ink/roster/#d32).
5. W. V. D. Hodge, *The Theory and Applications of Harmonic Integrals* (1941). [Deck 52](https://eulershiddenl.ink/roster/#d52).

### Executable companion

The companion `verify_euler_prism.py` checks 35 symbolic identities in exact arithmetic, including the marked root, golden null pairing, six-dimensional Hodge operator, duality invariants, full electromagnetic stress, observer rank-one read and polarization of the specified wave. With Python 3 and SymPy installed:

```sh
python verify_euler_prism.py Euler_Prism_Verification.json
```

The receipt records 35/35 passing checks, the SymPy version and the script's SHA-256. The proofs above establish the general pointwise claims; the finite symbolic suite supplements them. The inherited coupled solution is cited at its source rather than independently reverified in its entirety by this companion. No independent empirical measurements or new general sourced solutions are claimed.
