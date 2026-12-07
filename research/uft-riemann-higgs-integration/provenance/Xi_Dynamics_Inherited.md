# Ξ, phase, boost and the Riemann read

**Entry:** XI-DYN01 · companion derivation, revision 0.1  
**Reference:** XI-00 revision 0.2; the existing root, axial-carriage and theta-integral constructions.  
**Scope:** represented phase transport, boost transport, quotient reads and their composition. The published UFT edition retains its existing bytes.

The existing maps determine a continuous mechanical account: the root boost transports to the active plane of Ξ; phase rotation and reflection act on that same plane; the inherited Riemann kernel weights those phase transports. The scalar cosine read and its retained oriented component can then be written separately and checked together.

## 1. Fixed references and namespace

\[
Q=\begin{pmatrix}1&1\\1&0\end{pmatrix},\qquad
\Omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad C_1=-\Omega,
\]
\[
G=[Q,\Omega],\quad D=\Omega G=2Q-I,\quad
H=G/\sqrt5,\quad S=D/\sqrt5,
\]
\[
\Xi=G\otimes G+D\otimes D.
\]

Here \(\operatorname{vec}\) stacks columns. The ordinary action of this 4×4 matrix is

\[
\Xi\operatorname{vec}M
=\operatorname{vec}(GMG^{\mathsf T}+DMD^{\mathsf T}).
\]

Its active plane is \(W=\operatorname{vec}\operatorname{span}\{I,C_1\}\); its kernel is \(\operatorname{vec}\operatorname{Sym}_0(2,\mathbb R)\). The comparison-tensor interpretation on the traceless symmetric plane uses the previously specified partial contraction. These are the two existing index readings of Ξ.

| Symbol | Type and role |
|---|---|
| \(\Xi\) | Constant 4×4 comparison/CHSH matrix |
| \(\xi_{\rm std}(s)\) | \(\frac12s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s)\) |
| \(\Xi_R(t)\) | Scalar function \(\xi_{\rm std}(\frac12+it)\) |
| \(\Phi\) | Golden scalar in this companion; the Higgs doublet retains its separate type in UFT |
| \(r\) | Boost rapidity |
| \(\lambda\) | Logarithmic traversal coordinate in the theta integral |
| \(t\) | Spectral coordinate \(\operatorname{Im}s\) on the critical line |
| \(T=2\log\Phi\) | Axial-carriage period in the existing coordinate \(\Lambda\) |

The earlier Metric Mirror Symmetry and Mirror Recognition sources use \(\xi_{\rm std}\). R7's displayed completed function uses twice this normalization; its corresponding scalar reads are doubled. The reflection and zero sets retain their existing normalization-independent identities.

## 2. Rotation, reflection and boost on one active plane

Define

\[
P=\frac{\Xi^2}{100},\qquad
\mathsf C=\frac\Xi{10},\qquad
\mathsf J=I_2\otimes C_1,\qquad
\mathsf J_W=\mathsf JP,\qquad
\mathsf B=\mathsf J\mathsf C.
\]

The established spectrum gives \(P^2=P\), \(\mathsf C^2=P\). Left multiplication by \(C_1\) gives \(\mathsf J^2=-I_4\). Since both \(G\) and \(D\) anticommute with \(C_1\),

\[
\mathsf C\mathsf J=-\mathsf J\mathsf C,\qquad
\mathsf J_W^2=-P,\qquad \mathsf B^2=P.
\tag{D.1}
\]

In coefficient coordinates \(M=uI+vC_1\) on \(W\), these operators are simply

\[
\mathsf C\;\widehat=\;\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
\mathsf J_W\;\widehat=\;\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
\mathsf B\;\widehat=\;\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]

Thus reflection reverses phase rotation, and their product is a boost generator. The commutators close:

\[
[\mathsf C,\mathsf J_W]=-2\mathsf B,\quad
[\mathsf B,\mathsf C]=2\mathsf J_W,\quad
[\mathsf J_W,\mathsf B]=-2\mathsf C.
\tag{D.2}
\]

