# Continuum Dynamics

## The unified reader

Version 0.5.5 — 4 December 2026

---

## 0. Statement, inputs, and typing

**Statement.** Einstein's hypothesis of 1907 (`EXTERNAL[Einstein 1907]`) is, in his words, that a uniformly accelerated frame and a homogeneous gravitational field are physically equivalent. Typed here, the two cannot be told apart by what they read, and in a plane with the reference form $G$ this is an exact relation among four facts. The orbit of one boost $e^{\lambda S}$ is a worldline of constant proper acceleration, called here its lift. The chart adapted to that boost is flat. The coframe of that chart differs from the inertial coframe by a boost that depends on position, and the boost lies in the group that keeps the reference, so the read (R) is the same from both. What the adapted coframe adds is a connection whose component along a worldline is the boost generator times the lift over $c$, which is the boost rate $a/c$, and whose curvature is zero. Clock rates follow exactly: the rate of an upper clock to a lower one equals the inverse ratio of their lifts, which is $1+a_1h/c^2$ in the lift $a_1$ of the lower clock and the proper separation $h$ of the two lines. The same ratio is the exponential of a potential difference over $c^2$, with potential $\varphi=c^2\ln(\xi/\xi_{\rm ref})$ whose gradient is the lift. Einstein's formula of 1907 is the first-order reading of this.

The same chart gives the energy and light-propagation relations of Einstein's 1911 paper as exact relations, and it is the lift, not the speed, that carries them. The deflection of light by the sun in that paper is a statement of a different kind (§2.7). Light sent toward larger $\xi$ pays the holding force of its energy and gets it back on the return, so a round trip returns exactly what left. Light sent to a mirror at smaller $\xi$ and back returns late on the sender's clock, by an amount that grows without bound as the mirror nears the horizon; sent to a mirror at larger $\xi$ it returns early. This is the echo of a flat chart. The delay of a pulse passing a mass, which Shapiro proposed in 1964, is sourced by curvature and is a separate statement (§2.4). The clock rate, the photon's local energy and the reference-clock advance rate of a null ray share one logarithmic gradient, the lift over $c^2$, and a transverse ray bends on a circle whose curvature is that gradient. A neutrino of conserved energy in the same chart accumulates its oscillation phase at the local clock rate: to first order in the squared masses, the phase difference between two mass states is the zero-lift value multiplied by the path mean of the clock-rate ratio.

Classical words enter only inside the statement of their author, marked `EXTERNAL`. Each has a typed counterpart that replaces it everywhere else (§0.4).

The read is
$$
g=\Pi^{\mathsf T}\widehat\eta\,\Pi,\qquad f=\chi\,\Pi^{\mathsf T}\widehat C\,\Pi,\qquad \widehat\eta=G\oplus I_2,\quad \widehat C=0\oplus C_1,\quad G=[Q,\Omega],\quad \chi\in\mathbb R^\times .
\tag{R}
$$
A coframe $\Pi$ is the frame one eye writes. The pair $(g,f)$ is what another eye reads from it. Two coframes give the same read exactly when they differ by an element of the group that keeps $(\widehat\eta,\widehat C)$ (§1.6).

### 0.1 Status marks

| Mark | Meaning |
|---|---|
| `EXACT` | Proved in this paper, with a receipt that replays. |
| `CHART` | True in the stated coordinates; the coordinates are part of the statement. |
| `DECLARED` | Put in by the paper; not forced by what precedes it. |
| `EXTERNAL[ref]` | A result of the named reference, used as stated there. |
| `CARRIED[paper, address; path]` | Closed elsewhere in the corpus and not done in this record. The mark gives the full name and version of the paper, the address inside it, and the library path where it is held. |
| `IF[cond]` | True under the stated condition only. |
| `APERTURE[new; searched: …]` | Not closed in any place searched. The mark names, by full paper name, every place searched. |
| `UNSEARCHED` | The corpus has not been searched for it. |

A library path is a path in the Coppalini Architecture library, the repository `Coppalini-Architecture/coppalini-architecture`. A paper held by the author and not shelved in the library has no path and is addressed by name, version and hash (§3.0). A hash is written in full, or is labelled a prefix with the full hash stated as held by the author.

### 0.2 Inputs

| # | Input | Status |
|---|---|---|
| I1 | The integer pair $Q=\begin{pmatrix}1&1\\1&0\end{pmatrix}$, $\Omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, with $C_1=-\Omega$, $G=[Q,\Omega]$ and $S=(2Q-I)/\sqrt5$ | `EXACT` |
| I2 | A Euclidean plane adjoined to the root plane: $\widehat\eta=G\oplus I_2$ of signature $(3,1)$, $\widehat C=0\oplus C_1$ | `DECLARED` |
| I3 | Units $c=1$ inside the plane and $\hbar=1$ in §2.6; $c$ and $\hbar$ are restored in the displayed relations, and each relation says which factor it carries | `DECLARED` |
| I4 | The relativity principle and the constancy of the speed of light (Einstein 1905) | `EXTERNAL[Einstein 1905]` |
| I5 | The complete physical equivalence of a uniformly accelerated frame and a frame at rest in a homogeneous gravitational field (Einstein 1907) | `EXTERNAL[Einstein 1907]` |

### 0.3 What is established

| # | Result | Address |
|---|---|---|
| E1 | The orbit of $e^{\lambda S}$ through a point at $G$-radius $r$ is a worldline of constant lift $c^2/r$, and $d\lambda/d\tau=a/c=c/r$ | `CD:E01a`–`g` |
| E2 | The chart adapted to the boost is flat: $-\xi^2d\eta^2+d\xi^2$ | `CD:E02a`–`c` |
| E3 | The clock-rate ratio equals the inverse ratio of lifts, $a_1/a_2=1+a_1h/c^2$ | `CD:E03a`–`d` |
| E4 | A photon's frequency, measured by static observers, scales as $1/\xi$ | `CD:E04a`–`e` |
| E5 | In the $(T,X)$ coframe $\Pi_R=B_{-\eta}\Pi_I$ with $B_\lambda=N^{-1}L_\lambda N=e^{\lambda S_N}$; the read is unchanged; $\omega_R=d\eta\,S_N$ and its curvature is zero; in the root basis the law is $\omega'=L\omega L^{-1}-d\lambda\,S$, the conjugate of the law in the $(T,X)$ basis | `CD:E05a`–`m` |
| E6 | The first-order formula of 1907 and the sign of the frequency ratio | `CD:E06a`–`b` |
| E7 | The holding force of energy: $-dE/d\xi=Ea/c^2$, so $E_{\rm low}-E_{\rm up}=\int E\,a\,d\xi/c^2=E_{\rm up}\,a_1h/c^2$ for a photon; for a fixed mass $E_{\rm up}/c^2$ the work is $W_{\rm fixed}=E_{\rm up}\ln(\xi_2/\xi_1)$, equal to the photon's change to first order only | `CD:E07a`–`d` |
| E8 | The reference-clock advance rate of a null ray is $c(1+a_0h/c^2)$, exactly; the local speed is $c$ | `CD:E08a`–`c` |
| E9 | A transverse ray is a circle of curvature $a_0/c^2$, equal to the inward-normal component of $-\nabla\ln c_{\rm ref}$ | `CD:E09a`–`d` |
| E10 | The oscillation phase $\Psi_{21}$ between two mass states in the chart: zero-lift value times the path mean of the clock-rate ratio, `IF[m²≪E²]` | `CD:E10a`–`d` |
| E11 | Clock rate, photon local energy and the advance rate $c_{\rm ref}$ share one logarithmic gradient, the lift over $c^2$ | `CD:E11a`–`b` |
| E12 | The round trip returns the energy that left; an echo from a mirror at smaller $\xi$ returns late and from larger $\xi$ early, with the stated first-order excess and a logarithmic divergence at the horizon | `CD:E12a`–`f` |
| E13 | The potential $\varphi=c^2\ln(\xi/\xi_{\rm ref})$ has gradient equal to the lift, the clock-rate ratio is $e^{\Delta\varphi/c^2}$, and $a_1h$ is the first term of $\Delta\varphi$ | `CD:E13a`–`d` |
| E14 | In the null coordinates $z=\alpha v_++\beta v_-$ of $S$ on the right wedge ($\alpha,\beta>0$): $z^{\mathsf T}Gz=10\alpha\beta$, the chart point has $10\alpha\beta=\xi^2$ and $\tfrac12\ln(\alpha/\beta)=\eta$, and $\xi_{\rm lift}=\ln(\alpha/\beta)=2\eta$ advances $2a/c$ per unit proper time | `CD:E14a`–`e` |

