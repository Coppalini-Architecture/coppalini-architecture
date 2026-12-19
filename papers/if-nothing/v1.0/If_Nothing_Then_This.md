# If nothing then this

**Empty mirror, silent phase, directed return**

**Anthony Vito Coppa**  
Coppalini Architecture  
19 December 2026

**Result. Recoverable continuation through a zero read.** Two distinct constant configurations have the same zero difference read. A retained anchor recovers the configuration. A two-dimensional amplitude carrier retains their separate labels; its balanced pure states form a phase circle fixed by an anti-linear mirror. An explicit coordinate change carries that circle into the retained root null circle and then into the line $\operatorname{Re}s=\tfrac12$. The source escapement returns its phase while advancing its recoverable axial address. On the oriented return circle, the Mellin-weighted positive winding current has period $\zeta(s)$ for $\operatorname{Re}s>1$. Theta reciprocity supplies its analytic continuation and the real, even completed read $\Xi(t)$.

The construction specifies each carrier, reader, and transport. The word *empty* first describes a configuration; *zero* describes a read; *silence* names the balanced read with its phase retained. The definitions below fix these uses. The source root, counted return, and recovery identities enter with their existing conditions. New maps are proved where introduced.

## The conditional entry

A candidate comparison has a declared carrier, reference, reader, and admissible transport. Typing precedes admission. A successful transition retains its input reference and its output receipt. If the comparison cannot be admitted, no state transition is carried; the refusal has its own record.

The present construction begins by declaring a finite connected comparison graph $\mathcal G=(V,E)$ with at least two vertices and a reference vertex $v_*$. Choose an orientation for each edge. These data specify where a comparison can be read. Set emptiness is written $\emptyset_{\rm set}$; a failed transition is represented separately in the executable record.

For a configuration $f:V\to\{0,1\}$, define the difference reader and complement mirror by 

$$
(df)(u\to v)=f(v)-f(u),\qquad
 (Cf)(v)=1-f(v).
 \tag{1.1}
$$

 The empty and full configurations are $\mathsf N=0_V$ and $\mathsf A=1_V$. The full configuration occupies every vertex of the declared scope $V$. Direct substitution gives 

$$
C^2=\mathrm{id},\qquad C\mathsf N=\mathsf A,\qquad
 C\mathsf A=\mathsf N,\qquad
 d(Cf)=-df,\qquad d\mathsf N=d\mathsf A=0.
 \tag{1.2}
$$

 Thus the two endpoint configurations are distinct and equally empty of internal difference. The mirror exchanges them while reversing every signed difference.

**Theorem (Recovery from differences and one retained reference).** On a connected graph, the map 

$$
W(f)=(df,f(v_*))
 \tag{1.3}
$$

 is injective. Its inverse on its image is 

$$
f(v)=f(v_*)+\sum_{e\in\gamma_{v_*v}}\epsilon_e\,(df)(e),
 \tag{1.4}
$$

 where $\gamma_{v_*v}$ is any path from $v_*$ to $v$ and $\epsilon_e$ records agreement with the chosen edge orientation.

**Proof.** The sum telescopes to $f(v)-f(v_*)$. Every closed path has zero sum for an exact difference $df$, so the reconstruction is independent of the path. If two configurations have the same $df$, their difference is constant along each edge and hence on the connected graph. The shared anchor makes that constant zero.

For externally supplied edge data $\omega$, the image condition is zero sum around every cycle, together with reconstructed values in $\{0,1\}$. The inverse is asserted on that image. If the graph has multiple connected components, one anchor per component is required.

This is the graph form of retained-reference recovery. The source’s complete eight-address comparison reader satisfies the same potential relation $d_{jk}=s_k-s_j$ and its triangle constraints; its signed record and agreement scalar recover a normalized state exactly \[1, Sections 7–8\]. Here the anchor restores the constant mode discarded by $d$.

## The silent phase

Retain the endpoint labels as two nonzero orthonormal vectors $|+\rangle$ and $|-\rangle$ in $\mathcal H=\mathbb C^2$. They label $\mathsf N$ and $\mathsf A$ respectively. This introduces an amplitude carrier for the retained alternatives. Its signed reader is 

$$
\chi=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
 Y=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 P_-=\frac{I-\chi}{2}.
 \tag{2.1}