These are represented \(\mathfrak{sl}_2(\mathbb R)\) relations on \(W\). The restrictions of the two continuous flows are

\[
\mathsf U_\theta=\cos\theta\,P+\sin\theta\,\mathsf J_W,
\qquad
\mathsf L_r=\cosh r\,P+\sinh r\,\mathsf B.
\tag{D.3}
\]

They obey the respective addition laws. Their identities on \(W\) are \(P\); adding \(I_4-P\) extends each flow by the identity on the kernel. In particular,

\[
\mathsf C\mathsf U_\theta=\mathsf U_{-\theta}\mathsf C,
\qquad
\mathsf L_r^{\mathsf T}\Xi\mathsf L_r=\Xi.
\tag{D.4}
\]

For \(M=uI+vC_1\), the active quadratic form is \(20(u^2-v^2)\). Rotation preserves \(u^2+v^2\); boost preserves \(u^2-v^2\). Each flow therefore has its own invariant and appointed role.

### The existing root boost is already this boost in the retained frame

Retain XI-00's embedding

\[
E(x,y)=\frac{x+2y}{2\sqrt{10}}I-\frac{x}{2\sqrt2}C_1.
\]

With \(E\) also denoting its 4×2 column-vector matrix, direct multiplication gives

\[
E^{\mathsf T}\Xi E=G,\qquad ES=-\mathsf BE.
\]

Consequently, for every real \(r\),

\[
\boxed{E e^{rS}=\mathsf L_{-r}E.}
\tag{D.5}
\]

The minus sign belongs to this chosen embedding. Replacing \(E\) by another admitted frame transports its intertwiner accordingly. This identifies the continuous root boost and the active-plane boost through the already retained frame datum.

The root step itself has an equally explicit factorization. For
\(\eta=\log\Phi\), define

\[
\mathsf T_Q=\frac12(P-\sqrt5\,\mathsf B).
\]

Since \(Q=S e^{\eta S}\),

\[
E Q=\mathsf T_Q E,\qquad
\mathsf T_Q=-\mathsf B\mathsf L_{-\eta},\qquad
\mathsf T_Q^{\mathsf T}\Xi\mathsf T_Q=-\Xi,\qquad
\mathsf T_Q^2=\mathsf L_{-2\eta}.
\tag{D.5a}
\]

One recurrence step therefore combines a boost with a sign reversal of the
metric form; two recurrence steps are a pure boost. This is the active-plane
representation of the already established alternating causal type of root
iterates.

## 3. The golden step and the 3–4–5 phase address

Put \(\eta=\log\Phi\). The root identities imply

\[
\cosh\eta=\frac{\sqrt5}{2},\qquad
\sinh\eta=\frac12,\qquad
e^{\eta S}=\frac{Q+2I}{\sqrt5},\qquad e^{2\eta S}=Q^2.
\tag{D.6}
\]

Equation (D.5) therefore also fixes the active-plane representation of the golden carriage. In the existing rectified chart,

\[
\Lambda(e^{\eta S}z)=\Lambda(z)+T,\qquad T=2\eta.
\]

The four metric representatives from XI-00 include

\[
G'=ZGZ=\frac{3G-4D}{5},\qquad Z=\operatorname{diag}(1,-1).
\]

The same \(C_1\)-phase action supplies an exact address for this finite-orbit angle:

\[
U_{1/2}=\frac{2I+C_1}{\sqrt5},\qquad
U_{1/2}^2=\frac{3I+4C_1}{5}=:U_*,\qquad
U_*G=G'.
\tag{D.7}
\]

Indeed \(C_1G=-D\), so the last equality follows immediately. Writing \(U_{1/2}=e^{\beta C_1}\) with \(0<\beta<\pi/2\),

\[
\tan\beta=\frac12=\sinh\eta,\quad
\cos\beta=\operatorname{sech}\eta,\quad
\sin\beta=\tanh\eta;
\qquad \cos2\beta=\frac35,\quad\sin2\beta=\frac45.
\tag{D.8}
\]

