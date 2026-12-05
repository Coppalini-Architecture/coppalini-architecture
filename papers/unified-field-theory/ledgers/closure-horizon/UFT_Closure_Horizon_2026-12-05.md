# Unified Field Theory v4.0 - Closure Horizon

**Date:** 5 December 2026  
**Scope source:** *Unified Field Theory v4.0*, SHA-256
`ee0f8615701f84aa16f0b4235c0ee0684a7a3b17d84f85b658324649a530901f`.

## Fixed rule

Each source relation has one present lane, one named owner, and one exit
object. A `HORIZON` row moves to `CLOSED` when its exit object carries a
replayable receipt. A `FIXED` row carries a sourced external input or a
declared boundary. A `GATE` row carries a finite convention or global-data
packet. A `RECOVERY` row carries retained source bytes and a new or restored
executable receipt.

This ledger preserves the paper's distinction between root-generated
structure, derived adapters, supplied target data, external measurement, and
future construction.

## Returned anchors

| Anchor | Present state | Receipt / boundary |
|---|---|---|
| Linear Infinity theorem | `RECOVERY REPLAY COMPLETE` | Canonical v0.1 PDF is retained at SHA-256 `16b6bd00db89619dc0212c41727b4dd535ec9f6c085ce4a86eaed6f66fa07825`. Its two source-named scripts are absent from the retained tree. `linear_infinity_recovery_check.py` supplies a new 45-pass exact replay over \(\mathbb Q(\sqrt5)\), including five targeted mutations. |
| Root-to-TT finite reader adapter | `CLOSED` | `root_tt_contact_adapter_check.py`, SHA-256 `bb3adf2e437b44741bb4e3f7061ec1d13861c3d5f6dc5cc9c6a49faffa7ca148`, replayed 9 pass / 0 fail. It closes the finite representation adapter. The physical \(\beta_\pm\) response remains its own horizon row. |
| Theta central mirror contact bridge | `CLOSED` | `theta_contact_bridge_check.py`, SHA-256 `1937112fefc3ac49151f0a2384d1337f4ec57a0bff1ac496cba835f3ecead6d1`, replays 28 pass / 0 fail. It maps \([m]_{18}\mapsto[274m]_{548}\), retaining the common central \(C_2\) fiber and the separate full carriers. |
| Historical UFT v1 K1-K26 receipt | `HISTORICAL RECOVERY` | Historical `check_uft.py`, SHA-256 `fa0872804c950c56175e05e69a33e6761d6a04d51d044f05a9c82193596b5cc7`, is pinned with `RESULTS.txt`, SHA-256 `b3c5374e6dda448e8e70934c3d23cf29289ad897a45f3b8014ca6b273475140a`, at 129 pass / 0 fail. This is a distinct revision from v4.0. |

## I. Fixed inputs and finite gates