$$

 The graph reader $d$ acts on configurations. The reader $\chi$ acts on their amplitude labels and assigns the endpoint signs $+1$ and $-1$.

**Theorem (Balanced pure phase).** For a normalized pure state $u=(a,b)^{\mathsf T}$, the condition $u^\dagger\chi u=0$ is equivalent, up to a common phase, to 

$$
u_\vartheta=\frac1{\sqrt2}\binom{1}{e^{i\vartheta}},\qquad
 \vartheta\in\mathbb R/2\pi\mathbb Z.
 \tag{2.2}
$$

 With $K$ denoting componentwise complex conjugation, 

$$
YK u_\vartheta=e^{-i\vartheta}u_\vartheta.
 \tag{2.3}
$$

 Every balanced projective ray is therefore fixed by the anti-linear mirror $YK$.

**Proof.** Normalization and zero signed read give $|a|^2+|b|^2=1$ and $|a|^2-|b|^2=0$. Hence both moduli are $1/\sqrt2$. Removing the common phase yields equation (2.2). Conjugating and exchanging its two entries proves equation (2.3). Conversely, a projective fixed point of $YK$ has $|a|=|b|$.

**Definition (Silence at the balanced reader).** Silence is the condition $u^\dagger\chi u=0$ with the pure state and its relative phase retained. It is a zero signed read on the declared amplitude carrier.

The retained density matrix and two transverse reads are 

$$
\rho_\vartheta=\frac12
 \begin{pmatrix}1&e^{-i\vartheta}\\e^{i\vartheta}&1\end{pmatrix},\qquad
 \operatorname{tr}(\rho_\vartheta Y)=\cos\vartheta,\qquad
 \operatorname{tr}(\rho_\vartheta\sigma_2)=\sin\vartheta,
 \tag{2.4}
$$

 where $\sigma_2=\left(\begin{smallmatrix}0&-i\\i&0\end{smallmatrix}\right)$. The mixed state $I/2$ also has zero $\chi$ read and has both transverse reads zero. Purity is the condition that retains a definite relative phase in this construction.

Relative-phase motion is specified by 

$$
u_\vartheta=e^{i\vartheta P_-}u_0,\qquad
 \frac{du_\vartheta}{d\vartheta}=iP_-u_\vartheta,\qquad
 u_{\vartheta+2\pi}=u_\vartheta.
 \tag{2.5}
$$

 It preserves normalization and the balanced read. The unitary exchange $Y$ fixes only the rays at $\vartheta=0,\pi$; complex conjugation in equation (2.3) is load-bearing.

## Ordered exchange and the retained root

The ordered product of the signed reader and exchange is 

$$
\Omega=\chi Y=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
 \{\chi,Y\}=0,\qquad \Omega^2=-I,\qquad\Omega^4=I.
 \tag{3.1}
$$

 On a real two-coordinate carrier, the identification $(x,y)\mapsto x+iy$ makes $-\Omega$ multiplication by $i$. Thus $e^{-\theta\Omega}$ has complex read $e^{i\theta}$. Equation (2.5) specifies the amplitude-phase flow; equation (3.1) specifies the ordered exchange and real rotation representation.

Retain the marked root of R1: 

$$
Q=\begin{pmatrix}1&1\\1&0\end{pmatrix},\qquad
 G=[Q,\Omega]=\begin{pmatrix}-2&1\\1&2\end{pmatrix},\qquad
 H=\frac G{\sqrt5},\qquad S=\frac{2Q-I}{\sqrt5}=\Omega H.
 \tag{3.2}
$$

 Its existing algebra gives 

$$
Q^2=Q+I,\qquad G^2=5I,\qquad H^2=S^2=I,\qquad
 S^{\mathsf T}GS=-G.
 \tag{3.3}
$$

 The marked integer class, ordered signs, and retained normalization are the premises selecting this root \[2, R1\]. Its golden scalar boundaries are 

$$
\varphi=\frac{1+\sqrt5}{2},\qquad
 \psi=\frac{1-\sqrt5}{2},\qquad
 \varphi+\psi=1,\quad\varphi\psi=-1,\quad\varphi-\psi=\sqrt5.
 \tag{3.4}
$$

