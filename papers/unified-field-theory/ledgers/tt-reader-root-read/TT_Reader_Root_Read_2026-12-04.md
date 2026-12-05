# TT Reader Root Read — ledger, 4 December 2026

Script: `tt_reader_check.py`, sha256 `3462dcc00bce3dd34badcfa00f0a3508e66dbdb8628840a7f36a50e3ecd6d535`, 19 checks, 0 fail (`python3 -I tt_reader_check.py`; needs sympy).

Source of the finite reader: Ultraviolet Fixed-Point Closure: Gaussian Carrier and Minimum TT Reader v0.6, 25 September 2026, §10; `papers/Ultraviolet_Fixed_Point_Closure_Minimum_TT_Reader_v0_6 (1).md`.
Root: Unified Field Theory v4.0, §1.1 (`U2:R01–R04`); Zenodo 10.5281/zenodo.24848425; `papers/unified-field-theory/v4.0/`.

## Entries

| Entry | Status | Exact result | Check |
|---|---|---|---|
| TT01 | `EXACT` | On $r=(1,-\mathrm i)^{\mathsf T}/\sqrt2$ in the complexified root plane, $(r,Hr)$ is an orthonormal basis, and in it $H=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, $S=\begin{pmatrix}0&-\mathrm i\\ \mathrm i&0\end{pmatrix}$. These are the matrices of $Q_+$ and $Q_\times$ on $(\lvert1,1\rangle,\lvert1,-1\rangle)$ in UV §10, with $Q_+=L_x^2-L_y^2$ and $Q_\times=L_xL_y+L_yL_x$ built from the spin-1 ladder operators. | H, S in (r,Hr); Q+, Qx |
| TT02 | `EXACT` | $\langle H\rangle_r=\langle S\rangle_r=0$, $\langle HS\rangle_r=+\mathrm i$, $\langle SH\rangle_r=-\mathrm i$. UV §10 gives $\langle Q_+\rangle=\langle Q_\times\rangle=0$, symmetrized covariance $\delta_{AB}$ and $\langle Q_AQ_B\rangle_c=\delta_{AB}+\mathrm i\varepsilon_{AB}$ on $\lvert1,1\rangle$; both replay. $[H,S]=2C_1$ and $HS=C_1$. | expectations; UV §10 replay |
| TT03 | `EXACT` | For a real unit vector $u$ at angle $t$, $2uu^{\mathsf T}-I=\cos2t\,\mathrm{diag}(1,-1)+\sin2t\begin{pmatrix}0&1\\1&0\end{pmatrix}$. A turn of $u$ through $\pi$ reverses $u$ and returns the tensor. $H$ and $S$ are real symmetric and traceless and independent, so they span the traceless symmetric $2\times2$ matrices (checked here; the same statement is in the Mercy read, `Mercy_Contact_Read_2026-12-05.md` `c4b5e4d2…`, not in this container). | span; half-turn tensor |
| TT04 | `EXACT` | For $v_0\ne0$ real and $v_m=(-1)^mU(2\pi m/9)v_0$, $U(\theta)=\cos\theta\,I+\sin\theta\,C_1$: $v_{m+9}=-v_m$ and $v_{m+18}=v_m$. At $m=9$ the line returns and the vector reverses. The line of $v_m$ is the line of $U(2\pi m/9)v_0$. Exact from $U(a)U(b)=U(a+b)$ and $U(2\pi)=I$; the script confirms $m=0,\dots,17$ to 60 digits for $v_0=(3,4)/5$. | lift |
| TT05 | `EXACT` | The operators named in UV §8 are realized on span{H,S}, with $X=aH+bS$. The map $X\mapsto U(\alpha)^{\mathsf T}XU(\alpha)$ is $R(\alpha)=\cos2\alpha\,I-\sin2\alpha\,C_{\rm TT}$ on $(a,b)$, so $R(\alpha)=e^{-2\alpha C_{\rm TT}}$ with $C_{\rm TT}^2=-I$ and $R(\pi)=I$; this is $D_{\rm TT}(\alpha)$ of UV §8 and the rotation law of Mercy row M04. The map $X\mapsto HXH$ is $(a,b)\mapsto(a,-b)$: $H_{\rm TT}^2=I$ and $H_{\rm TT}C_{\rm TT}H_{\rm TT}=-C_{\rm TT}$. $\Pi_{\pm2}=\tfrac12(I\mp\mathrm iC_{\rm TT})$ are complementary rank-one projectors, exchanged by $H_{\rm TT}$. On the root plane, $C_1r=\mathrm i\,r$ and $C_1Hr=-\mathrm i\,Hr$. | TT05a–d |
| TT06 | `EXACT` | Along the oriented return of Mercy row M06, $(k,o)\mapsto(k+1\bmod 9,-o)$ from $(0,+1)$, the lift of TT04 satisfies $v_m=o_m\,U(2\pi k_m/9)\,v_0$ with $o_m=(-1)^m$, $m=0,\dots,36$; at $m=9$, $(k,o)=(0,-1)$. The orientation of M06 is the sign $(-1)^m$ of the lift. | TT06 |