| ID | Relation and present mark | Lane | Exact exit object |
|---|---|---|---|
| F-01 | Einstein equation form; `EXTERNAL[Lovelock 1971]`; \(\kappa,\Lambda\) declared | `FIXED EXTERNAL` | `LOV-01`: a source-and-hypothesis record for the Lovelock form, plus the parameter-table address for \(\kappa,\Lambda\). |
| F-02 | Gauge algebra, representations, three generations; `DECLARED[I4]` | `DECLARATION BOUNDARY` | A selection-principle candidate record has one carrier, representation content, anomaly conditions, and observable discriminator. Each candidate owns a separate address. |
| F-03 | 19 parameters, \(\kappa,\Lambda\); `EXTERNAL[measured]` | `FIXED EXTERNAL` | `PAR-19`: versioned values, units, source date, uncertainty convention, and retrieval receipt. |
| G-01 | Four-component chiral action bridge and broken-phase electromagnetic variation; `CONVENTION GATE` | `FINITE GATE` | `CHIRAL-01`: declared \(D_\mu^L,D_\mu^R\), Yukawa block, gauge covariance, \(W,B\mapsto(A_{\rm em},Z)\), total current, and Euler-Lagrange replay. |
| G-02 | Global \(\mathrm{Spin}^c\) monopole packet; `IF[global]` | `GLOBAL GATE` | `SPINC-01`: good cover, lifted transition functions, orientation and time-orientation, determinant line, \(c_1\), monopole Chern number, and charge convention. |
| F-04 | Ordinary \(g\)-metric Dirac stress; `EXTERNAL[ready to import]` | `IMPORT` | `DSTRESS-g-01`: symmetric stress formula, Dirac equation, electromagnetic current, and on-shell balance-law replay. |
| G-03 | Global gauge group; `EXTERNAL` | `FIXED EXTERNAL` | `GGROUP-01`: a sourced declaration of \(\Gamma\leq\mathbb Z_6\), with the common-kernel relation carried from UFT \S6.4. |
| G-04 | Two-component Weyl display; `ADAPTER` | `FINITE ADAPTER` | `WEYL-01`: a declared \(\sigma^\mu,\bar\sigma^\mu\) convention, chiral-block map, and Clifford-block checker. |
| F-05 | Yang-Mills mass gap; `EXTERNAL[Jaffe--Witten, Clay Millennium problem]` | `FIXED EXTERNAL` | `YM-GAP-01`: an external-problem ledger entry with source, current status, and interface boundary. |
| F-06 | Strong-CP origin; `EXTERNAL[measured bound]` | `FIXED EXTERNAL` | `SCP-01`: a measured-bound receipt and a separately typed candidate-mechanism register. |

## II. Stress and coupled-field horizon

| ID | Relation and present mark | Lane | Exact exit object and dependencies |
|---|---|---|---|
| H-01 | Dirac stress tensor in the root frame, row O-22; `APERTURE` | `HORIZON` | `O22-01`: coframe stress for (3.1), stabilizer descent to metric stress, and conserved balance identity. Dependencies: `CHIRAL-01`, `DSTRESS-g-01`, `SPINC-01` where global data enter. |
| H-02 | Higgs and gauge stress for nonconstant fields in the root frame, row O-25; `UNSEARCHED[O-25]` | `HORIZON` | `O25-00`: source audit. `O25-01`: \(\Phi,W,B,\mathcal F\) stress multiplet, coframe descent, and balance identities. |
| H-03 | Self-sourced Einstein-Maxwell-Dirac system, row O-14; `APERTURE` | `HORIZON` | `O14-01`: local solution or existence result with Einstein source \(T_\psi\), charged Maxwell source, and append-only record \(R_{n+1}=\operatorname{snoc}(R_n,r_n)\). Dependencies: `O22-01`, `O25-01`, UFT \S9.3.1. |
| H-04 | Einstein-Yang-Mills-Higgs-Dirac solution; `APERTURE` | `HORIZON` | `EYMHD-01`: one concrete global solution, global bundles, declared content, source terms, and full field-equation replay. Dependencies: `O14-01`, `O25-01`, `SPINC-01`, `GGROUP-01`. |
| H-05 | Generic rank-four electromagnetism, electromagnetic \(\theta\)-density, duality-rotated fields; `APERTURE` | `HORIZON CARRIER` | `EM4-01`: rank-four carrier, action, Hodge read, duality convention, and \(F\wedge F\) receipt. UFT \S1.2 fixes the present rank-two/simple-form boundary. |
| H-06 | Varying couplings / fine-structure drift; `APERTURE` | `HORIZON ACTION` | `COUP-01`: couplings promoted to fields, equations of motion, units convention for \(q\), and observable. |

## III. Matter, color, and flavor horizon