**Proposition (The balanced reader in root coordinates).** Put $a=2+\sqrt5$ and 

$$
O_b=\frac1{\sqrt{1+a^2}}
 \begin{pmatrix}1&-a\\a&1\end{pmatrix},\qquad B=-S.
 \tag{3.5}
$$

 Then 

$$
O_b^{\mathsf T}O_b=I,\quad\det O_b=1,\quad
 O_b^{\mathsf T}HO_b=\chi,\quad
 O_b^{\mathsf T}BO_b=Y,\quad HB=\Omega.
 \tag{3.6}
$$

 Consequently, $v=O_bu$ transports the balanced read to $v^\dagger Gv=0$. The transported anti-linear mirror is $BK=-SK$; it has the same projective action as $SK$.

**Proof.** The columns in equation (3.5) are oriented orthonormal eigenvectors of $H$ with eigenvalues $+1$ and $-1$. Substitution gives the stated matrices. Since $O_b$ is real, it commutes with componentwise conjugation. Multiplication by $-1$ leaves a projective ray unchanged.

In the chart $v_z=(z,1)^{\mathsf T}$, $z=x+iy$, the read becomes 

$$
v_z^\dagger Gv_z
 =-2|z|^2+2\operatorname{Re}z+2
 =\frac52-2\left|z-\frac12\right|^2.
 \tag{3.7}
$$

 The balanced rays therefore form the circle 

$$
\mathcal C_G=\left\{z:\left|z-\frac12\right|^2=\frac54\right\}.
 \tag{3.8}
$$

 The projective anti-linear map is 

$$
\mathcal R_S(z)=\frac{\bar z+2}{2\bar z-1},\qquad
 \mathcal R_S(z)=z\ \Longleftrightarrow\ z\in\mathcal C_G.
 \tag{3.9}
$$

 The fixed-point equation is $2|z|^2-z-\bar z-2=0$, which is exactly equation (3.8). Its real endpoints are $\psi,\varphi$ and it contains $\pm i$. The two open semicircles are separated by the real endpoints.

## The exact mirror chart

The source axial chart is 

$$
\xi_{\rm ax}(z)=\frac{\varphi-z}{z-\psi},\qquad
 \lambda_{\rm ax}(z)=\log\frac{\varphi}{|\xi_{\rm ax}(z)|}.
 \tag{4.1}
$$

 The projective chart extends to the sphere; $\lambda_{\rm ax}$ is finite at its points satisfying $z\ne\psi$ and $z\ne\varphi$. The source flow is read on the upper half-plane. The source writes its real axial coordinate as $\Lambda$ \[1, Section 4\]. The subscript here distinguishes that coordinate from the completed analytic function used below.

Define the normalized reciprocal chart and spectral coordinate by 

$$
w(z)=\frac{\varphi}{\xi_{\rm ax}(z)}
 =\varphi\frac{z-\psi}{\varphi-z},\qquad
 s_{\rm geom}(z)=\frac12+w(z).
 \tag{4.2}
$$

 These are projective maps; their pole is retained as a projective address.

**Theorem (Transport of the mirror fixed locus).** The map in equation (4.2) satisfies 

$$
\begin{aligned}
 w(\psi)&=0,&w(\varphi)&=\infty,&w(i)&=i,&w(-i)&=-i,\\
 w\bigl(\mathcal R_S(z)\bigr)&=-\overline{w(z)},&&&
 s_{\rm geom}\bigl(\mathcal R_S(z)\bigr)&=1-\overline{s_{\rm geom}(z)}.
 \end{aligned}
 \tag{4.3}
$$

 It carries $\mathcal C_G$ to the projective completion of $\operatorname{Re}s=\tfrac12$. Its upper semicircle maps to $\tfrac12+i\mathbb R_{>0}$, and its lower semicircle to $\tfrac12+i\mathbb R_{<0}$.

**Proof.** Substitution gives the four marked images. Combining the two fractions in $w(\mathcal R_S(z))$ and using $\varphi+\psi=1$, $\varphi\psi=-1$ gives $-\overline{w(z)}$. Its fixed set is the imaginary projective line. The fractional-linear representative of $w$ has determinant $\varphi\sqrt5>0$, so it preserves the upper and lower half-planes. The sign of the imaginary part determines each branch.