The root-plane relations used throughout are `CD:R01` and `CD:R02`.

### 0.4 Diction adapter

A classical word is used only inside an `EXTERNAL` statement of its author. Everywhere else the typed term is used, and a word with no typed counterpart is not used. Lift is the proper acceleration of a worldline of constant $\xi$, $a=c^2/\xi$.

| Classical word | Where it does not fit | Typed here | Address |
|---|---|---|---|
| height | Presumes a ground or a body; the chart has neither | The lift coordinate $\xi=c^2/a$, measured from the horizon; the separation $h=\xi_2-\xi_1$ is the proper distance between two lines of constant lift | `CD:E01a`–`f`, `CD:E02a`–`c` |
| uniform acceleration, homogeneous field | The lift varies across a separation, $a=c^2/\xi$; it is equal at two ends only to first order | A family of static lines of lift $c^2/\xi$; equal lift is the first-order read | `CD:E03d` |
| gravitational potential | The quantity that adds along a family is a logarithm, not $a_1h$ | $\varphi=c^2\ln(\xi/\xi_{\rm ref})$ with $d\varphi/d\xi=a$; $\Delta\phi_{\rm grav}=a_1h$ is its first term | `CD:E13a`–`d` |
| weight | Names two things: a rate of the boost parameter and a force on a mass | Boost rate $d\lambda/d\tau=a/c$, the lift over $c$; holding force $ma$ | `CD:E01f`, `CD:E07c` |
| gravitational mass of energy | A mass is not needed | The force holding energy $E$ on a line of lift $a$ is $Ea/c^2$ | `CD:E07a`–`c` |
| speed of light, varying | The local speed is $c$ at every $\xi$; what varies is a rate against one chosen clock | The reference-clock advance rate of a null ray, (2.4) | `CD:E08a`–`c` |
| accelerated frame; equivalent | The coframe is not accelerated; two coframes are related by a boost in the stabilizer | The adapted chart of a boost-orbit family; read-equal, (1.2) | `CD:E05a`–`e` |
| rising, falling, up, down | Presumes a body below | Toward larger $\xi$, toward smaller $\xi$ | `CD:E04d` |
| energy of a photon | Names two quantities | Local energy $E=k/\xi$; conserved energy $\xi E$ | `CD:E04c` |

### 0.5 Symbol offices

Each symbol has one office in the displayed relations. A symbol with two standard uses is one symbol, typed by its arguments.

| Symbol | Office | Where |
|---|---|---|
| $a$ | The lift: proper acceleration of a worldline of constant $\xi$, $a=c^2/\xi$ | §1.3 |
| $\xi$, $\xi_{\rm ref}$ | The lift as a length measured from the horizon; a fixed reference length of the chart | §1.4, §1.5 |
| $\alpha,\beta$ | Null coordinates of $S$ on the right wedge, $z=\alpha v_++\beta v_-$ | §1.4 |
| $\xi_{\rm lift}$ | $\ln(\alpha/\beta)$, the logarithmic coordinate along a boost orbit | §1.4 |
| $\varphi$ | The potential $c^2\ln(\xi/\xi_{\rm ref})$; $\Delta\phi_{\rm grav}:=a_1h$ is the first term of $\varphi_2-\varphi_1$ | §1.5, §1.7 |
| $\Psi_{21}$ | The phase difference between two mass states | §2.6 |
| $E$, $\mathcal E$ | The local energy; the conserved energy $\xi E$ | §2.2, §2.6 |
| $\omega$ | The connection one-form, $\omega_R=d\eta\,S_N$ | §1.6 |
| $\theta$ | The mixing angle of two flavours | §2.6 |
| $\psi$ | The angle by which a transverse ray has turned toward decreasing $\xi$ | §2.5 |
| $c$, $c_{\rm ref}$ | The local speed of light; the advance rate of a null ray in the time of the reference clock | §2.5 |
| $L_\lambda$, $B_\lambda$ | The boost in the root basis; the same boost in the frame $N$, $B_\lambda=N^{-1}L_\lambda N$ | §1.1, §1.6 |
| $\Phi$, $v_\pm$ | $\Phi=(1+\sqrt5)/2$; $v_+=(\Phi,1)^{\mathsf T}$, $v_-=(-\Phi^{-1},1)^{\mathsf T}$, the null eigenvectors of $S$ | §1.4 |
| $W_{\rm fixed}$ | The work of the holding force on a mass of fixed value $E_{\rm up}/c^2$ | §2.2 |

---

## 1. Einstein 1907

### 1.1 The root plane

$$
G=[Q,\Omega]=\begin{pmatrix}-2&1\\1&2\end{pmatrix},\qquad
S=\frac{2Q-I}{\sqrt5},\qquad
L_\lambda=e^{\lambda S}=\cosh\lambda\,I+\sinh\lambda\,S .
$$

`EXACT` [`CD:R01a`–`e`]. $G^2=5I$, $S^2=I$, $S^{\mathsf T}G+GS=0$, hence $L_\lambda^{\mathsf T}GL_\lambda=G$ for every $\lambda$, with $L_0=I$ and $L_aL_b=L_{a+b}$.

