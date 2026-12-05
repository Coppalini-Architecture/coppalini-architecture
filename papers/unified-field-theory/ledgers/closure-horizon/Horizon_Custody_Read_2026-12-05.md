# Horizon Custody Read — ledger, 5 December 2026

Script: `horizon_custody_check.py`, sha256 `0fdcc5603abee8e815fe1432bae0f9d99f197c3080d7e90d7d8ece3dcbafdc04`, 24 checks, 0 fail (`python3 -I horizon_custody_check.py DIR`; needs sympy).

Root: Unified Field Theory v4.1, §1.6, §1.9, §9.3.2 (`MFS:F06–F09`, `MIN:P01–P08`, `RTC:T07–T09`); `papers/unified-field-theory/v4.1/`, sha256 `4837749b…`.
Records read: `UFT_Closure_Horizon_2026-12-05.md` `4dae52f9…`; `linear_infinity_recovery_check.py` `8b4c6265…` (45 pass, replayed here); `Linear_Infinity_Recovery_Receipt.json` `01ec94b8…`; `theta_contact_bridge_check.py` `1937112f…` (28 pass, replayed here); `Theta_Contact_Bridge_Read_2026-12-05.md` `b0973abf…`; `Theta_Contact_Bridge_Receipt.json` `7aceecaa…`. Canonical source: `papers/LINEAR_INFINITY_CANONICAL_v0_1.pdf` `16b6bd00…`.

## Entries

| Entry | Status | Exact result | Source | Check |
|---|---|---|---|---|
| HC01 | `EXACT` | In the chart $z=(\Phi w+\Psi)/(w+1)$, $\Lambda=\log\Phi+\ln\lvert w\rvert$, the boost $L(z)=(3z+1)/(z+2)$ satisfies $w(Lz)=\Phi^2w(z)$ as an identity of rational functions over $\mathbb Q(\sqrt5)$, so $\Lambda$ advances by $T=2\log\Phi$. The mirror $H(z)=(-2\bar z+1)/(\bar z+2)$ satisfies $\lvert w(Hz)\rvert\,\lvert w(z)\rvert=\Phi^{-2}$, so $\Lambda(Hz)=-\Lambda(z)$, and $\Lambda(HLz)=-\Lambda(z)-T$ follows by composition. At $z=i$: $w=i/\Phi$, $\Lambda=0$, and $H$ fixes $i$. | UFT v4.1 §1.6 (`MFS:F06–F09`); Linear Infinity v0.1 chart | HZ06, HZ07, HZ09 |
| HC02 | `EXACT` | $Q(z)=(z+1)/z$ satisfies $w(Qz)=-\Phi^2w(z)$: the mirror advances $\Lambda$ by $2\log\Phi$ and carries the sign $-1$. $Q^2=L$ is the sign-free case of HC01. | this record | HZ08 |
| HC03 | `EXACT` | For $n=-4,\dots,4$, $w(L^nz)=\Phi^{2n}w(z)$; $L^n\ne$ the identity for $n\ne0$; the nine dilations are distinct. The deck group of the lift is $\mathbb Z$ with period $T=2\log\Phi$. A changed dilation ($\Phi$ for $\Phi^2$) and a changed boost entry each fail. | Linear Infinity v0.1 quotient-lift | HZ10–HZ13 |
| HC04 | `EXACT` | $\operatorname{tr}L=\Phi+\Phi^{-1}=\sqrt5$; $\cosh(2\log\Phi)=\tfrac32$; $(\Phi+\Phi^{-1})^2=5=-\det G$. For symmetric $Q$ with $\det Q=-1$ and eigenvalue $\lambda$: $(\operatorname{tr}Q)^2+4=(\lambda+\lambda^{-1})^2=4\cosh^2(\log\lambda)$. The §1.9 value $-\det G$ on $b=c$ is $4\cosh^2$ of the rapidity; the infinite-order minimum 5 is the rapidity $\log\Phi$. | UFT v4.1 §1.9 (`MIN:P01–P08`), §1.6 | HZ14, HZ15 |
| HC05 | `EXACT` | $\jmath([m])=[274m]$ is well defined on $\mathbb Z/18$ with image $\{0,274\}$. $\operatorname{Hom}(\mathbb Z/18,\mathbb Z/548)=\{0,\jmath\}$. $\mathbb Z/548\to\mathbb Z/274$ has no homomorphic section; $\mathbb Z/18\to\mathbb Z/9$ has one. A group map from the wheel carries the sign character and no position. Second implementation of the Theta receipt's `BRIDGE-01–04`, `CLASSIFY-01`, `EXTENSION-01`, `EXTENSION-03`. | Theta Contact Bridge Read; UFT v4.1 §9.3.2 (`RTC:T07–T09`) | HZ16–HZ19 |
| HC06 | `EXACT` | Custody: the six sources and scripts above match their pinned hashes; the Linear Infinity replay passes 45/0 and the Theta replay 28/0 from the files in this folder and the repo. | this record | HZ01–HZ05 |