For the balanced amplitude state, the complete coordinate map is particularly simple: 

$$
z_\vartheta=\frac{1-ae^{i\vartheta}}{a+e^{i\vartheta}},\qquad
 w(z_\vartheta)=\frac{1-e^{i\vartheta}}{1+e^{i\vartheta}}
 =-i\tan\frac\vartheta2,
 \tag{4.4}
$$

 with the pole at $\vartheta=\pi$ interpreted projectively. Thus 

$$
s_{\rm geom}(z_\vartheta)=\frac12-i\tan\frac\vartheta2.
 \tag{4.5}
$$

 This gives an explicit composition from balanced phase to root circle to vertical mirror line. The chart is fixed by the marked source references; its construction makes no assertion about the values of an analytic function on that line.

## Phase return with retained advance

Retain the axial flow and its source step: 

$$
L_\tau=e^{\tau S},\qquad
 L_\tau^{\mathsf T}GL_\tau=G,\qquad
 HL_\tau H=L_{-\tau},\qquad
 L_{\rm ax}=L_{\log\varphi}=\frac{Q+2I}{\sqrt5}.
 \tag{5.1}
$$

 The normalized reciprocal coordinate obeys 

$$
w(L_\tau z)=e^{2\tau}w(z),\qquad
 \lambda_{\rm ax}(L_\tau z)=\lambda_{\rm ax}(z)+2\tau.
 \tag{5.2}
$$

 One proof uses the eigenlines $(\varphi,1)^{\mathsf T}$ and $(\psi,1)^{\mathsf T}$ of $S$, with eigenvalues $+1$ and $-1$. Their projective coefficient ratio scales by $e^{2\tau}$; $w$ is the same ratio with its source normalization.

Write 

$$
T=2\log\varphi,\qquad
 \ell=\lambda_{\rm ax},\qquad
 \theta=\frac{2\pi\ell}{T}\pmod{2\pi},\qquad
 W_{\rm ret}=e^{i\theta}.
 \tag{5.3}
$$

 The real coordinate $\ell$ is a cover of this return circle. Its increment $T$ returns $W_{\rm ret}$ exactly. The balance angle $\vartheta$ in equation (2.2) and the return angle $\theta$ are related coordinates with distinct definitions.

On the upper root semicircle, $w=i e^\ell$. Therefore 

$$
s_{\rm geom}=\frac12+i e^\ell,\qquad
 s_{\rm geom}(L_{\rm ax}z)-\frac12
 =\varphi^2\left(s_{\rm geom}(z)-\frac12\right).
 \tag{5.4}
$$

 Phase return preserves the circle-valued read while the retained axial and spectral addresses advance.

For the source four-state escapement, 

$$
F(p,z)=
 \begin{cases}(p+1,z),&p=0,1,2,\\(0,L_{\rm ax}z),&p=3,
 \end{cases}
 \qquad F^4(p,z)=(p,L_{\rm ax}z).
 \tag{5.5}
$$

 At $z_0=i$, write $n=4c+p$, with $p\in\{0,1,2,3\}$ and $c\in\mathbb N$. Pull the $z$-readers back to $(p,z)$ through its second-coordinate projection. The retained state has 

$$
x_n=(p,L_{\rm ax}^{c}i),\qquad
 \ell(x_n)=cT,\qquad
 s_{\rm geom}(x_n)=\frac12+i\varphi^{2c},\qquad
 n=4\ell(x_n)/T+p.
 \tag{5.6}
$$

 This is the source’s exact inverse for the advancing occurrence, with the new spectral coordinate composed onto it \[1, Theorems 4 and 7\]. The local phase index $p$, the axial cycle $c$, and the source record remain recoverable.

## The directed return current

Give the return circle the orientation of increasing $\theta$ and its normalized one-form 

$$
\alpha=\frac{d\theta}{2\pi}=\frac{d\ell}{T},\qquad
 \int_{S^1}\alpha=1.
 \tag{6.1}
$$

 Its positive winding modes are $u_n(\theta)=e^{in\theta}$ for $n\ge1$. Their winding currents are 

$$
j_n=\frac1{2\pi i}u_n^{-1}du_n=n\alpha,\qquad
 \int_{S^1}j_n=n.
 \tag{6.2}