With $N=\begin{pmatrix}1/\sqrt2&1/\sqrt{10}\\0&2/\sqrt{10}\end{pmatrix}$ and columns $e_1,e_2$, one has $N^{\mathsf T}GN=\operatorname{diag}(-1,1)$: $e_1$ is a unit timelike vector and $e_2$ a unit spacelike vector, $G$-orthogonal to each other. In this frame the boost is the standard one,
$$
B_\lambda:=N^{-1}L_\lambda N=\begin{pmatrix}\cosh\lambda&\sinh\lambda\\ \sinh\lambda&\cosh\lambda\end{pmatrix}=e^{\lambda S_N},\qquad N^{-1}SN=\begin{pmatrix}0&1\\1&0\end{pmatrix}=:S_N .
$$
`EXACT` [`CD:R02a`–`c`, `CD:E05l`]. The frame $N$ is used where an orthonormal frame is wanted, and $L_\lambda,S$ (root basis) and $B_\lambda,S_N$ (frame $N$) are the same boost and generator in two bases. Every statement below is also a statement about $G$.

### 1.2 What 1907 states

`EXTERNAL[Einstein 1907, §17–§20]`. The relativity principle is extended by one hypothesis: a frame in uniform acceleration and a frame at rest in a homogeneous gravitational field are physically equivalent. A consequence drawn there is that clocks at different gravitational potential run at different rates, and that, to first order, the clock at greater potential runs faster by the factor $1+\Delta\phi/c^2$, with $\Delta\phi$ the potential difference. The same paper takes up, in its §20, the influence of gravitation on the propagation of light. The statements are made for a homogeneous field and to first order.

### 1.3 Constant lift is a boost orbit

For a point $p=re_2$ at $G$-radius $r>0$, put
$$
x(\lambda)=L_\lambda\,p,\qquad u=\frac{1}{r}\frac{dx}{d\lambda},\qquad d\tau=\frac{r\,d\lambda}{c} .
$$
`EXACT` [`CD:E01a`–`g`]. $G(x,x)=r^2$ for every $\lambda$, so the orbit is a hyperbola. Since $dx/d\lambda=Sx$ and $S^{\mathsf T}GS=-G$, $G(dx/d\lambda,dx/d\lambda)=-r^2$: the orbit is timelike, and $\tau$ is its proper time. The unit four-velocity $u$ has $G(u,u)=-1$, and
$$
\frac{du}{d\tau}=\frac{c\,x}{r^2},\qquad G\!\left(\frac{du}{d\tau},\frac{du}{d\tau}\right)=\frac{c^2}{r^2},\qquad G\!\left(u,\frac{du}{d\tau}\right)=0 .
$$
The four-acceleration is $A=c\,du/d\tau$, so the proper acceleration is $a=c^2/r$, called the lift of the worldline; and $d\lambda/d\tau=a/c=c/r$ [`CD:E01g`]: the rate at which the boost parameter advances along the worldline is the lift over $c$, and equals $a$ in units $c=1$. A mass $m$ held on the worldline is held by the force $ma$ (§2.2).

### 1.4 The adapted chart

$$
y(\eta,\xi)=L_\eta\,(\xi e_2),\qquad y^{*}G=-\xi^2\,d\eta^2+d\xi^2 .
$$
`EXACT` [`CD:E02a`–`c`], `CHART`. In the orthonormal frame, $T=\xi\sinh\eta$ and $X=\xi\cosh\eta$ (`CD:E04a`). The chart covers the wedge $X>|T|$ and has a horizon at $\xi=0$. Lines of constant $\xi$ are the orbits of §1.3, with lift $a=c^2/\xi$, so that $\xi$ is the lift turned into a length and measured from the horizon; lines of constant $\eta$ are straight, and $\xi_2-\xi_1$ is the proper distance between two of them. The Riemann tensor of $-\xi^2d\eta^2+d\xi^2$ vanishes; the nonzero Christoffel symbols are $\Gamma^\eta_{\eta\xi}=1/\xi$ and $\Gamma^\xi_{\eta\eta}=\xi$.

Null coordinates. Let $\Phi=\frac{1+\sqrt5}{2}$, $v_+=(\Phi,1)^{\mathsf T}$ and $v_-=(-\Phi^{-1},1)^{\mathsf T}$. Then $Sv_\pm=\pm v_\pm$, $v_\pm^{\mathsf T}Gv_\pm=0$ and $v_+^{\mathsf T}Gv_-=5$ [`CD:E14a`]. On the right wedge write $z=\alpha v_++\beta v_-$ with $\alpha,\beta>0$; then $z^{\mathsf T}Gz=10\,\alpha\beta$ [`CD:E14b`]. The chart point $y(\eta,\xi)$ has $\alpha=\xi e^{\eta}/\sqrt{10}$ and $\beta=\xi e^{-\eta}/\sqrt{10}$, so $10\,\alpha\beta=\xi^2$ and $\tfrac12\ln(\alpha/\beta)=\eta$ [`CD:E14c`]. The coordinate
$$
\xi_{\rm lift}=\ln\frac{\alpha}{\beta}=2\eta
$$
advances by $2\lambda$ under $L_\lambda$, and along a line of constant $\xi$, with $d\tau=\xi\,d\eta/c$, $d\xi_{\rm lift}/d\tau=2c/\xi=2a/c$ [`CD:E14d`]. `EXACT`, `CHART`.

### 1.5 Clocks and light

