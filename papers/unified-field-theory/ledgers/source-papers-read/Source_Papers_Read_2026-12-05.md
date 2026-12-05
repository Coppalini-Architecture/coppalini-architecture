# Source Papers Read — ledger, 5 December 2026

Script: `source_reads_check.py`, sha256 `709879712d88bd98a3b817824c51c1a61f6b0218e94b9f1ff61488cadc4d6ac1`, 28 checks, 0 fail (`python3 -I source_reads_check.py`; needs sympy and mpmath).

Root: Unified Field Theory v4.0, §1.1 (`U2:R01–R04`); Zenodo 10.5281/zenodo.24848425; `papers/unified-field-theory/v4.0/`.
Companion ledgers: `TT_Reader_Root_Read_2026-12-04.md` (branch `ledger-tt-reader-root-read`, commit a0aaed9, script `3462dcc0…`); `Mercy_Contact_Read_2026-12-05.md` `c4b5e4d2beb0e184e901c3ba0cfadc5ba39622643cc5be3462fae80f62ad8d18`; `Overlap_Half_Read_2026-12-04.md`.

## Sources read

| Source | Address |
|---|---|
| The Miracle of Mercy, 18 July 2026, one page | sha256 `87759a87da93c8573d931a347b947bb3d8c3591d0fd67ea0cae229e253d42280` (matches the hash pinned in the Mercy ledger) |
| Closed Return and Critical-Seam Fixation, Draft 0.3, 21 July 2026 | sha256 `a52960ad2020b01735942b35697f7d07f10f0ab09b0bc212b98a2031b886541b` |
| Infinity One Zero Lift, working edition 0.2, 11 November 2026 | sha256 `2eb77b7405b6269a772ff119127cd0027df69030101e898819d38ef73849b8e0` |
| Ultraviolet Fixed-Point Closure: Gaussian Carrier and Minimum TT Reader v0.6, 25 September 2026 | sha256 `65fe6d1d0f487e7f37e2cde9c6c2f9d70abd1fc5e2a44199fe5300b77d337f76` |
| The Color–QCD Seam, v0.1, 20 August 2026 | sha256 `f96ac5a1bc0aaef64c061f3b97dc68ca8c1f3a0e2060168e4200798de0181550` |
| The Non-Abelian Holonomy Carrier, v0.1, 20 August 2026 | sha256 `2be4730f1b16d219e14e58bfb32c5ca0b57203d3ae5e7dd52c262740511e3ca1` |
| The Standard Model Trunk, v0.1 | sha256 `39edffcb2d84d9202b7b90dc7b93a1ae19509bed01e187f29054fc55cef53518` |
| The Standard Model as Constrained Dynamics, v0.2, 21 August 2026 | sha256 `be9bdc9c7cc97515fa620ed458223c6d098c9f77cc2f0b99811783df98a8a69a` |
| QFT + Standard Model + Electroweak + QCD: Field-Source Ownership, v0.1, 28 August 2026 | sha256 `7354420f3924fed4ab30f46b9ac1d538e276ce75e466bed72e4fb6811d7b2129` |
| The 28-Seam Color-Bracket Adapter, v0.1 | sha256 `541cdac3555b93f8a25b5e8ba60eca29def880b27879986321688a46306156ae`; audit `color_bracket_adapter_audit.py` `9c295d89792ec71d7f923cf1a865f69a8aaf2fc086366a12b6963857aa8aac54` (replayed here: 11 checks pass, rank 8, kernel 20) |
| The Neutron Beta-Decay Cross-Sector Receipt, v0.1, 20 August 2026 | sha256 `97e1da09822938ee06bbdb63fcdbf85d0d48fddf49ac4321a88ee59f02c10c74` (read; no row of this ledger depends on it) |
| Exact Constraint Certificates in Standard-Model Gauge Structure (.tex) | sha256 `b3126f09d3070fbee9c51b020b8d6ae8b1ee9d9c2e161ce43bb0a4f2568fb17a` (read; no row of this ledger depends on it) |

## Entries