$$

 Here *current* denotes the explicitly defined complex-valued one-form on the phase circle. Its direction is carried by the oriented form and the choice of positive winding.

**Definition (Mellin-weighted return current).** For $s\in\mathbb C$ with $\sigma=\operatorname{Re}s>1$, set 

$$
\mathcal J_s=\sum_{n=1}^{\infty} n^{-s-1}j_n.
 \tag{6.3}
$$

 The positive winding spectrum has multiplicity one. The factor $n^{-s-1}$ weights a current whose period is $n$.

**Theorem (Zeta as the period of directed return).** The series in equation (6.3) converges absolutely as a smooth constant-coefficient one-form and satisfies 

$$
\boxed{\mathcal J_s=\zeta(s)\alpha,\qquad
 \int_{S^1}\mathcal J_s=\zeta(s),\qquad\operatorname{Re}s>1.}
 \tag{6.4}
$$

 If the coefficient norm is normalized by $\|\alpha\|=1$, its tail obeys 

$$
\left\|\mathcal J_s-\sum_{n=1}^{N}n^{-s-1}j_n\right\|
 \le\sum_{n>N}n^{-\sigma}
 \le\frac{N^{1-\sigma}}{\sigma-1}.
 \tag{6.5}
$$

**Proof.** Each summand is $n^{-s}\alpha$. Absolute convergence follows from $\sum n^{-\sigma}<\infty$. Integration is continuous in this norm and gives the defining Dirichlet series for $\zeta(s)$ \[3\]. The integral comparison for the decreasing function $x^{-\sigma}$ gives the tail bound. All coefficient derivatives with respect to $\theta$ vanish, so the same convergence holds in every fixed smooth coefficient norm.

The orientation reversal $r(\theta)=-\theta$ gives $r^*\mathcal J_s=-\mathcal J_s$. Using both signed winding directions with the same coefficient $|n|^{-s-1}$ would cancel each pair. Equation (6.3) retains the chosen direction. Its scalar coefficient and its oriented form have separate roles.

### The spectral operator

In the normalized Hilbert space $L^2(S^1,d\theta/(2\pi))$, let $\mathcal H_+$ be the closed span of $e^{in\theta}$ for $n\ge1$. Define the self-adjoint operator $D_+$ by 

$$
D_+u_n=nu_n,\qquad
 \mathcal D(D_+)=\left\{\sum_{n\ge1}a_nu_n:\sum n^2|a_n|^2<\infty\right\}.
 \tag{6.6}
$$

 It is the restriction of $-i\partial_\theta$ to the positive modes. For $\operatorname{Re}s>1$, its complex spectral power is trace class and 

$$
\operatorname{Tr}(D_+^{-s})=\sum_{n\ge1}n^{-s}
 =\int_{S^1}\mathcal J_s=\zeta(s).
 \tag{6.7}
$$

 The carrier, positive-mode selection, unit spacing, multiplicity, and Mellin weight determine this analytic read. A different specified spectrum or weight yields its corresponding spectral series.

## Mirror continuation of the analytic read

Let the heat reader be 

$$
\Theta(u)=\sum_{n\in\mathbb Z}e^{-\pi n^2u},\qquad u>0.
 \tag{7.1}
$$

 Poisson summation for the Gaussian, equivalently the theta transformation \[4\], gives 

$$
\Theta(u)=u^{-1/2}\Theta(1/u).
 \tag{7.2}
$$

 This retains both directions in a quadratic spectral read. The zero mode is the constant term $1$. For $\operatorname{Re}s>1$, termwise Mellin integration yields 

$$
\Lambda_\zeta(s):=\pi^{-s/2}\Gamma(s/2)\zeta(s)
 =\frac12\int_0^\infty[\Theta(u)-1]u^{s/2-1}\,du.
 \tag{7.3}
$$

 The factor $1/2$ removes the equal multiplicity of $+n$ and $-n$ in the heat reader. Indeed each positive term has integral $\Gamma(s/2)(\pi n^2)^{-s/2}$.

**Theorem (Completed mirror read).** Define 

$$
I(s)=\int_1^\infty[\Theta(u)-1]
 \left(u^{s/2}+u^{(1-s)/2}\right)\frac{du}{u}.
 \tag{7.4}
