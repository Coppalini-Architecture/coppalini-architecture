# TT Reader Root Read — ledger, 4 December 2026

Script: `tt_reader_check.py`, sha256 `804ea3a1cec614e0b9fa6fb62260555320dc80ceabac94a92880ad1fb1cac2a5`, 14 checks, 0 fail (`python3 -I tt_reader_check.py`; needs sympy).

Source of the finite reader: Ultraviolet Fixed-Point Closure: Gaussian Carrier and Minimum TT Reader v0.6, 25 September 2026, §10; `papers/Ultraviolet_Fixed_Point_Closure_Minimum_TT_Reader_v0_6 (1).md`.
Root: Unified Field Theory v4.0, §1.1 (`U2:R01–R04`); Zenodo 10.5281/zenodo.24848425; `papers/unified-field-theory/v4.0/`.

## Entries

| Entry | Status | Exact result | Check |
|---|---|---|---|
| TT01 | `EXACT` | On $r=(1,-\mathrm i)^{\mathsf T}/\sqrt2$ in the complexified root plane, $(r,Hr)$ is an orthonormal basis, and in it $H=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, $S=\begin{pmatrix}0&-\mathrm i\\ \mathrm i&0\end{pmatrix}$. These are the matrices of $Q_+$ and $Q_\times$ on $(\lvert1,1\rangle,\lvert1,-1\rangle)$ in UV §10, with $Q_+=L_x^2-L_y^2$ and $Q_\times=L_xL_y+L_yL_x$ built from the spin-1 ladder operators. | H, S in (r,Hr); Q+, Qx |
| TT02 | `EXACT` | $\langle H\rangle_r=\langle S\rangle_r=0$, $\langle HS\rangle_r=+\mathrm i$, $\langle SH\rangle_r=-\mathrm i$. UV §10 gives $\langle Q_+\rangle=\langle Q_\times\rangle=0$, symmetrized covariance $\delta_{AB}$ and $\langle Q_AQ_B\rangle_c=\delta_{AB}+\mathrm i\varepsilon_{AB}$ on $\lvert1,1\rangle$; both replay. $[H,S]=2C_1$ and $HS=C_1$. | expectations; UV §10 replay |
| TT03 | `EXACT` | For a real unit vector $u$ at angle $t$, $2uu^{\mathsf T}-I=\cos2t\,\mathrm{diag}(1,-1)+\sin2t\begin{pmatrix}0&1\\1&0\end{pmatrix}$. A turn of $u$ through $\pi$ reverses $u$ and returns the tensor. $H$ and $S$ are real symmetric and traceless and independent, so they span the traceless symmetric $2\times2$ matrices (checked here; the same statement is in the Mercy read, `Mercy_Contact_Read_2026-12-05.md` `c4b5e4d2…`, not in this container). | span; half-turn tensor |
| TT04 | `EXACT` | For $v_0\ne0$ real and $v_m=(-1)^mU(2\pi m/9)v_0$, $U(\theta)=\cos\theta\,I+\sin\theta\,C_1$: $v_{m+9}=-v_m$ and $v_{m+18}=v_m$. At $m=9$ the line returns and the vector reverses. The line of $v_m$ is the line of $U(2\pi m/9)v_0$. Exact from $U(a)U(b)=U(a+b)$ and $U(2\pi)=I$; the script confirms $m=0,\dots,17$ to 60 digits for $v_0=(3,4)/5$. | lift |

## Typed from the user's statement

- The Mercy checker `mercy_contact_check.py` `b2ff2df6…` matches its recorded hash and passes 9/9 (the user's check; the file is not in this container, so the 9/9 is not replayed here).
- The lift TT04 is the finite-orbit map that row M06 of `Mercy_Contact_Read_2026-12-05.md` `c4b5e4d2…` left open. Row M06 is as the user states it; that ledger is not in this container.

## Boundaries

| Boundary | Mark |
|---|---|
| Physical overlap: whether the packet $\mathfrak P_{\rm TT}$ excites the polarization, $\beta_{\rm TT}\ne0$ | `OPEN-OVERLAP[Ultraviolet Fixed-Point Closure: Gaussian Carrier and Minimum TT Reader v0.6, 25 September 2026, §9 and §11; papers/Ultraviolet_Fixed_Point_Closure_Minimum_TT_Reader_v0_6 (1).md]`, unchanged. The finite algebra named in UFT v4.0 §8.3 (TT boundary overlap row) is now checked on the root side (TT01–TT02). |
| Transport from the root plane into the charged-lepton flavor basis | `APERTURE[new; searched: Unified Field Theory v4.0, §5.8 and §8.3 row O-27; Orientation Handle 5 December 2026, §4]`. The root has an explicit transport into the finite polarization reader (TT01); the flavor-basis step is not constructed. |
| The general map between the $\mathbb Z/18\to\mathbb Z/9$ orientation cover and the $\mathbb R^2\setminus\{0\}\to P(V)$ antipode cover | `APERTURE[new; searched: Unified Field Theory v4.0; Orientation Handle 5 December 2026, §4]`. TT04 gives the map on the orbit: $m\mapsto v_m$ sends $m\mapsto m+9$ to $v\mapsto-v$. |

## Depends on

UFT v4.0 `U2:R01–R04`; UV §10 of the paper named above.