Two static observers at $\xi_1<\xi_2$ keep the same $\eta$. Their proper times advance as $d\tau_i=\xi_i\,d\eta/c$, so
$$
\frac{d\tau_2}{d\tau_1}=\frac{\xi_2}{\xi_1}=\frac{a_1}{a_2}=1+\frac{a_1\,h}{c^2},\qquad h=\xi_2-\xi_1 .
\tag{1.1}
$$
`EXACT` [`CD:E03a`–`c`]. The relation has no higher-order terms when $a_1$ is the lift of the lower clock and $h$ is the proper separation. The lift at the upper clock is $a_1/(1+a_1h/c^2)=a_1-a_1^2h/c^2+\cdots$ [`CD:E03d`], so the statement of 1907 is the first-order reading of the family of static observers, in which the lift is taken equal at both ends.
Potential. Put $\varphi(\xi)=c^2\ln(\xi/\xi_{\rm ref})$, with $\xi_{\rm ref}$ a fixed length of the chart; a change of $\xi_{\rm ref}$ adds a constant to $\varphi$ and only differences enter. Then $d\varphi/d\xi=c^2/\xi=a$ [`CD:E13a`], so the gradient of the potential is the lift, and
$$
\frac{d\tau_2}{d\tau_1}=\exp\!\Big(\frac{\varphi_2-\varphi_1}{c^2}\Big),\qquad \varphi_2-\varphi_1=c^2\ln\Big(1+\frac{a_1h}{c^2}\Big)=a_1h-\frac{a_1^2h^2}{2c^2}+\cdots
\tag{1.1'}
$$
[`CD:E13b`–`c`]. The first term is the potential difference of 1907. The potential tends to $-\infty$ at the horizon [`CD:E13d`]. `EXACT`.


Light. The metric does not depend on $\eta$, and $\partial_\eta$ is the generator of the boost (`CD:E04e`). A right-moving photon with $p=(p_0,p_0)$ in $(T,X)$ has local energy $E=p_0e^{-\eta}$ for the static observer at $\eta$ [`CD:E04b`]. Along its ray, $X-T=\xi e^{-\eta}$ is constant, so $\xi E$ is constant [`CD:E04c`]. A photon emitted at $\xi_1$ and received at $\xi_2$ therefore arrives with
$$
\frac{\nu_2}{\nu_1}=\frac{\xi_1}{\xi_2}=\frac{1}{1+a_1h/c^2}
$$
[`CD:E04d`]: lower in frequency toward larger $\xi$, higher toward smaller $\xi$. `EXACT`.

### 1.6 The read does not see the lift

Let $\Pi$ and $\Pi'$ be invertible and $L=\Pi'\Pi^{-1}$. Then $g'=\Pi^{\mathsf T}L^{\mathsf T}\widehat\eta L\Pi$ and $f'=\chi\Pi^{\mathsf T}L^{\mathsf T}\widehat CL\Pi$, and since $\Pi$ is invertible and $\chi\neq0$,
$$
(g',f')=(g,f)\iff L^{\mathsf T}\widehat\eta L=\widehat\eta\ \text{ and }\ L^{\mathsf T}\widehat CL=\widehat C .
\tag{1.2}
$$
`EXACT` (two lines, above). The boost $L_\lambda\oplus I_2$ satisfies both [`CD:E05c`], for every $\lambda$, and the condition is algebraic at each point, so $\lambda$ may depend on position [`CD:E05e`].

In the plane the inertial coframe is $\Pi_I=(dT,dX)^{\mathsf T}$ and the coframe of the adapted chart is $\Pi_R=(\xi\,d\eta,\,d\xi)^{\mathsf T}$. In the frame $N$ they are related by
$$
\Pi_R=B_{-\eta}\,\Pi_I,\qquad B_\lambda=N^{-1}L_\lambda N=e^{\lambda S_N},\qquad
\begin{pmatrix}\xi\,d\eta\\ d\xi\end{pmatrix}=\begin{pmatrix}\cosh\eta&-\sinh\eta\\-\sinh\eta&\cosh\eta\end{pmatrix}\begin{pmatrix}dT\\dX\end{pmatrix},
$$
a boost whose parameter is the coordinate $\eta$ itself [`CD:E05a`], and the two coframes give the same metric [`CD:E05b`]. In the root basis the same relation is $L_{-\eta}$ with generator $S$, and the two bases are conjugate by $N$: $B_\lambda=N^{-1}L_\lambda N$ and $S_N=N^{-1}SN$ [`CD:E05l`]. By (1.2) the read is the same. `EXACT`.

What the two coframes do not share is their connection. The inertial coframe has $\omega_I=0$. The adapted coframe has, in the $(T,X)$ basis,
$$
\omega^{0}{}_{1}=\omega^{1}{}_{0}=d\eta,\qquad \omega_R=d\eta\,S_N,
\tag{1.3}
$$
all other components zero [`CD:E05f`]; in the root basis it is $N\omega_RN^{-1}=d\eta\,S$ [`CD:E05l`]. Along a static observer, $d\eta=(a/c)\,d\tau$, so the connection along the worldline is $(a/c)\,S_N\,d\tau$ [`CD:E05g`]: the lift of §1.3 over $c$ acting through the generator. The curvature $d\omega+\omega\wedge\omega$ vanishes [`CD:E05h`], consistent with `CD:E02b`. `EXACT`, `CHART`.

The convention is $de^a+\omega^a{}_b\wedge e^b=0$. For $\Pi'=L_\lambda\Pi$ with $L_\lambda=e^{\lambda S}$ and $\lambda$ a function of position, the connection transforms in the root basis as
$$
\omega'=L_\lambda\,\omega\,L_\lambda^{-1}-d\lambda\;S ,
\tag{1.4}
$$
and in the $(T,X)$ basis, with $\Pi'=B_\lambda\Pi$, as $\omega'=B_\lambda\,\omega\,B_\lambda^{-1}-d\lambda\,S_N$ [`CD:E05l`]. `EXACT` [`CD:E05i`], and the sign is forced: the opposite sign fails the same equation [`CD:E05j`]. The adapted coframe is $\Pi_R=B_{-\eta}\Pi_I$, so $\lambda=-\eta$ and the $(T,X)$ form of the law with $\omega_I=0$ gives (1.3) [`CD:E05k`].

So a position-dependent element of the stabilizer changes the connection by (1.4) and changes neither the read nor the curvature. This is the exact form of Einstein's hypothesis for the flat plane.

### 1.7 The first-order form

Put $\Delta\phi_{\rm grav}:=a_1h$, the first term of $\varphi_2-\varphi_1$ in (1.1'). Then $\nu_2/\nu_1\approx1-\Delta\phi_{\rm grav}/c^2$ and $d\tau_2/d\tau_1\approx1+\Delta\phi_{\rm grav}/c^2$ (`CD:E06a`–`b`). Equation (1.1) shows that the second is exact in $a_1$ and $h$ as defined above: the first-order statement of 1907 differs from it only in holding the lift equal across the separation, which (1.1) and `CD:E03d` show to be the approximation. The sign, light moving toward larger $\xi$ arrives lower in frequency, is the sign measured in 1960 for gamma rays rising in the Earth's field (`EXTERNAL[Pound and Rebka 1960]`).

### 1.8 Boundary

The identity of §1.6 is exact in the flat plane, where $\omega$ is closed and the curvature is zero. `IF[flat]` for the statement on a whole chart.

In a general Lorentzian metric, a coframe exists at each point with $\omega=0$ at that point (`EXTERNAL[Riemann 1854, normal coordinates]`), and the curvature at the point is what no choice of coframe changes. Einstein's hypothesis of 1907 is the statement for a family of equal lift, in his words a homogeneous field; the general statement is local, and the part that is not local is the curvature.

---

## 2. Einstein 1911

### 2.1 What 1911 states

`EXTERNAL[Einstein 1911]`. The paper develops the equivalence of 1907 and draws three consequences for a homogeneous field. (i) Energy has gravitational mass equal to its inertial mass $E/c^2$; the argument exchanges radiation between two points of the accelerated system and asks that the energy principle hold. (ii) The speed of light depends on the potential, $c=c_0(1+\Phi/c^2)$. (iii) A ray is deflected toward decreasing potential; for a ray passing the sun at distance $\Delta$ the deflection is $2kM/(c^2\Delta)$, about $0.83''$ at the limb. The statements hold to first order in $\Phi/c^2$, and (iii) uses (ii) with the Newtonian potential of the sun.

### 2.2 The holding force of energy

By §1.5, the local energy of a photon at lift coordinate $\xi$ is $E=k/\xi$ ($c=1$), since $\xi E$ is constant along its ray. Then
$$
-\frac{dE}{d\xi}=\frac{E}{\xi}=\frac{E\,a}{c^2},\qquad
E_{\rm low}-E_{\rm up}=\int_{\xi_1}^{\xi_2}\frac{E(\xi)\,a(\xi)}{c^2}\,d\xi=E_{\rm up}\,\frac{a_1\,h}{c^2},\quad a_1=a_{\rm low},\ h=\xi_2-\xi_1 .
\tag{2.1}
$$
`EXACT` [`CD:E07a`–`c`]. The photon's local energy changes with $\xi$ at the rate of the force that holds a mass $E/c^2$ at rest on the line: the force on a static mass $m=E/c^2$ is $ma=E\,a/c^2$, and it equals $-dE/d\xi$ [`CD:E07c`]. The integral is the energy conservation of 1911 for a photon whose energy varies along the path: the energy that arrives below exceeds the energy that left above by the holding force acting on the energy actually carried at each $\xi$.

For a mass of fixed value $m=E_{\rm up}/c^2$ carried through the same separation the energy does not vary, and the work of the holding force is
$$
W_{\rm fixed}=\int_{\xi_1}^{\xi_2}m\,a\,d\xi=E_{\rm up}\ln\frac{\xi_2}{\xi_1}=E_{\rm up}\ln\Big(1+\frac{a_1h}{c^2}\Big),
\tag{2.1'}
$$
whose linear term is $E_{\rm up}\,a_1h/c^2$ [`CD:E07d`]. The two agree to first order in $a_1h/c^2$, and that agreement is the reading of 1911, which is stated for equal lift across the separation. They differ beyond it, by $E_{\rm up}\,[\,x-\ln(1+x)\,]$ with $x=a_1h/c^2$ [`CD:E07d`]: the photon is carried at a larger energy toward smaller $\xi$ than a fixed mass would be. `EXACT`.

### 2.3 The holding force returns

Let a photon of local energy $E_1$ leave $\xi_1$, reach an ideal static mirror at $\xi_2$, and come back, with $\nu_1'$ its frequency on return. A static mirror leaves the local energy unchanged on reflection, and $\xi E$ is the same along the return ray, so
$$
\frac{\nu_2}{\nu_1}\cdot\frac{\nu_1'}{\nu_2}=\frac{\xi_1}{\xi_2}\cdot\frac{\xi_2}{\xi_1}=1,\qquad E_{\rm return}=E_{\rm emit}.
\tag{2.2}
$$
`EXACT` [`CD:E12a`]. What is paid in going toward larger $\xi$, (2.1), is returned in coming back: the conserved energy $\xi E$ conjugate to $\partial_\eta$ is the same at both ends, and what the separation takes the return gives back. The statement is for the flat chart; a mass-sourced curvature would add the delay of §2.4 on the way (`IF[curvature]`).

### 2.4 The delay

The same ray, read on the sender's clock, takes time. A null ray of the chart has $d\xi/d\eta=\pm\xi$, so a pulse advances in $\eta$ by $d\xi/\xi$, and the sender at $\xi_1=c^2/a_1$ with $d\tau=\xi_1d\eta/c$ reads the echo of a mirror at proper distance $h$ as
$$
T_{\rm below}=\frac{2c}{a_1}\ln\frac{1}{1-x},\qquad T_{\rm above}=\frac{2c}{a_1}\ln(1+x),\qquad x=\frac{a_1h}{c^2},
\tag{2.3}
$$
`EXACT` [`CD:E12b`–`c`], with the mirror at smaller $\xi$ than the sender in the first and at larger $\xi$ in the second. For $0<x<1$ the first exceeds $2h/c$ and the second falls short of it, because $-\ln(1-x)$ lies above $x$ and $\ln(1+x)$ below it for $0<x<1$ [`CD:E12d`]. To first order the echo from the mirror at smaller $\xi$ is late by
$$
T_{\rm below}-\frac{2h}{c}\;\approx\;\frac{a_1h^2}{c^3}=\frac hc\cdot\frac{\Delta\phi_{\rm grav}}{c^2}
$$
[`CD:E12e`]. As $x\to1$, the mirror approaches the horizon and $T_{\rm below}$ grows without bound [`CD:E12f`]: a mirror at $\xi=0$ returns no echo. `EXACT`, `CHART`.

The echo (2.3) is the echo of a flat chart: there is no mass and no source in it. The delay of a pulse passing a mass, proposed by Shapiro in 1964, is sourced by curvature (`EXTERNAL[Shapiro 1964]`, `IF[curvature]`); (2.3) is not that delay and carries no part of it, and the delay of a pulse passing a mass is typed as an aperture in §3.2. The delay, rather than the advance rate in (2.4) below, is what a sender observes: it is the extra time a return is held. Taking that extra time as a measure of how long a return is held is a choice of this paper (`DECLARED`; §3).

### 2.5 One gradient

Let $t=\xi_0\eta/c$ be the proper time of the static observer at $\xi_0$. A null ray of the chart has $d\xi/d\eta=\xi$ [`CD:E08a`], so the local rate of the delay is
$$
c_{\rm ref}(\xi)=\frac{d\xi}{dt}=c\,\frac{\xi}{\xi_0}=c\Big(1+\frac{a_0\,h}{c^2}\Big),\qquad a_0=\frac{c^2}{\xi_0},\quad h=\xi-\xi_0 .
\tag{2.4}
$$
`EXACT` [`CD:E08b`], `CHART`. This is the advance rate in the time of the reference clock, not the local speed; it is exactly linear in the separation. Each static observer, with his own clock and ruler, measures $c$ [`CD:E08c`]. The clock rate (1.1), the photon's local energy (2.1) and the advance rate (2.4) change with $\xi$ at one logarithmic rate,
$$
\frac{d\ln(\text{clock rate})}{d\xi}=-\frac{d\ln E}{d\xi}=\frac{d\ln c_{\rm ref}}{d\xi}=\frac{a}{c^2}=\frac1\xi
$$
[`CD:E11a`].

Add a transverse coordinate, $-\xi^2d\eta^2+d\xi^2+dy^2$. A ray launched at $\xi_0$ in the $y$-direction is the straight line $X=\xi_0$, $T=y$ of the inertial frame, and in the chart it is
$$
\xi^2+y^2=\xi_0^2,\qquad \sin\psi=\frac{y}{\xi_0}=\frac{a_0\,y}{c^2},\qquad \tanh\eta=\sin\psi ,
\tag{2.5}
$$
with $\psi$ the angle by which the ray has turned toward decreasing $\xi$ [`CD:E09a`–`b`]. It is a circle of curvature $1/\xi_0=a_0/c^2$ [`CD:E09c`]. With $c_{\rm ref}(\xi)=c\,\xi/\xi_0$ from (2.4), the curvature equals the component of $-\nabla\ln c_{\rm ref}$ along the inward normal of the ray at every point of the ray [`CD:E09d`], where $\nabla$ is the gradient in the plane of $(y,\xi)$ read by the static observers, and it is the same gradient as above evaluated at the launch point [`CD:E11b`]. `EXACT`, `CHART`.

### 2.6 Neutrinos

A neutrino mass state $i$ with conserved energy $\mathcal E=\xi E$ ($c=1$) has local energy $\mathcal E/\xi$ in the chart and local momentum (in units $c=1$)
$$
p_i(\xi)=\sqrt{\frac{\mathcal E^2}{\xi^2}-m_i^2}\;=\;\frac{\mathcal E}{\xi}-\frac{m_i^2\,\xi}{2\mathcal E}+\cdots
$$
[`CD:E10a`], `IF[m²≪E²]`. That both mass states carry the same $\mathcal E$ is a choice of this paper (`DECLARED`, the same-energy convention). The phase difference between the two states from $\xi_1$ to $\xi_1+h$ is $\Psi_{21}=\hbar^{-1}\int(p_1-p_2)\,d\xi$, and
$$
\Psi_{21}=\frac{\Delta m^2c^3\,h}{2\hbar\,E_{\rm low}}\Big(1+\frac{a_1h}{2c^2}\Big),\qquad E_{\rm low}=\frac{\mathcal E}{\xi_1},\quad \Delta m^2=m_2^2-m_1^2,
\tag{2.6}
$$
to first order in $m^2$ [`CD:E10b`, `CD:E10d`], `IF[m²≪E²]`. A dimensionless phase needs the factor $1/\hbar$ shown, and in units $c=\hbar=1$ the prefactor is $\Delta m^2h/2E_{\rm low}$. The factor $1+a_1h/2c^2$ is the mean of the clock-rate ratio $\xi/\xi_1$ of (1.1) over the path [`CD:E10c`]: in the chart the oscillation phase is counted by the local clock, and at zero lift the factor is $1$ and (2.6) is the zero-lift value. `EXACT`, `IF[m²≪E²]`.

With two flavours the mixing is a fixed rotation by an angle $\theta$ of the two mass states, and the probability of a change of flavour is $\sin^2 2\theta\,\sin^2(\Psi_{21}/2)$ with $\Psi_{21}$ from (2.6) in units $\hbar=1$ (`EXTERNAL[Pontecorvo 1957; Maki, Nakagawa and Sakata 1962]`, `IF[two flavours]`).

The holding force of energy in (2.1) applies to a neutrino as it does to a photon wherever `IF[m²≪E²]`. The measurement that bears on this is the arrival of the neutrinos and the light of supernova 1987A within hours of each other after a journey of about 160 000 years, which gives equal Shapiro delay in the field of the Galaxy to about half a per cent in one analysis and about two tenths of a per cent in the other (`EXTERNAL[Krauss and Tremaine 1988; Longo 1988]`).

What carries the masses $m_i$ and the mixing angle in the root plane is not taken up here (`APERTURE[new; searched: Unified Field Theory v0.3.4, §5.8 and §8.3 row O-27; Einstein-Dirac-Higgs-Yukawa standard-form record v0.1, edhy_check.py in UFT_Receipt_Bundle_v0_3_4.zip; The Theory of Everything, v10 rev b, register entry d_pval (parameter values); Clear Onyx — Gauge & Matter Laboratory v0.5.8, src/carriers/two-flavour-neutrino.js, where θ, m1² and m2² are declared inputs]`). The standard carriers are a right-handed singlet with a Dirac mass, or the dimension-five operator of Weinberg (`EXTERNAL[Weinberg 1979]`).

### 2.7 Boundary

The relations of §2.2–§2.5 are exact in the flat chart; those of §2.6 are first order in the squared masses and hold `IF[m²≪E²]`. The delay of a pulse passing a mass, and the deflection by the sun, need a source that does not give equal lift across the separation. The deflection of 1911 integrates the first-order relation along such a ray; the value of 1915 is twice as large and rests on the curvature of space, which a flat chart does not have (`EXTERNAL[Einstein 1915]`, `IF[curvature]`).

---

## 3. Where this edition stops

Every row below is either closed elsewhere in the corpus, or a new aperture with the places searched. A closed row is addressed in one of three ways: shelved, so that its library path opens it; published, so that its DOI opens it; or author-held, so that it is addressed by name, version and hash and is held by the author (§3.0).

### 3.0 Handles of records off the library shelves

| Record | Handle |
|---|---|
| Unified Field Theory v0.3.4, 4 December 2026 | Published, preprint, Zenodo doi 10.5281/zenodo.24842498 (https://doi.org/10.5281/zenodo.24842498). Four payload files, each by hash: Unified_Field_Theory_v0_3_4_2026-12-04.md sha256 `f38f252c449e14b3b0b3aa1faac3106aa98998d083b8332083fc790514e3e2bf`; the same name with .tex sha256 `1bf5dd07d8753c15a79607a2798431ee70a756372bb88a06c65d4580818dce75`; the same name with .pdf sha256 `3821b42c9d7fd43d39f96a560f99cb8770edc4517137951af5ad13f395c8d9e1`; UFT_Receipt_Bundle_v0_3_4.zip sha256 `4ec5fcd5918e290905cac54bbfc2fb2f5f0abedfcc40085f7b7de2f4a28a5250`. A fifth file, UFT_Publication_Manifest_v0_3_4.sha256, lists these four. The record lists md5 sums for its five files, and they match the files held by the author. The bundle holds uft2_check.py, einstein_dirac_minimum_check.py and edhy_check.py, replayed at 77, 44 and 26 checks with no failure. |
| The Theory of Everything, v10 rev b, 30 November 2026 | pdf sha256 `f09e77ffe29104d2b7cf73e49dc3ae9f95dc960663dd219cf709dd91394570db`; tar sha256 `4ddece62d0bebca3bc0a0e87bfadfe08b7e2bf77256b0a58c66765e9b580c853`. Not shelved. Rev a is shelved at papers/theory-of-everything/v10/ (doi 10.5281/zenodo.24658632). The title is to be renamed, and the address updates then. |

### 3.1 Closed elsewhere, not done in this record

| Item | Status | Handle |
|---|---|---|
| The field equations $G_{\mu\nu}+\Lambda g_{\mu\nu}=\kappa T_{\mu\nu}$ on a metric read from a coframe, with the Maxwell stress of $F$ as the source and $\kappa$, $\Lambda$ as the two constants | `CARRIED[Unified Field Theory v0.3.4, §2.1 and §8.3; Zenodo doi 10.5281/zenodo.24842498 (§3.0)]` | Published (§3.0). There the form is `EXTERNAL[Einstein 1915; Lovelock 1971]`: forced on any metric by the theorem, with the constants as inputs and nothing in the root deriving them. The field equations are also stated, without derivation, in `CARRIED[Gravity Light — Metric invariance and fixed null directions, Four Dual Forms package v0.3, GL.12a; papers/four-dual-forms/pdf/01_gravity_light.pdf]` and in `CARRIED[Suture Field — Solder flux and metric g, v0.1, SF.22; papers/suture-field/pdf/05_suture_field.pdf]`, and are typed as a declared placement in `CARRIED[The Theory of Everything, v10 rev b, 30 November 2026, register entry d_ein (Einstein equation and source); author-held rev b (§3.0); rev a shelved at papers/theory-of-everything/v10/]` |
| Curvature of such a metric, and three witnesses: the Bertotti–Robinson $\mathrm{AdS}_2\times S^2$, $\mathrm{AdS}_2(r_1)\times S^2(r_2)$ with $\Lambda_e$, and a null wave of arbitrary profile $q(u)$ | `CARRIED[Unified Field Theory v0.3.4, §2.2, §2.3 and §2.4, receipts MR#10–21, U2:E01–E03 and MR#26–29; Zenodo doi 10.5281/zenodo.24842498 (§3.0)]` | Published (§3.0). The receipts are lines of einstein_dirac_minimum_check.py and uft2_check.py in UFT_Receipt_Bundle_v0_3_4.zip |
| Two-flavour oscillation as a running carrier | `CARRIED[Clear Onyx — Gauge & Matter Laboratory v0.5.8, src/carriers/two-flavour-neutrino.js; programs/gauge-matter-laboratory/src/carriers/two-flavour-neutrino.js]` | The file is identical in the v0.5.2 shelf and in v0.5.8. It takes $\theta$, $m_1^2$, $m_2^2$ and the energy as declared inputs and returns $\sin^2 2\theta\,\sin^2(\Delta m^2 L/4E)$ |
| Reads constant along the orbits of the stabilizer; the orbit map of a coframe | `CARRIED[Suture Field Dynamics — Regular Hamiltonian reduction, v0.1, SD.3 and SD.9–SD.11; papers/suture-field-dynamics/pdf/05a_suture_field_dynamics.pdf]` | Same map, different pair and carrier: there the read is $g=\Pi^{\ast}\widehat\eta$, $F_{\rm sol}=\Pi^{\ast}\widehat C$ on a rank-four coframe inside the eight-address carrier. Here it is exact at (1.2) for $\widehat\eta=G\oplus I_2$ and $\widehat C=0\oplus C_1$ |
| An entropy of a read, in general: the multiplicity of the fibre of a coarse-graining, $S_B(m)=k_B\ln\mu(\pi^{-1}(m))$ | `CARRIED[Coarse-Grained Entropy and Exterior Records: Compatible Microstates and a Reconstruction Boundary for Semiclassical Black Holes, v0.1, 2 September 2026, §1; papers/coarse-grained-entropy-and-exterior-records/coarse-grained-entropy-and-exterior-records-v0.1.pdf]` | The finite case is also an entry in `CARRIED[The Theory of Everything, v10 rev b, register entry d_count (finite coarse graining); author-held rev b (§3.0); rev a shelved at papers/theory-of-everything/v10/]` |
| The logarithmic coordinate along a boost orbit: $\xi_{\rm lift}=\ln(\alpha/\beta)$ on the right wedge (written $\ln\lvert a/b\rvert$ there) advances by $2s$ under $L_s$, so $d\xi_{\rm lift}/d\tau=2a/c$ here (`CD:E14e`), which is $2a$ in units $c=1$ (`CD:E14d`), and it is the logarithm of a cross-ratio of the orbit with its two fixed lines | `CARRIED[Memory Motion — Return, mirror transfer, and relative phase, Four Dual Forms package v0.3, MM.4 and MM.5; papers/four-dual-forms/pdf/02_memory_motion.pdf]` | The coordinate $\xi=c^2/a$ of this paper is a different coordinate on the same orbit: $\xi_{\rm lift}=2\eta$ along it, with $\eta$ the coordinate of the adapted chart (§1.4) |

### 3.2 New apertures

| Item | Status | Scope searched |
|---|---|---|
| Delay of a pulse passing a mass, and the doubling of the deflection in 1915, as relations among reads | `APERTURE[new; searched: the Coppalini Architecture library, its papers and programs shelves, and the papers supplied with this edition; Unified Field Theory v0.3.4, whole text]`; the results themselves are `EXTERNAL[Shapiro 1964, Einstein 1915]` and `IF[curvature]` | No Shapiro delay, Rindler chart, Schwarzschild solution or deflection appears in any paper searched, Unified Field Theory v0.3.4 included |
| A carrier of the neutrino masses and the mixing angle in the root plane | `APERTURE[new; searched: Unified Field Theory v0.3.4, §5.8 and §8.3 row O-27; Einstein-Dirac-Higgs-Yukawa standard-form record v0.1, edhy_check.py in UFT_Receipt_Bundle_v0_3_4.zip; The Theory of Everything, v10 rev b, register entry d_pval (parameter values); Clear Onyx — Gauge & Matter Laboratory v0.5.8]` | The Theory of Everything keeps parameter values as a declared placement and computes no mass; the laboratory takes the three numbers as inputs |
| Geodesic deviation: the relative acceleration of two nearby worldlines as a curvature term, read from a coframe | `APERTURE[new; searched: Unified Field Theory v0.3.4, whole text; The Theory of Everything, v10 rev b; Gravity Light, Memory Motion, Time Scope and Horizon Silence, Four Dual Forms package v0.3; Suture Field v0.1; Suture Field Dynamics v0.1; Infinity One Zero Lift, working edition 0.2]` | Searched by text for geodesic deviation, Jacobi field and tidal; the only match is Jacobi coordinates in a reduction of the three-body problem in The Theory of Everything |
| The Dirac, Higgs and gauge stress as the source in $G_{\mu\nu}+\Lambda g_{\mu\nu}=\kappa T_{\mu\nu}$, in the root frame, and the self-sourced Einstein–Maxwell–Dirac system | `APERTURE[new; searched: Unified Field Theory v0.3.4, §3.6 and §8.3 rows O-22, O-25 and O-14]` | There the ordinary metric Dirac stress is `EXTERNAL[standard]` and ready to import, and the descent to the root frame is not constructed. Row O-25 carries `UNSEARCHED[O-25]` there |
| An entropy of the read (R) of this paper: a measure $\mu$ on the fibre of $\Pi\mapsto(g,f)$ | `APERTURE[new; searched: Coarse-Grained Entropy and Exterior Records v0.1; The Theory of Everything, v10 rev b; Unified Field Theory v0.3.4, §9.5]` | The fibre contains the whole boost orbit and is not compact, so the multiplicity of the carried definition needs a measure that is supplied, not found. The same boundary is carried in §3.3 |
| The contraction of a group of reads under a common source, as a statement about the Hilbert distance of the orbit | `APERTURE[new; searched: the four papers of Four Dual Forms; Suture Field v0.1; Suture Field Dynamics v0.1; Infinity One Zero Lift, working edition 0.2]` | The cross-ratio is carried (§3.1); no contraction coefficient appears in any paper searched |
| The delay of §2.4 as the cost of continuing a read | `APERTURE[new; searched: Gravity Light, Memory Motion, Time Scope and Horizon Silence, Four Dual Forms package v0.3; this paper]` | Horizon Silence has a stopping condition, not a cost |
| The ratio $\eta/\xi_{\rm lift}=\tfrac12$ (`CD:E14f`) read as the ratio of the Higgs mass to the vacuum value $v$, which is $\tfrac12$ exactly when $\lambda=\tfrac18$ in $m_h^2=2\lambda v^2$; and the mass read from the read weight (`CD:E01f`, `CD:E07c`) | `APERTURE[new; searched: Unified Field Theory v0.3.4, §5.3, §5.4 and §8.3, receipts U2:H03 and EH:E12; this paper]` | The quartic $\lambda$ and the Yukawa masses are inputs there (UFT I5, `EXTERNAL[measured]`). At tree level the measured $m_h/v$ is $0.5085$, so $\lambda=0.129$; no carrier from the read weight to either is in any paper searched |

### 3.3 Same relation, closed elsewhere

| Relation in this paper | Status | Handle |
|---|---|---|
| The chart $-\xi^2d\eta^2+d\xi^2$ with $\xi^2=z^{\mathsf T}Gz$ and $\eta=\tfrac12\ln(\alpha/\beta)$ in the null coordinates of $S$ on the right wedge | `CARRIED[The Theory of Everything, v10 rev b, Appendix A.10, Single carriage and the lattice readers, paragraph Null coordinates and the kept amplitude; author-held rev b (§3.0); rev a shelved at papers/theory-of-everything/v10/]` | Exact identity, replayed here at `CD:E14a`–`c` |
| The signature $(3,1)$ of $G\oplus I_2$ | `CARRIED[The Theory of Everything, v10 rev b, Appendix A.1, The tangent plane; author-held rev b (§3.0); rev a shelved at papers/theory-of-everything/v10/]` and `CARRIED[Gravity Light — Metric invariance and fixed null directions, Four Dual Forms package v0.3, GL.11; papers/four-dual-forms/pdf/01_gravity_light.pdf]` | |
| The read (R) as a coframe map | `CARRIED[Suture Field — Solder flux and metric g, v0.1, SF.0, SF.15 and SF.29; papers/suture-field/pdf/05_suture_field.pdf]` | Same form, with $(\widehat\eta,\widehat C)$ and the carrier dimension of that paper |
| Equal reads iff the coframes differ by an element of the common stabilizer $\mathrm{Stab}(\widehat\eta,\widehat C)=O(G)\times SO(2)$; the coframes and the changes between them form a groupoid equivalent to the set of reads | `CARRIED[Unified Field Theory v0.3.4, §1.3.1 and §9.1, receipts U2:C04 and U2:K01; Zenodo doi 10.5281/zenodo.24842498 (§3.0)]` | Published (§3.0). This paper replays the boost factor as read-invisible at `CD:E05c`; the full group and the classification are carried |
| The fibre of the read $\Pi\mapsto(g,f)$ is a torsor of the stabilizer; its boost factor is noncompact, so it carries no nonzero finite invariant measure | `CARRIED[Unified Field Theory v0.3.4, §9.5; Zenodo doi 10.5281/zenodo.24842498 (§3.0)]` | Published (§3.0). There the entropy of a read is typed as an aperture, and the aperture stays new in §3.2 |

---

## Lineage

Einstein gave the relativity principle of 1905; in 1907 the hypothesis, the clock argument and the first words on light with which this edition begins; in 1911 the weight of energy, the speed of light as a function of the potential and the first number for deflection; and in 1915 the doubled number. Riemann gave the local coordinates in which the connection vanishes at a point, and with them the statement that curvature is what remains. Minkowski gave the plane in which a boost is a hyperbolic rotation and a worldline of constant acceleration is a hyperbola. Born named hyperbolic motion and gave its rigid form, the family of static lines of §1.4. Rindler wrote the adapted chart in the form that now carries his name. Pound and Rebka measured the sign: gamma rays rising in the Earth's field arrive lower in frequency, and falling ones higher. Shapiro proposed the echo delay as a test, and Krauss and Tremaine and Longo found the same delay for photons and neutrinos from a supernova. Pontecorvo proposed oscillation, Maki, Nakagawa and Sakata the mixing of flavours, and Weinberg the operator that gives a neutrino a mass without a new particle. The root plane adds only the integer matrices in which each step above is an identity.

---

## Appendix A. Receipts

The bundle is the three files

    Continuum_Dynamics.md
    cd_check.py
    CD_SHA256SUMS

`cd_check.py` runs the root-plane and Einstein relations symbolically (`CD:R01`–`R02`, `CD:E01`–`E14`), reads the paper for its text gates (`CD:P01`–`P14`), verifies `CD_SHA256SUMS` (`CD:M01`) and checks that the bundle root holds exactly these three files (`CD:M02`).

Run in the bundle directory: `python3 -I cd_check.py Continuum_Dynamics.md` and `sha256sum -c CD_SHA256SUMS`.

Result: 91 checks, 0 fail (75 relations `CD:R` and `CD:E`, 14 paper gates, 2 bundle gates).

## References

1. Albert Einstein. "Zur Elektrodynamik bewegter Körper" (On the Electrodynamics of Moving Bodies). *Annalen der Physik* 17 (1905): 891–921. "Über das Relativitätsprinzip und die aus demselben gezogenen Folgerungen" (On the Relativity Principle and the Conclusions Drawn from It). *Jahrbuch der Radioaktivität und Elektronik* 4 (1907): 411–462; corrections, 5 (1908): 98–99. "Über den Einfluß der Schwerkraft auf die Ausbreitung des Lichtes" (On the Influence of Gravitation on the Propagation of Light). *Annalen der Physik* 35 (1911): 898–908. "Erklärung der Perihelbewegung des Merkur aus der allgemeinen Relativitätstheorie" (Explanation of the Perihelion Motion of Mercury from the General Theory of Relativity). *Sitzungsberichte der Königlich Preußischen Akademie der Wissenschaften* (1915): 831–839.

2. Hermann Minkowski. "Raum und Zeit" (Space and Time), lecture of 1908. *Jahresbericht der Deutschen Mathematiker-Vereinigung* 18 (1909): 75–88.

3. Max Born. "Die Theorie des starren Elektrons in der Kinematik des Relativitätsprinzips" (The Theory of the Rigid Electron in the Kinematics of the Principle of Relativity). *Annalen der Physik* 30 (1909): 1–56.

4. Wolfgang Rindler. "Kruskal Space and the Uniformly Accelerated Frame." *American Journal of Physics* 34 (1966): 1174.

5. Robert V. Pound and Glen A. Rebka Jr. "Apparent Weight of Photons." *Physical Review Letters* 4 (1960): 337.

6. Bernhard Riemann. "Über die Hypothesen, welche der Geometrie zu Grunde liegen" (On the Hypotheses Which Lie at the Foundations of Geometry), lecture of 1854. *Abhandlungen der Königlichen Gesellschaft der Wissenschaften zu Göttingen* 13 (1868): 133–152.

7. Irwin I. Shapiro. "Fourth Test of General Relativity." *Physical Review Letters* 13 (1964): 789–791.

8. Bruno Pontecorvo. "Mesonium and Antimesonium" (in Russian). *Zhurnal Eksperimental'noi i Teoreticheskoi Fiziki* 33 (1957): 549.

9. Ziro Maki, Masami Nakagawa and Shoichi Sakata. "Remarks on the Unified Model of Elementary Particles." *Progress of Theoretical Physics* 28 (1962): 870–880.

10. Steven Weinberg. "Baryon- and Lepton-Nonconserving Processes." *Physical Review Letters* 43 (1979): 1566–1570.

11. Lawrence M. Krauss and Scott Tremaine. "Test of the Weak Equivalence Principle for Neutrinos and Photons." *Physical Review Letters* 60 (1988): 176.

12. Michael J. Longo. "New Precision Tests of the Einstein Equivalence Principle from SN1987A." *Physical Review Letters* 60 (1988): 173–175.