$$

 Then $I$ is entire, $I(s)=I(1-s)$, and 

$$
\Lambda_\zeta(s)=\frac1{s(s-1)}+\frac12 I(s),\qquad
 \xi_{\rm R}(s)=\frac12s(s-1)\Lambda_\zeta(s)
 =\frac12+\frac14s(s-1)I(s).
 \tag{7.5}
$$

 The second formula defines an entire function with 

$$
\xi_{\rm R}(s)=\xi_{\rm R}(1-s),\qquad
 \xi_{\rm R}(\bar s)=\overline{\xi_{\rm R}(s)}.
 \tag{7.6}
$$

 Consequently, 

$$
\Xi(t):=\xi_{\rm R}\left(\frac12+it\right),\qquad
 \Xi(t)=\Xi(-t)\in\mathbb R\quad(t\in\mathbb R).
 \tag{7.7}
$$

**Proof.** Split equation (7.3) at $u=1$. On $(0,1)$, substitute equation (7.2) and then $u\mapsto1/u$ in its decaying part. The two elementary terms contribute 

$$
\frac12\left(\frac2{s-1}-\frac2s\right)=\frac1{s(s-1)}.
 \tag{7.8}
$$

 The remaining terms give $I(s)/2$. Exponential decay of $\Theta(u)-1$ dominates every power of $u$ and every power of $\log u$, uniformly for $s$ on compact sets. Differentiation under the integral proves that $I$ is entire. Exchanging $s$ and $1-s$ leaves its integrand unchanged. The kernel is real for real $u$, giving conjugation symmetry. Multiplication by $s(s-1)/2$ removes both displayed poles. On $s=1/2+it$, $1-s=\bar s$, so reflection and conjugation give reality and evenness.

These formulas agree with the standard completed zeta function and its functional equation \[5\]. They extend the analytic scalar obtained in equation (6.4). On $\operatorname{Re}s=\tfrac12$, the positive Dirichlet series in that equation is replaced by its analytic continuation; that series itself is not convergent there.

The geometric and analytic mirrors now have stated roles. The affine antiholomorphic reflection 

$$
\mathfrak m(s)=1-\bar s
 \tag{7.9}
$$

 fixes the whole vertical line. The analytic functional equation relates $s$ and $1-s$. On the fixed line that latter relation reverses $t$. Equation (4.3) supplies the actual coordinate adapter from the root mirror to $\mathfrak m$.

## The coupled reader and its retained address

At a fixed spectral parameter $s$, one full axial period gives 

$$
\int_{\ell_0}^{\ell_0+T}\mathcal J_s=\zeta(s).
 \tag{8.1}
$$

 For $\operatorname{Re}s\le1$, this equality refers to the analytically continued family $\zeta(s)d\ell/T$ wherever it is finite.

Following the changing geometric parameter is a separately specified read. On the upper root semicircle it is 

$$
\widetilde{\mathcal J}(\ell)
 =\zeta\left(\frac12+i e^\ell\right)\frac{d\ell}{T},\qquad
 \int_{\ell_0}^{\ell_0+T}\widetilde{\mathcal J}
 =\frac1T\int_{\ell_0}^{\ell_0+T}
 \zeta\left(\frac12+i e^\ell\right)d\ell.
 \tag{8.2}
$$

 The parameter varies through the integral. Its coefficient remains inside that integral.

For the source sampled orbit at completed cycles, choose the completed scalar reader 

$$
R_c=\Xi(\varphi^{2c}),\qquad
 \mathcal R_n=(p,c,R_c),\qquad n=4c+p.
 \tag{8.3}
$$

 The recorded pair $(p,c)$ recovers the occurrence regardless of whether two scalar reads agree. No inverse of $\Xi$ is required. Appending $\mathcal R_n$ retains the visit and the analytic value at its specified address.

**Proposition (Recoverability after adding the analytic read).** Suppose the source normal form is 

$$
\mathcal N_m(n,r)=(p,c,a,D),\qquad
 n=4c+p,\qquad r=am+D^{\mathsf T}m,
 \tag{8.4}
$$

 on its declared image \[1, Theorem 7\]. Then the extension 