This adds a derived phase address to the previously unassigned 3/5 angle. Its physical interpretation remains under the existing adapter obligations. The four representatives remain four points on the circle.

## 4. Phase evolution, retained increments and cell address

Retain the phase transport already present in Metric Mirror Symmetry:

\[
\rho_t(\lambda)=e^{t\lambda C_1/2}
=I\cos\frac{t\lambda}{2}+C_1\sin\frac{t\lambda}{2}.
\]

It obeys

\[
\partial_\lambda\rho_t=\frac t2C_1\rho_t,\quad
\rho_t(\lambda+\mu)=\rho_t(\lambda)\rho_t(\mu),\quad
\rho_t(\lambda)^{\mathsf T}\rho_t(\lambda)=I.
\tag{D.9}
\]

Its increment \(\mathcal D_t=\rho_t-I\) consequently has the inherited composition law

\[
\mathcal D_t(\lambda+\mu)
=\mathcal D_t(\lambda)+\mathcal D_t(\mu)
+\mathcal D_t(\lambda)\mathcal D_t(\mu).
\tag{D.10}
\]

The cross term records the composition of successive increments. It is fixed by the group law.

Now define the spectral projectors supplied by Ξ:

\[
P_{\rm e}=\tfrac12(P+\mathsf C),\qquad
P_{\rm o}=\tfrac12(P-\mathsf C).
\]

They separate the read and oriented component:

\[
\boxed{
P_{\rm e}\operatorname{vec}\rho_t(\lambda)
=\cos(t\lambda/2)\operatorname{vec}I,\qquad
P_{\rm o}\operatorname{vec}\rho_t(\lambda)
=\sin(t\lambda/2)\operatorname{vec}C_1.}
\tag{D.11}
\]

Traversal reversal is exactly

\[
\operatorname{vec}\rho_t(-\lambda)
=\mathsf C\operatorname{vec}\rho_t(\lambda).
\]

For \(\lambda=kT+v\), \(0\le v<T\), \(k\in\mathbb Z_{\ge0}\),

\[
\rho_t(v+kT)=U_t(v)\mathcal H_t^k,\quad
U_t(v)=e^{tvC_1/2},\quad \mathcal H_t=e^{tTC_1/2}.
\tag{D.12}
\]

The cell index and local phase are separately available data. A phase recurrence leaves its occurrence address available to the existing record construction.

## 5. The inherited Riemann kernel and its oriented lift

With \(\psi(x)=\sum_{n\ge1}e^{-\pi n^2x}\), the established cosine representation is