## Typed boundaries

| Boundary | Status |
|---|---|
| Linear Infinity recovery `LIFT-01` and `LIFT-02`. | `LIFT-01` is the comparison `2 == 2`; `LIFT-02` is the membership `1 in set(range(-1,2))`. Neither reads the chart or the matrices. The quotient-lift content is carried by HC01 and HC03. The script is the Codex file and stays as pinned; the 45 count includes these two. |
| Linear Infinity recovery `ROOT`, `WELD`, `CARRIAGE`. | Repeat identities already in the bundle (`U2:R01–R04`, `U2:R03`: $Q^2=Q+I=L_{2\log\Phi}$). New content of the replay: `CHART-01–03`, `LIFT`, `FINITE-01–06`. |
| Byte custody of the two JSON receipts. | They carry CRLF line ends. The repo's `.gitattributes` (`* text=auto`) rewrites them to LF and changes their hashes (`92af044e…`, `2ebb88db…`). This folder's `.gitattributes` (`* -text`) stores them byte-exact, so `01ec94b8…` and `7aceecaa…` verify from a clone. |
| Theta receipt custody. | Pinned to UFT v4.0 (`ee0f8615…`) and the Root-TT read (`63ebed10…`). This record binds the same facts to v4.1 (HZ04, HZ05). |
| UFT v4.1 §1.6 mark on the chart relations. | `CHART` at 25 seeded points. HC01 and HC03 give them exactly; the mark can read `EXACT [HZ06–HZ10]` at the next version. |
| The wheel-to-548 state map (v4.1 §9.3.2). | `APERTURE[new; searched: this edition §1.6 and §9.3.2]`, unchanged. HC05 fixes what it cannot be: not a group homomorphism that carries position. Its exit object names the preserved structure. |
| Closure-horizon row `Q-02` (`UFT-v4-K01`). | The historical `check_uft.py` `fa087280…` and `RESULTS.txt` `b3c5374e…` are not in the repo or the attached files. `papers/theory-of-everything/v11/source/receipt/` holds `check.py` `a17fbce2…` and `RESULTS.txt` `7a1d3c40…`, a different record. `APERTURE[new; searched: Coppalini-Architecture repo (main, uft-v4-1, cd-v0-5-6, ledger branches); UFT_CD_Refusal_Kit.zip; uploads of 5 December 2026]`. |
| Physical overlap $\beta_{\rm TT}$ (`TTB-01`). | `OPEN-OVERLAP[Ultraviolet Fixed-Point Closure: Gaussian Carrier and Minimum TT Reader v0.6, 25 September 2026, §9 and §11]`. Nothing here changes it. |

## Depends on

UFT v4.1 §1.6, §1.9, §9.3.2; Linear Infinity v0.1; Theta Contact Bridge Read; Root-TT Contact Adapter Read `63ebed10…`; Closure Horizon rows Q-01, Q-02, R-02.