$$
\widehat{\mathcal N}_m(n,r)=(p,c,a,D,\Xi(\varphi^{2c}))
 \tag{8.5}
$$

 has the same exact inverse for $(n,r)$.

**Proof.** Project to the first four coordinates and apply the retained inverse in equation (8.4). The additional read changes neither the domain nor those coordinates.

## Fixed words, dependencies, and executable scope

| Word                | Declared reference                                                      | Address             |
|:--------------------|:------------------------------------------------------------------------|:--------------------|
| empty configuration | $0_V$, with declared comparison scope $V$.                              | (1.1)–(1.2)         |
| full configuration  | $1_V$, exchanged with $0_V$ by $C$.                                     | (1.2)               |
| empty mirror read   | Zero internal difference at either uniform endpoint.                    | (1.2)               |
| reference           | The retained anchor or the source’s normalized comparison state.        | (1.3), (8.4)        |
| silence             | Zero signed read with a pure relative-phase state retained.             | (2.2)–(2.4)         |
| mirror              | A stated involution, with its carrier and linearity declared.           | (1.2), (2.3), (3.9) |
| return              | Equality of the specified phase read after its period.                  | (5.3), (5.5)        |
| advance             | Increase of the retained cover coordinate or occurrence.                | (5.2), (5.6)        |
| directed current    | The one-form $\mathcal J_s$ with oriented positive winding.             | (6.3)–(6.4)         |
| zeta                | The spectral trace and fixed-parameter period of that weighted current. | (6.4), (6.7)        |
| completed read      | The entire function $\xi_{\rm R}$ and real even restriction $\Xi$.      | (7.5)–(7.7)         |
| memory              | Retained phase/address and the signed record needed for recovery.       | (8.4)–(8.5)         |

The dependency order is explicit. A connected comparison scope supplies edge differences and anchored recovery. A complex pure-state lift supplies the balanced phase. The retained marked root supplies the $\sqrt5$ normalization. The source axial chart supplies the coordinate adapter and counted return. Positive winding with its stated Mellin weight supplies the zeta current. Gaussian reciprocity supplies the completed analytic reflection.

The source’s physical adapters remain attached to their own premises. In particular, R2 retains its prepared Dirac clock and measured normalization; R3 retains its specified Maxwell–Einstein representation and reduction; O-14 retains the general record-to-next-source question. This addition constructs the new reader maps on the retained carriers. Its one-form is the return current defined in Section 6.

The accompanying program enforces source-addressed records, declared statuses, explicit revisions, and hash-linked occurrence receipts. Its structural admission report records which metadata conditions passed. Written proofs establish the universal mathematical claims in this text. Exact symbolic checks cover the newly composed finite maps; finite graph cases and analytic evaluations are labeled according to their actual scope. The original source’s receipts are retained as source evidence and are not counted again.

## Sources and edition

1.  Anthony Vito Coppa. *Infinity One Zero Lift: The Normal Form of Projective Memory*. Working edition 0.1, 11 November 2026; current Library version 1, read in full on 19 December 2026. Sections 2–8 and Theorems 4, 6, and 7. The extracted-text read snapshot and its exact source identity accompany this edition.

2.  Anthony Vito Coppa. *AVC Persistent Orientation*, v0.2; R0–R6 profile supplied for this project, with locked receipts dated 13 December 2026. Root selection and preparation remain source-bound.

3.  NIST Digital Library of Mathematical Functions, [§25.2](https://dlmf.nist.gov/25.2), equation 25.2.1: Dirichlet series and analytic continuation of the Riemann zeta function.

4.  NIST Digital Library of Mathematical Functions, [equation 20.7.32](https://dlmf.nist.gov/20.7.E32): the theta transformation, specialized at zero argument and positive imaginary lattice parameter.

5.  NIST Digital Library of Mathematical Functions, [§25.4](https://dlmf.nist.gov/25.4), equations 25.4.3–25.4.4: completed zeta function and reflection.

**Edition.** 19 December 2026. Companion derivation to *If nothing then this*. Anthony Vito Coppa supplied the source architecture, initiating relation, and requested scope. Computational assistance supplied the displayed composition, proofs, checking, record implementation, and typesetting. The separately retained *Constitution of the Contact Record* governs the work record accompanying this edition.