## Replayed and typed from the user's statement

- `mercy_contact_check.py` `b2ff2df6a044456c7aabf57bfdf098ee073efe7af819d305780fe9086dc9bc84` replays 9 of 9 (M01–M08, M04b) in this thread, and `overlap_half_check.py` `2542bb39b8568d2a038022392f8c8d321551ea832c6ac086abf228914a2bfe62` replays 11 of 11.
- TT04 and TT06 give the finite-orbit map between the ℤ/18 oriented return (row M06 of `Mercy_Contact_Read_2026-12-05.md` `c4b5e4d2beb0e184e901c3ba0cfadc5ba39622643cc5be3462fae80f62ad8d18`) and $\mathbb R^2\setminus\{0\}$: it sends $m\mapsto m+9$ to $v\mapsto-v$. The user's reading is that this supplies the map row M06 left open.
- The Mercy read §3 types "whether $[H,S]=2C_1$ is the finite helicity algebra of the boundary carrier" as an aperture with the v0.6 text unseen. With the v0.6 text read, TT01–TT02 and TT05 close it in the explicit basis and state. The physical overlap below stays open.

## Boundaries

| Boundary | Mark |
|---|---|
| Physical overlap: whether the packet $\mathfrak P_{\rm TT}$ excites the polarization, $\beta_{\rm TT}\ne0$ | `OPEN-OVERLAP[Ultraviolet Fixed-Point Closure: Gaussian Carrier and Minimum TT Reader v0.6, 25 September 2026, §9 and §11; papers/Ultraviolet_Fixed_Point_Closure_Minimum_TT_Reader_v0_6 (1).md]`, unchanged. The finite algebra named in UFT v4.0 §8.3 (TT boundary overlap row) is now checked on the root side (TT01–TT02). |
| Transport from the root plane into the charged-lepton flavor basis | `APERTURE[new; searched: Unified Field Theory v4.0, §5.8 and §8.3 row O-27; Orientation Handle 5 December 2026, §4]`. The root has an explicit transport into the finite polarization reader (TT01); the flavor-basis step is not constructed. |
| Contact Recognition's positive-residue test and UV §8 | Same statement at the level of the text. `Contact_Recognition_Continuum.pdf` (sha256 `29477d138fbf51604eec38a168e4f4e755bd0041316a94160b3c4e51294715fb`), State 7 (printed p.9): $\mathrm{Spin2}^+$ holds iff $W_2[P_{\rm phys}]=Z_h^{-1}\Pi^{(2)}$ with $Z_h\in(0,\infty)$. UV §8 under IF-PAR: $W_{\rm TT}=Z_h^{-1}\Pi^{(2)}_{\rm TT}$ with $Z_h^{-1}=12\beta_{\rm TT}^2/\alpha_{\rm ref}$, positive iff $\beta_{\rm TT}\ne0$. UV adds IF-REF, IF-ROT and IF-PAR. This is a read of the two texts, not a receipt. |
| The general map between the $\mathbb Z/18\to\mathbb Z/9$ orientation cover and the $\mathbb R^2\setminus\{0\}\to P(V)$ antipode cover | `APERTURE[new; searched: Unified Field Theory v4.0; Orientation Handle 5 December 2026, §4]`. TT04 gives the map on the orbit: $m\mapsto v_m$ sends $m\mapsto m+9$ to $v\mapsto-v$. |

## Depends on

UFT v4.0 `U2:R01–R04`; UV §10 of the paper named above.