| Entry | Status | Exact result | Source | Check |
|---|---|---|---|---|
| SR01 | `EXACT` | $U(\pi)=-I$; $U(\pi)^{\mathsf T}IU(\pi)=I$; $U(\pi)^{\mathsf T}GU(\pi)=G$ with $G=\begin{pmatrix}-2&1\\1&2\end{pmatrix}$; $U(\pi)-I=-2I\ne0$; $I+U(\pi)=0$. These are rows M01, M02, M03 and M07 of the Mercy ledger, now read against the paper itself. | Mercy, §1–4 | SR01a–c |
| SR02 | `EXACT` | With $P=\begin{pmatrix}1&2+\sqrt5\\0&\sqrt5\end{pmatrix}$: $PHP^{-1}=M=\begin{pmatrix}1&0\\1&-1\end{pmatrix}$, $M^2=I$, $\det M=-1$; $L_M=PL_{\rm ax}P^{-1}$ and $ML_MM=L_M^{-1}$; $G_M=P^{-\mathsf T}GP^{-1}$ and $L_M^{\mathsf T}G_ML_M=G_M$. The fixed addresses $[0:1]$ and $[2:1]$ of $R(x)=x/(x-1)$ are the images of the $H$-eigenlines, with eigenvalues $-1$ and $+1$. Each $H$-eigenline meets each $S$-eigenline at angle $\pi/4$ ($\cos^2=\tfrac12$). | IOZL Prop. 2, Prop. 3 and eq. (columns) | SR02a–e |
| SR03 | `EXACT` | $U=\mathrm iM$ has $U^2=-I$, $U^4=I$ and $U=ZC_1Z^{-1}$ with $Z=\begin{pmatrix}1&\mathrm i\\0&\mathrm i\end{pmatrix}$; $K=(Z^{-1})^\dagger Z^{-1}=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}$ is positive definite and $U^\dagger KU=K$. $\mathrm iH$ and $C_1$ have the same characteristic polynomial, spectrum $\{\mathrm i,-\mathrm i\}$. | IOZL §2 | SR03a–c |
| SR04 | `EXACT` | For unit $m,r\in\mathbb R^2$ with $a=m^{\mathsf T}r$, $D=mr^{\mathsf T}-rm^{\mathsf T}$: $r=am+D^{\mathsf T}m$ and $a^2+D_{12}^2=1$. For $r=U(\theta)m$: $(a,D_{12})=(\cos\theta,\sin\theta)$. At $\theta=\pi$: $D=0$, $a=-1$; at $\theta=0$: $D=0$, $a=+1$. The projective read identifies $r=\pm m$; the record separates them. This is Mercy memory/silence (SR01) in IOZL coordinates. | IOZL Thm 6, §7 | SR04a–b |
| SR05 | `EXACT` | $g=U(11\pi/9)$ has order exactly 18 and $g^9=-I$. For $v_0\ne0$, $v_m=g^mv_0=(-1)^mU(2\pi m/9)v_0$ ($m<36$, 60 digits for $v_0=(3,4)/5$). The 18 vectors are distinct, the lines are 9 distinct lines, and $[v_{m+9}]=[v_m]$. The record $(a_m,D_m)$ of SR04 separates all 18. The square $\mathbb Z/18\to\mathbb Z/9$, $v\mapsto[v]$ commutes with $m\mapsto g^mv_0$ for every $v_0\ne0$. With $k=m\bmod9$ and $o=(-1)^m$ this is the oriented return of Mercy row M06. | TT04, TT06; Mercy row M06 | SR05a–c |
| SR06 | `EXACT` | The sign character $\chi(g^m)=(-1)^m$ on the orbit sends $-I$ to $-1$. Since $-I=U(\pi/2)^2$ with $U(\pi/2)\in SO(2)$, every homomorphism $SO(2)\to\mathbb Z/2$ sends $-I$ to $0$; so $\chi$ extends to no homomorphism on $SO(2)$. The orbit map of SR05 is a map of $\mathbb Z/2$-covers, not the restriction of a group map from $SO(2)$. | Closed Return Prop. 3.6 (divisibility argument), `CARRIED[Closed Return and Critical-Seam Fixation, Draft 0.3, 21 July 2026; sha256 a52960ad…]` | SR05d |
| SR07 | `EXACT` | $J(s)=1-\bar s$ has $J^2=\mathrm{id}$, $|s-J(s)|^2=(2\sigma-1)^2$, $\mathrm{Fix}(J)=\{\sigma=\tfrac12\}$. $J$ restricted to $\mathbb R$ is $p\mapsto1-p$ with the one real fixed value $\tfrac12$: the involution of Overlap row O03. The inclusion $\mathbb R\subset\mathbb C$ intertwines the two involutions. The identity $\xi(J(s))=\overline{\xi(s)}$ holds at five test points (60 digits). | Closed Return §4 | SR06a–c |
| SR08 | `EXACT` | Root compact frame $T_1=\Omega/2$, $T_2=\mathrm iH/2$, $T_3=\mathrm iS/2$ ($S=\Omega H$): $[T_a,T_b]=\varepsilon_{abc}T_c$, $-2\operatorname{tr}(T_aT_b)=\delta_{ab}$, and $[T_2,T_3]=T_1$ is $[H,S]=2C_1$. The finite helicity algebra of TT01–TT05 is this frame: $H,S$ are $2T_2/\mathrm i$ and $2T_3/\mathrm i$, $C_1=-\Omega$ is $-2T_1$. The device frame $S_a=-\mathrm i\sigma_a/2$ has the same structure constants. Ordered products of two involutions are mutually inverse: $HS=C_1$, $SH=C_1^{-1}$; $XH=-(I+\mathrm i\sigma_y)/\sqrt2$, $HX=(XH)^{-1}$. | `CARRIED[The Color–QCD Seam v0.1, §3, β_c; sha256 f96ac5a1…]`, `CARRIED[The Non-Abelian Holonomy Carrier v0.1, §4 and §6; sha256 2be4730f…]`, `CARRIED[The Standard Model Trunk v0.1, §13, β_c, β_W; sha256 39edffcb…]` | SR07a–d |
| SR08b | `EXACT` | IOZL's matchings $\mathsf M_a=\{\{\infty,a\}\}\cup\{\{a+b,a-b\}:b=1,2,3\}$, $a\in\mathbb Z/7$, are the rounds of `scanner_rounds()` in `color_bracket_adapter_audit.py`; the seven matchings partition the 28 edges of $K_8$ ($28=6+16+6$). | IOZL Prop. 5; Adapter §1.1, §5 | SR08 |
| SR09 | `EXACT` | The centralizer of $\{H,S\}$ in $M_2(\mathbb R)$ is the scalars. $\lVert R(\psi)HR(\psi)^{\mathsf T}-H\rVert_F^2=8\sin^2\psi$. Any transport of the root plane into a flavor plane is an isometry $\iota$; $\iota H\iota^{-1}$ and $\iota S\iota^{-1}$ keep the relations of SR08 and differ for each $\psi$ modulo $\pi$. The root fixes no member of this family. | this record | SR09a–c |

