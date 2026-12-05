# Theta Contact Bridge Read

**Record date:** 5 December 2026  
**UFT v4.0 source:** SHA-256 `ee0f8615701f84aa16f0b4235c0ee0684a7a3b17d84f85b658324649a530901f`  
**Root-TT contact read:** SHA-256 `63ebed10ec26637246f68e41338de612420fd3e470181829d3a7d821f91239dc`

## Result

The minimum bridge between the oriented polarization lift and the finite time-address carrier is closed:

\[
\jmath:C_{18}=\mathbb Z/18\longrightarrow C_{548}=\mathbb Z/548,
\qquad
\jmath([m])=[274m].
\tag{TB}
\]

It carries exactly the common central mirror fiber. The larger carriers retain their own addresses. The attached checker replays 28 exact finite checks, including four mutation controls.

## Typed normal form

\[
\theta_\Sigma=\text{local }SO(2)\text{ stabilizer phase},
\qquad
0_X=\text{a fixed or zero condition on carrier }X,
\qquad
\Theta_n=\text{an occurrence-address field carried by a declared payload.}
\]

These are three offices.

### \(\theta_\Sigma\): local phase

On the coframe carrier,

\[
I_2\oplus e^{\theta_\Sigma C_1}\in\operatorname{Stab}(\widehat\eta,\widehat C),
\qquad
\operatorname{Stab}(\widehat\eta,\widehat C)\cong O(1,1)\times SO(2).
\]

This is the local stabilizer phase of UFT \S1.3. The root-plane turn

\[
U_\theta=\cos\theta\,I+\sin\theta\,C_1
\]

has a separate office: it keeps \(G\) exactly at \(\theta\in\pi\mathbb Z\), and its \(\pi\)-step is the coframe return of UFT \S7.1 and \S9.3.

### \(0_X\): carrier-local fixed or zero condition

`0` has an owner. The following rows retain distinct carriers.

| Condition | Carrier and present mark |
|---|---|
| \(f\wedge f=0\) | Exact identity of the rank-two/simple coframe sector, UFT \S1.2. |
| \(\Lambda_{\rm ax}=0\) | Axial chart coordinate of *Linear Infinity*. The subscript keeps it separate from cosmological \(\Lambda\) and \(\Lambda_e\). |
| \(\operatorname{Re}s=\tfrac12\) | Spectral-line condition at the `XI-01` spectral-map horizon. |
| \(\mathcal F_{\rm comp}=0\) | Component-field condition with its own source and carrier address. |
| \(c=0\) | Interval or transport condition with its own source and carrier address. |

This is a family of typed loci. A common fixed-set theorem begins with an explicit carrier map and a receipt for each member.

### \(\Theta_n\): occurrence-address contact field

UFT \S9.3.1 fixes the nonperiodic occurrence address:

\[
R_{n+1}=\operatorname{snoc}(R_n,r_n),
\qquad n=|R_n|.
\]

It retains repeated payloads at distinct positions. The finite carriers add bounded labels:

\[
\Theta_n=(n,m_n,a_n),
\qquad m_n\in C_{18},\quad a_n\in C_{548}.
\tag{\Theta}
\]

The parity tags retain separate owners until a state-map packet supplies their relation:

\[
\epsilon^{\rm rec}_n=[n]_2,
\qquad
\epsilon^{\rm wheel}_n=[m_n]_2.
\]

Here \(n\) carries full occurrence identity; \(a_n\) and \(m_n\) are finite labels. A candidate O-14 payload has the typed form

\[
r_n=(\Theta_n,x_n),
\]

where \(x_n\) carries declared local fields, currents, stress terms, and source data. The field content of \(x_n\) enters with O-22 and O-25.

## Finite mirror bridge

The oriented nine-ray lift is

\[
J_9(m)=U\!\left(\frac{11\pi m}{9}\right),
\qquad J_9(m+9)=-J_9(m),
\qquad J_9(m+18)=J_9(m).
\]

For the common two-fiber schema

\[
C_n=\mathbb Z/(2n),\qquad
\pi_n:C_n\to\mathbb Z/n,\qquad
\iota_n([m])=[-m],
\]

the two fixed pairs are

\[
\operatorname{Fix}(\iota_9)=\{0,9\}\subset C_{18},
\qquad
\operatorname{Fix}(\iota_{274})=\{0,274\}\subset C_{548}.
\]

The bridge has

\[
\ker\jmath=\{0,2,4,\ldots,16\}\cong C_9,
\qquad
\operatorname{im}\jmath=\{0,274\}\cong C_2,
\]

\[
\jmath(0)=0,\qquad \jmath(9)=274,
\qquad \jmath\circ\iota_9=\iota_{274}\circ\jmath=\jmath.
\]

Thus the ninth oriented-polarization step maps to the central time-address mirror point. It also carries the finite sign character:

\[
\jmath([m])=[274\,(m\bmod2)].
\]

The restriction is the central-fiber isomorphism

\[
\ker(C_{18}\to C_9)\xrightarrow[\cong]{\ \jmath\ }\ker(C_{548}\to C_{274}).
\]

## Boundary retained by the bridge

\[
\gcd(18,548)=2,\qquad \gcd(9,274)=1.
\]

Every homomorphism \(C_{18}\to C_{548}\) has image of order dividing two. The bridge is the unique nonzero one, and

\[
\pi_{274}\circ\jmath=0.
\]

The finite extensions have distinct form:

\[
0\to C_2\to C_{18}\to C_9\to0\quad\text{splits},
\qquad
0\to C_2\to C_{548}\to C_{274}\to0\quad\text{is cyclic and nonsplit}.
\]

The full nine-wheel position and general 548-address state retain separate carrier data. Their state map remains an aperture with its own preservation law.

The finite sign character \([m]\mapsto(-1)^m\) belongs to \(C_{18}\). For a homomorphism \(h:\mathbb R/(2\pi\mathbb Z)\to C_2\), every angle has a half-angle, so

\[
h([\theta])=h([\theta/2])^2=e.
\]

The local \(SO(2)\) phase thus has trivial \(C_2\) group character, while the oriented wheel retains its finite central sign.

The coframe return \((-I_2)\oplus I_2\) and spinor central lift \(-1\in\operatorname{Spin}^+(3,1)\) retain separate operator addresses. UFT \S9.3 assigns their identification to the Pin/Spin adapter aperture.

## Four interface updates

| ID | Interface | Present state | Exit object |
|---|---|---|---|
| `THETA-01` | Central mirror contact bridge | `CLOSED` | This read and its 28/0 finite receipt. |
| `O14-THETA` | Occurrence payload | `DECLARED ADAPTER` | A type for \(x_n\), transition/equation packet, O-22/O-25 source terms, and local solution or existence receipt. |
| `PIN-THETA` | Coframe/spin central relation | `APERTURE` | Pin/Spin contact-orientation adapter. |
| `THETA-LOCAL` | Chiral phase gate and stress descent | `GATE / HORIZON` | `CHIRAL-01`, `O22-01`, and `O25-01`. |

## Manuscript placement

The durable manuscript location is UFT \S9.3: \(\Theta_n\) is a downstream record adapter of the coframe read (R). Section \S0 can carry the three-line namespace dictionary and point to \S9.3. This read is the source-pinned addendum for that insertion.