\[
\Xi_R(t)=4\int_1^\infty
\frac d{dx}\bigl(x^{3/2}\psi'(x)\bigr)x^{-1/4}
\cos\left(\frac t2\log x\right)dx.
\]

Changing variables \(\lambda=\log x\) gives

\[
K_\xi(\lambda)=4e^{-\lambda/4}\frac d{d\lambda}
\left(e^{3\lambda/2}\psi'(e^\lambda)\right)
=\sum_{n\ge1}\left(4\pi^2n^4e^{9\lambda/4}
-6\pi n^2e^{5\lambda/4}\right)e^{-\pi n^2e^\lambda},
\]
\[
\Xi_R(t)=\int_0^\infty K_\xi(\lambda)\cos(t\lambda/2)\,d\lambda.
\tag{D.13}
\]

The theta kernel supplies the weights. Each summand is positive for \(\lambda\ge0\), because it factors as

\[
2\pi n^2 e^{5\lambda/4}(2\pi n^2e^\lambda-3)e^{-\pi n^2e^\lambda}>0.
\]

The series and all its polynomially weighted integrals converge. On bounded spectral intervals, the superexponential decay also permits differentiation under the integral and cellwise summation.

Retain the whole phase transport under the same integral:

\[
\boxed{\mathcal Z(t):=\int_0^\infty K_\xi(\lambda)\rho_t(\lambda)\,d\lambda
=A(t)I+B(t)C_1,}
\tag{D.14}
\]
\[
A(t)=\Xi_R(t),\qquad
B(t)=\int_0^\infty K_\xi(\lambda)\sin(t\lambda/2)\,d\lambda.
\]

This oriented lift is defined here from the existing kernel and phase transport. By linearity,

\[
P_{\rm e}\operatorname{vec}\mathcal Z=A(t)\operatorname{vec}I,\quad
P_{\rm o}\operatorname{vec}\mathcal Z=B(t)\operatorname{vec}C_1,\quad
\mathsf C\operatorname{vec}\mathcal Z(t)=\operatorname{vec}\mathcal Z(-t).
\tag{D.15}
\]

Thus \(A\) is even and \(B\) is odd, and

\[
\tfrac12\operatorname{tr}\mathcal Z(t)=\Xi_R(t),\qquad
\det\mathcal Z(t)=A(t)^2+B(t)^2.
\tag{D.16}
\]

At a real zero \(t_0\) of the scalar read,

\[
\mathcal Z(t_0)=B(t_0)C_1.
\tag{D.17}
\]

The full integral vanishes there exactly when its sine component also vanishes. The numerical witness below retains a nonzero sine component at the first critical zero. This statement concerns the specified scalar read and its newly defined oriented lift.

There is also an exact ensemble reading. Since \(A(0)>0\),

\[
d\mu(\lambda)=\frac{K_\xi(\lambda)}{A(0)}d\lambda
\]

is a probability measure on the logarithmic half-line. The normalized lift \(\mathcal Z(t)/A(0)\) is its characteristic function in the real representation \(i\mapsto C_1\), at frequency \(t/2\). The scalar read is its expected cosine. The statistical weight has a named source: the inherited theta kernel.

### Retention across a single read and across the complete family

A single scalar read \(A(t)\) omits \(B(t)\). Across the entire family, the half-line support and cosine inversion recover the kernel:

\[
K_\xi(\lambda)=\frac1\pi\int_0^\infty A(t)\cos(t\lambda/2)\,dt.
\tag{D.18}
\]

Hence the full scalar family together with its stated support determines the oriented component. This distinguishes information omitted at one reading from information recoverable across the family.

The differential response is equally explicit:

\[
A^{(2m)}(0)=\frac{(-1)^m}{2^{2m}}\int_0^\infty \lambda^{2m}K_\xi(\lambda)\,d\lambda,
\]
\[
B^{(2m+1)}(0)=\frac{(-1)^m}{2^{2m+1}}\int_0^\infty \lambda^{2m+1}K_\xi(\lambda)\,d\lambda.
\tag{D.19}
\]

Finally, (D.12) carries the whole lift cellwise:

\[
\mathcal Z(t)=\sum_{k\ge0}\int_0^T
K_\xi(v+kT)U_t(v)\mathcal H_t^k\,dv.
\tag{D.20}
\]

Each factor now has a fixed address: kernel weight, local phase, cell transport and cell index.

## 6. The centered zeta mirror is the inherited mirror in Ξ coordinates

For \(M=aI+bC_1\), direct multiplication also gives

\[
\mathsf C\operatorname{vec}M
=\operatorname{vec}(HMH)=\operatorname{vec}(SMS)
=\operatorname{vec}(aI-bC_1).
\tag{D.21}
\]

This identifies Ξ's conjugation with the earlier mirror action. With the existing centered embedding

\[
\tau(s)=\operatorname{vec}\bigl((\operatorname{Re}s-\tfrac12)I+
(\operatorname{Im}s)C_1\bigr),
\]

the critical-line reflection remains

\[
\tau(1-\bar s)=-\mathsf C\tau(s).
\tag{D.22}
\]

Its fixed line is the negative eigenline of Ξ. Here \(\tau\) addresses the input coordinate; \(\mathcal Z\) addresses the weighted output. Their types remain explicit.

## 7. Owners and continuation addresses

| Item | Owning structure | Status |
|---|---|---|
| Reflection and two spectral projectors | Ξ on its active plane | EXACT, XI-00 and D.1/D.11 |
| Phase generator and its rate \(t/2\) | Existing \(C_1\)-phase representation | CARRIED; composition with Ξ EXACT |
| Active boost and root intertwiner | \(\mathsf B=\mathsf J\mathsf C\), retained \(E\) | EXACT, D.5 |
| Golden period \(T\) | Existing root carriage and rectified \(\Lambda\) | CARRIED, D.6/D.12 |
| 3/5 orbit-angle phase address | Existing \(C_1\) action and the root identities | EXACT, D.7/D.8 |
| Theta weights and completed function | Riemann theta–Mellin representation | EXTERNAL/CARRIED, D.13 |
| Oriented weighted lift | Integration of the carried phase against those weights | DEFINED here; identities EXACT |
| Direction of forward evolution | Existing input T0 and retained frame data | DECLARED, preserved |
| Physical clock calibration and instrument realization | Their corresponding dynamical/instrument adapters | Existing construction obligations |
| Root spectrum or overlap weights to the theta/zero data | UFT R-04 / XI-01 | APERTURE, retained |

The finite algebra supplies the group actions and their intertwiners. The existing analytic representation supplies the kernel. Their composition supplies the reader mechanics derived above. This companion records those results without assigning a new physical source law.

## 8. Replay receipt

The delivered checker passes **24 symbolic checks**, rejects **6 operation mutations**, and records four independent numerical comparisons between the cosine integral and the completed zeta function. A cell-sum probe and a second-moment/second-derivative probe also pass. The exact integral identities follow from the derivations and carried analytic representation; the quadratures are numerical witnesses.

At the first computed critical zero,

\[
t_1\simeq14.134725141734693790457251983562,
\qquad A(t_1)\simeq0,
\qquad B(t_1)\simeq0.145289649103665019547769104026.
\]

The numerical settings and errors appear in the receipt: 45-digit mpmath arithmetic, eight theta terms, logarithmic integration cutoff 5. This is a numerical witness rather than an interval-certified zero calculation.

## Sources and retained provenance

1. XI-00 revision 0.2, especially XI-A01–A07. The prior ledger/checker/receipt are retained in the companion bookkeeping packet.
2. *Metric Mirror Symmetry: Riemann's i Machine*, saved TeX source, axial rectification and “Riemann's i Machine” sections. Saved reference: `libfile_a638613c248c81919d15d9186522cd29`.
3. *Mirror Recognition, Final Form v1.0*, saved TeX source, lines 2528–2575 and 2940–3144, version 0. Saved reference: `libfile_fde3_f-3c948fd6fed48191a3ffa551c7c9fddb_025d7c8b39008191b27ea8d29729c11a`.
4. *Eternity · Time · Mirror · Zeta*, saved nine-page paper, golden carriage, escapement, lifted address and centered reflection. Saved reference: `libfile_fde3_f-4b1d5173b1208191a736dd3c216bb1df_025d7c8b39008191b27ea8d29729c11a`.
5. Bernhard Riemann (1859), *On the Number of Prime Numbers less than a Given Quantity*, trans. David R. Wilkins, printed p. 3: [original cosine integral](https://web.williams.edu/Mathematics/sjmiller/public_html/372Fa13/addcomments/RiemannPaper_1859_EZeta.pdf). [Manuscript provenance](https://www.claymath.org/collections/riemanns-1859-manuscript/).
6. NIST DLMF §25.4, equations 25.4.3–25.4.4: [completed-function normalization and reflection](https://dlmf.nist.gov/25.4).

Returned source extracts, the checker, its generated receipt and a content manifest accompany this note. Source extracts are labeled as extracted text; the published R7 source hash remains `5b7ea40a61a2107e1f14a3c07f812da9a7898021756ccf9a6fba7b061fbbc209`.