## Typed boundaries

| Boundary | Status |
|---|---|
| The map between $\mathbb Z/18\to\mathbb Z/9$ (Mercy M06) and $\mathbb R^2\setminus\{0\}\to P(V)$ (Mercy M01). | Given on every orbit by SR05, with every $v_0\neq0$. Neither source paper declares it; it is declared here as $m\mapsto g^mv_0$. A map from the whole of $SO(2)$ that restricts to the sign character does not exist (SR06). The Mercy ledger's `APERTURE[new; …]` on this row stays as dated; this entry carries the closure. |
| Whether $[H,S]=2C_1$ is the finite helicity algebra of the boundary carrier (Mercy ledger §3). | Closed in the explicit basis by TT01–TT05 and, as an algebra, by SR08. |
| The physical overlap $\beta_{\rm TT}\ne0$. | `OPEN-OVERLAP[Ultraviolet Fixed-Point Closure: Gaussian Carrier and Minimum TT Reader v0.6, 25 September 2026, §9 and §11; papers/Ultraviolet_Fixed_Point_Closure_Minimum_TT_Reader_v0_6 (1).md]`. Nothing in this record changes it. |
| Polarization $\mathfrak{su}(2)$ (SR08) and weak isospin $\mathfrak{su}(2)_L$. | The abstract algebra is the same; $\beta_W$ is a coordinate adapter (`CARRIED[Trunk v0.1, §13]`). Identifying the two as one physical algebra is typed Fold in `CARRIED[Field-Source Ownership v0.1, §XL; sha256 7354420f…]`. The polarization pair acts through the little-group $SO(2)$ with helicity $\pm2$; the weak triple acts on the left-chiral doublets. No identification is made here. |
| The zeta-plane map in Overlap row "same law on the zeta plane". | The involutions intertwine by the inclusion of SR07. A map carrying the overlap weight $p$ to zeros of $\xi$, or the spectrum of $x\mapsto1-x$ to $s\mapsto1-s$, is `APERTURE[new; searched: Closed Return Draft 0.3 §3.6 and §4; Infinity One Zero Lift 0.2; Unified Field Theory v4.0; Continuum Dynamics v0.5.5; Metric Mirror Symmetry / Riemann's i Machine, canonical edition 9 September 2026, §24]`. Closed Return Prop. 3.6 excludes a homomorphism $SO(2)\to\langle J\rangle$ and so excludes that route only. |
| Closed Return Draft 0.3, Prop. 4.2 and Remark 5.2 as printed ($\xi(J(s))=\xi(s)$ for every $s$). | Corrected form: $\xi(J(s))=\overline{\xi(s)}$ (SR07). The printed form holds where $\xi(s)$ is real, in particular on $\mathrm{Fix}(J)$. Theorem 5.3 uses only $d_J^2$ and is unchanged. |
| Overlap $\tfrac12$ and Continuum Dynamics $\eta/\xi_{\rm lift}=\tfrac12$. | No identity found in IOZL 0.2 or the Standard Model papers. `APERTURE[new; searched: Overlap_Half_Read_2026-12-04.md; Unified Field Theory v4.0; Continuum Dynamics v0.5.5, CD:E14f and §3.2; Infinity One Zero Lift 0.2; The Standard Model as Constrained Dynamics v0.2]`. |
| Row O-27: transport into the charged-lepton flavor basis, and $\theta_{23}$. | Refused as a construction. Selecting a member of the family in SR09 needs the Yukawa matrices and the neutrino mass operator. `CARRIED[The Standard Model Trunk v0.1, §9 (flavor is carried by matrices, not by the gauge algebra); sha256 39edffcb…]` types $Y_u,Y_d,Y_e$ as parameter inputs; `CARRIED[Field-Source Ownership v0.1, §XXXI; sha256 7354420f…]` types the neutrino mass mechanism as unselected. The data: `EXTERNAL[Esteban et al., NuFIT 6.0, JHEP 12 (2024) 216, arXiv:2410.05380]`. The neutrino carrier itself: `APERTURE[new; searched: Unified Field Theory v4.0 §5.8 and §8.3 row O-27; Continuum Dynamics v0.5.5 §3.2; The Standard Model Trunk v0.1; Field-Source Ownership v0.1]`. |
| The three 28s. | $\Lambda^2(E^*)$ for the 8-address window (IOZL), $\Delta_{28}=\Lambda^2(A_8^*)$ (Adapter), and the Standard Model bosonic degree count are equal as numbers. The first two are one carrier type with one scanner (SR08b). The third is Fold without an adapter (`CARRIED[Field-Source Ownership v0.1, §XVI, §XL]`). |

## Depends on

UFT v4.0 §1.1; TT01–TT06; Mercy rows M01–M08; Overlap rows O03, O08; Closed Return Draft 0.3 §3–§5; IOZL 0.2 §1–§7; Color–QCD Seam §3; Trunk §9, §13.