| ID | Relation and present mark | Lane | Exact exit object and dependencies |
|---|---|---|---|
| M-01 | Neutrino mass carrier and transport into flavor basis, row O-27; `APERTURE` | `HORIZON PACKET` | `NU-01`: one selected Dirac, Majorana/Weinberg, or seesaw mass operator; \(Y_e\)-basis transport; PMNS observables; and a receipt for the root-plane transport selection. UFT \S5.8 fixes the exit condition. |
| M-02 | Native color completion; `APERTURE` | `HORIZON PACKET` | `COLOR-01`: remaining five native \(\mathfrak{su}(3)\) directions, connection, matter representation, quantization, and gauge-invariant observables. UFT \S6.2 fixes the \(\mathfrak{su}(2)\hookrightarrow\mathfrak{su}(3)_c\) port. |

## IV. Reader, overlap, and spectral horizon

| ID | Relation and present mark | Lane | Exact exit object and dependencies |
|---|---|---|---|
| R-01 | Instrument, state update, and record channel downstream of the reader; `APERTURE` | `HORIZON INTERFACE` | `INST-01`: declared state, instrument, Born rule, update map, and append-only record. The root pair carries the two-setting algebra; this packet carries the selected reader realization. |
| R-02 | TT boundary overlap \(\beta_\pm\); `OPEN-OVERLAP` | `OPEN PHYSICAL RESPONSE` | `TTB-01`: one concrete \(\mathfrak P_{\rm TT}\), \(\mathcal B_2(0)\), quotient, response map, and explicit evaluation. The Root-to-TT adapter closes the finite representation port. |
| R-03 | Overlap weight \(\tfrac12\) read as a physical ratio; `APERTURE` | `HORIZON MAP` | `HALF-01`: a declared map from overlap weights, including \(p=\tfrac12\), to one I5 input or observable. |
| R-04 | Map from \(\{\Phi,\Psi\}\) to zeros of \(\xi\); `APERTURE` | `HORIZON SPECTRAL MAP` | `XI-01`: involution-preserving carrier map, spectral data, zero-set map, and replay. The present Linear Infinity replay supplies root, carriage, and chart; `XI-01` begins at spectral transport. |

## V. Receipt recovery

| ID | Relation and present mark | Lane | Exact exit object and provenance |
|---|---|---|---|
| Q-01 | Linear Infinity verifier scripts; `APERTURE[recover, replay, hash-pin]` | `RECOVERY REPLAY COMPLETE` | `linear_infinity_recovery_check.py` and `Linear_Infinity_Recovery_Receipt.json`: 45 pass / 0 fail, including root, weld, carriage, projective chart, quotient-lift, 137/548 companion arithmetic, and five mutation controls. Source hash pinned above. |
| Q-02 | Closure checker carried by UFT version 1.0, K1-K26; `CARRIED`, attachment absent from the v4 six-file bundle | `RECOVERY / REVISION SPLIT` | Historical v1 receipt is retained and hash-pinned in the Returned anchors table. `UFT-v4-K01`: source-bound v4 K-index map, current-revision checker, mutation controls, and dated receipt. The v1 and v4 records remain separately named. |

## Execution order

1. `Q-01` is complete: preserve its source and receipt pair.
2. `G-01`, `F-04`, `G-02`, and `G-04` form the finite/import foundation.
3. `H-01` then `H-02` supplies the stress ladder; `H-03` enters with those source terms.
4. `M-01`, `M-02`, `H-05`, and `H-06` carry field-range extensions in independent packets.
5. `R-01` through `R-04` remain the reader/spectral horizon, with `R-02` holding its exact physical-response boundary.
6. `Q-02` preserves the historical UFT v1 record while creating a separately dated v4 receipt.

## Count

The UFT v4.0 open-and-fixed register above assigns **24/24** source relations:

| Lane | Rows |
|---|---:|
| Fixed external / declaration / import | 7 |
| Finite or global gate / adapter | 3 |
| Field, matter, color, reader, or spectral horizon | 12 |
| Recovery | 2 |
| **Total** | **24** |
