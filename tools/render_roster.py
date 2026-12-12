#!/usr/bin/env python3
"""Render roster/index.html ("Back of the card") from the rows below.

Equations are written in TeX between $...$ and rendered to MathML with KaTeX, so the
page needs no script and no font files, and each equation keeps its TeX source in an
<annotation> element. Links are written [[text|href]].

Run from the repository root:
    npm install --no-save katex            # once, in any directory
    NODE_PATH=/path/to/node_modules python3 tools/render_roster.py --write
    python3 tools/render_roster.py --check # rebuilds in memory and compares

For copy and navigation edits that preserve the published equations:
    python3 tools/render_roster.py --write --preserve-mathml
    python3 tools/render_roster.py --check --preserve-mathml

This mode reuses the MathML from HEAD:roster/index.html only for an exact TeX
annotation match, and refuses a new or changed formula. It requires Git history
and avoids serializer changes between KaTeX versions. Normal rendering still
uses the installed KaTeX version; mathematical edits use that normal mode.
"""
import html, json, os, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "roster" / "index.html"
DATE = "2026-11-30"
UFT_PDF = '/papers/exact-read-physical-field-theory/Exact_Read_Physical_Field_Theory.pdf'

# The laboratory link follows the active release in the topology register, so a new
# release only needs the register updated; --check then flags a stale roster page.
_topo = json.loads((ROOT / "research" / "site-topology-v0.1.json").read_text(encoding="utf-8"))
_recs = next(v for v in _topo.values() if isinstance(v, list) and v and isinstance(v[0], dict) and "route" in v[0])
LAB = next(r["route"] for r in _recs if r["id"] == "gauge-matter-lab")

TITLE = "Back of the card: where the recognizable theories fit and how"
DESC = ("Einstein’s field equation, Maxwell’s two-form, Dirac spin, and the timing of a reflected light pulse. "
        "Each roster entry gives the familiar equation and the precise result available here.")

LEAD = ('Gravity, light and spin meet in one coframe construction. The Higgs–Yukawa sign record fixes the minimum '
 'turn; its interval and area forms carry the shared field seam. Stationary variation of the combined '
 'Einstein–Standard Model action gives the field equations; prepared Dirac evolution and the '
 'occurrence-record update carry phase and retained return. [[Version 6|/unified-field-theory/]] records '
 'these maps. [[Infinity Mirror Stick|/papers/infinity-mirror-stick/]] records the spectral chain and '
 'physical falsifier. Each row states the familiar law, its exact local fit and the carrier on which it '
 'holds.')

READER_KEY = '''<aside class="roster-key" aria-labelledby="roster-key-title">
<h2 id="roster-key-title">Mechanical minimum · reading key</h2>
<dl><div><dt>Form</dt><dd>The declared structure and reader.</dd></div><div><dt>Fit</dt><dd>Witnessed compatibility under stated conditions.</dd></div><div><dt>Function</dt><dd>The operation carried through admitted Fit.</dd></div></dl>
<p>These <a href="/papers/form-lambda-fit-delta-function-003-v0.2.pdf#page=2">three offices</a> organize each row. Each minimum retains its native identity, pair or relation chain. <a href="/papers/condition-and-constraint-001-v0.2.pdf#page=2">Condition &amp; Constraint</a> keeps its two offices: where a term applies; what must continue to hold.</p>
</aside>'''

READER_KEY_CSS = '''<style>
.roster-page .roster-key{margin:1.3rem 0 0;padding:1rem 0;border-top:1px solid var(--r59-rule);border-bottom:1px solid var(--r59-rule)}
.roster-page .roster-key h2{margin:0 0 .7rem;font:750 .68rem/1.4 ui-monospace,Consolas,monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--r59-muted)}
.roster-page .roster-key dl{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.8rem 1.1rem;margin:0}
.roster-page .roster-key dt{font-weight:700;font-size:.9rem}.roster-page .roster-key dd{margin:.2rem 0 0;font-size:.86rem;line-height:1.5}
.roster-page .roster-key p{margin:.8rem 0 0;font-size:.82rem;line-height:1.55;color:var(--r59-muted)}
@media(max-width:38rem){.roster-page .roster-key dl{grid-template-columns:1fr;gap:.6rem}}
</style>'''

# (id, reference, sentence, fit, original, here)
S1 = ('gravity-fields',
 '1. Gravity, electromagnetism, geometry, and motion',
 [('einstein',
   'Einstein — general relativity',
   'Energy and momentum enter the curvature of the spacetime intervals we measure.',
   'One coframe carries the metric and electromagnetic stress in the exact Bertotti–Robinson and null-wave '
   'solutions. The coupled matter solution adds the spinor stress in [[Version 6 §§2, 9.3.1|@UFT_PDF@]]. The '
   'Einstein constant is κ = 8πG_N/c⁴.',
   '$\\mathrm{Ein}_{\\mu\\nu}+\\Lambda g_{\\mu\\nu}=\\kappa T_{\\mu\\nu}$',
   '$g=\\Pi^T\\widehat\\eta\\Pi$, $\\widehat\\eta=G\\oplus I_2$, $G=[Q,\\Omega]$'),
  ('maxwell',
   'Maxwell — electromagnetism',
   'Electric and magnetic fields carry force, flux and light through one electromagnetic field.',
   'The alternating read of the same coframe carries the selected magnetic field. [[Version 6 §§1.3, 2, '
   '9.3.1|@UFT_PDF@]] gives its exact representation criterion, source-free realizations and the charged '
   'spinor current in the coupled wave.',
   '$dF=0,\\quad \\nabla_\\mu F^{\\mu\\nu}=j^\\nu$',
   '$f=\\chi\\Pi^T(0\\oplus C_1)\\Pi$, $f\\wedge f=0$, $\\tfrac12 f_{\\mu\\nu}f^{\\mu\\nu}=\\chi^2$; fixed '
   'nonzero χ'),
  ('einstein-radar',
   'Einstein — accelerated clocks and radar',
   'An observer’s clock records the round-trip time of reflected light.',
   'Lorentz boost flow relates the accelerated clocks, and radial null propagation with ideal mirror '
   'reflection gives their echo times. At equal proper mirror distances, the toward-horizon echo takes '
   'longer and the away echo shorter. The calibration and calculation are recorded in [[Continuum Dynamics '
   '§2.4|/continuum-dynamics/]] and [[Version 6 §9.6.4a|@UFT_PDF@]].',
   '$ds^2=-\\xi^2d\\eta^2+d\\xi^2$ in the radial plane, with $a=c^2/\\xi$',
   '$x=ah/c^2$, $0<x<1$. Toward: $T=-(2c/a)\\ln(1-x)$. Away: $T=(2c/a)\\ln(1+x)$. Here $a$ is the sender’s '
   'proper acceleration and $h$ the mirror distance.'),
  ('riemann-metric',
   'Riemann I — metric geometry',
   'Metric geometry compares intervals and carries their curvature.',
   'The root commutator gives the signed two-plane. Two transverse directions complete the four-dimensional '
   'metric carrier, and the local coframe carries that form into spacetime. The Levi–Civita connection of '
   'that metric determines the curvature of the field realizations recorded in [[Version 6 '
   '§§1.3–2|@UFT_PDF@]].',
   '$ds^2=g_{\\mu\\nu}dx^\\mu dx^\\nu$',
   '$H=G_{\\rm root}/\\sqrt5$, $\\operatorname{sig}H=(1,1)$, $\\operatorname{sig}(G_{\\rm root}\\oplus '
   'I_2)=(3,1)$'),
  ('hodge',
   'Hodge — metric duality',
   'Metric and orientation pair an area form with its complementary area.',
   'The coframe metric supplies the actual Hodge operator in Maxwell’s equations. On Lorentzian two-forms '
   'its square is −I. The displayed pullback identity uses an orientation-reversing involutive isometry, as '
   'in the root mirror construction; [[Version 6 §§1.7, 2.7|@UFT_PDF@]] fixes the geometry.',
   '$\\alpha\\wedge\\star_g\\beta=\\langle\\alpha,\\beta\\rangle_g\\,\\mathrm{vol}_g$',
   '$\\star_g^{\\,2}=-I$, $C_1^2=-I$; orientation reversal gives $h^*\\star_gh^*=-\\star_g$'),
  ('euler-lagrange',
   'Euler–Lagrange · Hamilton — action and evolution',
   'Stationary action sets the motion of the declared system.',
   'Euler–Lagrange variation of the first-order axial action gives the root carriage. Stationary variation '
   'of the shared field action gives the metric, gauge, Higgs and Dirac equations; the [[regular Suture '
   'branch|/proofs/smooth-completion/]] carries its local Einstein–Maxwell reduction. See [[Version 6 '
   '§7.1|@UFT_PDF@]].',
   "$\\frac{d}{ds}\\partial_{z'}L-\\partial_zL=0$",
   "$L_{\\rm ax}=\\tfrac12z^T\\Omega z'+\\tfrac12z^THz$, giving $\\Omega z'+Hz=0$, hence $z'=Sz$"),
  ('noether',
   'Emmy Noether — symmetry and conservation',
   'A continuous symmetry of an action carries a conserved charge.',
   'The metric-preserving root flow carries the oscillator’s explicit Noether charge. [[Version 6 '
   '§2.6|@UFT_PDF@]] gives the on-shell gauge and stress conservation interface. Each charge retains the '
   'action and equations that conserve it.',
   '$\\frac{dJ_X}{ds}=0$',
   "$S^TH+HS=0$, $J=z'^THSz$, $\\frac{dJ}{ds}=0$ on $z''=z$"),
  ('dirac-adm',
   'Dirac · Arnowitt–Deser–Misner — constrained dynamics',
   'Gravitational and electromagnetic updates close under one constraint algebra.',
   '[[SmoothCompletion|/proofs/smooth-completion/]] constructs the seven geometric roles on compact '
   'boundaryless T³. The [[Lean proof-chain|/proofs/checker/START_HERE.html]] replays the six brackets for '
   'that constructed carrier. [[Infinity Mirror Stick '
   '§5|/papers/infinity-mirror-stick/v0.20/Infinity_Mirror_Stick_Standalone_Master_v0_20.pdf]] '
   'carries the classical generator in the standalone chain.',
   'Pure gravity: $\\{H[N],H[M]\\}=D[w]$',
   '$\\{H[N],H[M]\\}=D[w]-G_{\\rm EM}[w^iA_i]$, where $w^i=\\gamma^{ij}(N\\partial_jM-M\\partial_jN)$')])
S1_NOTE = ('The Version 6 coframe criterion concerns its selected four-dimensional magnetic sector. The earlier '
 '[[Suture construction|/proofs/smooth-completion/]] supplies a regular eight-direction carrier with '
 '$\\operatorname{rank}D\\mathcal S_\\Pi=16$ and $b(g,F)<|\\chi|$. The canonical brackets belong to that '
 'constructed branch; the radar comparison uses its stated flat accelerated chart.')

S2 = ('quantum-gauge',
 '2. Quantum states, matter, and gauge fields',
 [('dirac-spinor',
   'Dirac — relativistic spinors',
   'A spinor carries relativistic motion through a frame and returns its sign after two full spatial turns.',
   'The root gives four real Clifford matrices and their coframe spin lift. [[Version 6 §§3, '
   '5.3.1|@UFT_PDF@]] fixes the (−+++) Dirac convention, the minimally coupled tree-level spin factor 2 and '
   'the prepared electron mode whose generator is Q. The [[Dirac laboratory|@LAB@?carrier=dirac]] retains '
   'its own 2+1 carrier.',
   '$(\\gamma^\\mu D_\\mu-m)\\psi=0$ in natural units, with the (−+++) Clifford convention',
   '$\\{\\Gamma_a,\\Gamma_b\\}=2\\eta_{ab}I$, $\\eta=\\mathrm{diag}(-1,1,1,1)$; $R(2\\pi)=-I$, $R(4\\pi)=I$'),
  ('yang-mills',
   'Yang–Mills — non-Abelian gauge theory',
   'Gauge transport compares internal states; curvature records their return around a loop.',
   '[[Version 6 §§6–7|@UFT_PDF@]] carries the gauge action on the coframe metric. [[Infinity Mirror Stick '
   '§§4, '
   '12–14|/papers/infinity-mirror-stick/v0.20/Infinity_Mirror_Stick_Standalone_Master_v0_20.pdf]] '
   'proves its finite regulator and conditional spectral transfers and states the four-dimensional gap claim '
   'with a vanishing-energy falsifier. The displayed correlation criterion belongs to the constructed '
   'positive, unique-vacuum, vacuum-cyclic sector; continuum existence and uniform physical bounds retain '
   'YM-GAP-01. The [[SU(3) laboratory|@LAB@?carrier=su3]] checks finite link covariance and loop traces.',
   '$F_A=dA+A\\wedge A,\\ D_A\\star_g F_A=0$, in an anti-Hermitian convention',
   '$\\mathcal C_\\tau(A)\\le e^{-\\tau\\Delta}\\omega_G(B^*B)$, $B=A-\\omega_G(A)I$, τ, Δ > 0'),
  ('higgs',
   'Brout–Englert–Higgs — electroweak mass',
   'The neutral Higgs vacuum joins the chiral electron fields and leaves the photon direction unbroken.',
   'The Yukawa sign record fixes Q, and the Higgs sign mark fixes Ω. At the neutral vacuum, the electron '
   'mass coefficient enters the prepared Dirac clock. The weak mass matrix retains its zero photon '
   'direction; the vacuum scale, representations and measured couplings keep their input roles in [[Version '
   '6 §§4–5|@UFT_PDF@]] and the [[Higgs laboratory|@LAB@?carrier=higgs]].',
   '$m_W=g_2v/2,\\ m_Z=v\\sqrt{g_2^2+g_Y^2}/2$',
   '$M_{\\rm neutral}^2=\\tfrac{v^2}{4}uu^T$, $u=(g_2,-g_Y)^T$; $\\det M_{\\rm neutral}^2=0$'),
  ('coupled-emd',
   'Einstein–Maxwell–Dirac — coupled matter',
   'Charged matter supplies the current and stress that govern its electromagnetic and gravitational fields.',
   '[[Version 6 §9.3.1|@UFT_PDF@]] gives a massless charged wave solving the Einstein, Maxwell and Dirac '
   'equations together. Its sampled field sequence has an explicit recurrence and occurrence record. '
   'Deriving later physical sources from earlier records retains O-14.',
   '$T=T_{\\rm EM}+T_{\\rm Dirac}$, with the Dirac current sourcing Maxwell’s equation',
   'The spinor current supplies Maxwell’s source, $j^v=-1$. The electromagnetic and spinor stresses together '
   'supply Einstein’s source.'),
  ('schrodinger',
   'Schrödinger — quantum evolution',
   'The Hamiltonian carries quantum amplitudes and phase through time.',
   'The prepared massive Dirac mode’s two-component Hamiltonian becomes Q after the stated normalization and '
   'energy-origin shift. Its projector returns with period 2π/√5 while the occurrence address retains '
   'passage. [[Version 6 §§5.3.1, 8.2.1|@UFT_PDF@]] fixes the preparation, state and phase conventions.',
   '$i\\hbar\\partial_t\\psi=\\widehat H\\psi$',
   '$U(s)=e^{-isQ}$, $P_R(s+2\\pi/\\sqrt5)=P_R(s)$; s is the normalized clock phase'),
  ('born-pauli',
   'Born · Pauli — probability and spin',
   'A quantum state supplies probabilities for a specified measurement and a direction for its spin read.',
   'The normalized doublet has an exact Bloch direction and SU(2) lift. The mean-and-phase read recovers its '
   'two-state density matrix; [[Version 6 §§8.2–8.2.1|@UFT_PDF@]] retains the specified ensemble, '
   'measurement rule, physical instrument and occurrence record.',
   '$p(P\\mid\\psi)=\\langle\\psi,P\\psi\\rangle,\\ \\|\\psi\\|=1$',
   'For a normalized doublet, $n_j(z)=z^\\dagger\\sigma_jz$, $\\|n(z)\\|=1$, $n(-z)=n(z)$, '
   '$U_H(-z)=-U_H(z)$'),
  ('bell-chsh',
   'J. S. Bell · CHSH · Tsirelson — correlations',
   'The correlation assumptions fix the attainable measurement correlations.',
   'The same root involutions H and S give the explicit Bell-state value 2√2. [[Version 6 §8.2.2|@UFT_PDF@]] '
   'states the quantum witness and its measurement conditions; the [[pinned CHSH '
   'proof|/proofs/checker/sources/CHSH.lean]] retains the integer certificate.',
   'Under the standard local CHSH assumptions, $\\lvert\\langle\\mathcal B\\rangle\\rvert\\le2$',
   '$\\mathcal B=\\sqrt2(H\\otimes H+S\\otimes S)$, with $\\langle\\Phi^+\\rvert\\mathcal '
   'B\\lvert\\Phi^+\\rangle=2\\sqrt2$'),
  ('quantum-geometry',
   'Ashtekar–Lewandowski · Rovelli and collaborators — quantum geometry',
   'Connections and fluxes carry geometric data through constraints and refinement.',
   '[[Version 6 §8.6|@UFT_PDF@]] states the compatibility closure and mirror-balanced helicity-two residue '
   'for the specified Gaussian packet. [[Infinity Mirror Stick '
   '§§6–7|/papers/infinity-mirror-stick/v0.20/Infinity_Mirror_Stick_Standalone_Master_v0_20.pdf]] '
   'records the finite TT projection and curvature calculations. The selected physical overlap β_TT remains '
   'its named witness; the [[continuum interface|/papers/continuum-closure-covariant-lqg-v1.1.pdf]] retains '
   'its physical-quotient hypotheses.',
   'Native construction: connection holonomies $h_e=\\mathcal P\\exp\\int_eA$, with a physical quotient '
   'formed under the rigging-map hypotheses',
   '$F_{\\rm comp}=0$, $Z_h^{-1}=12\\beta_{\\rm TT}^2/\\alpha_{\\rm ref}$, $\\alpha_{\\rm ref}>0$; a nonzero '
   'residue requires β_TT ≠ 0')])
S2_NOTE = ('The Bell witness uses the same H and S involutions and the normalized vector '
 '$\\Phi^+=(\\lvert00\\rangle+\\lvert11\\rangle)/\\sqrt2$. The Yang–Mills correlation criterion assumes '
 'the positive, unique-vacuum, vacuum-cyclic carrier of Infinity Mirror Stick (C.4)–(C.8). Its continuum '
 'construction and bound retain YM-GAP-01.')

S3 = ('classical-horizons',
 '3. Classical motion, entropy, information, and horizons',
 [('newton-euler',
   'Newton · Euler — gravitation and the three-body orbit',
   'Force changes momentum; an orbit carries position and velocity through the same motion.',
   'On the hyperbolic plane of the [[Euler-orbit linearization|/papers/the-3-body-mirror.pdf]], sampled '
   'Newtonian evolution is conjugate to Q² and its reversor is the root mirror. This is the worked classical '
   'mechanical realization of the same carriage and return, with its orbit and sampling fixed.',
   '$\\mathbf F=d\\mathbf p/dt$',
   '$e^{A_h\\sigma_*}C=CQ^2$, $R_hC=CH$, with $\\sigma_*=2\\log\\Phi/\\nu$'),
  ('navier-stokes',
   'Navier–Stokes — fluid motion',
   'Fluid motion balances momentum transport, pressure, forcing and viscous dissipation.',
   'The full momentum residual remains the fluid equation, and positive concentration scales acquire an '
   'exact logarithmic address. The scale adapter carries the root’s 2 log Φ shift. Its equation, domain and '
   'regularity requirements remain attached to the [[source record|/library#field-boundaries-shelf]].',
   '$\\partial_tu+(u\\cdot\\nabla)u-\\nu\\Delta u+\\nabla p=f,\\ \\nabla\\cdot u=0$',
   '$\\Delta_{\\rm NS}=0$; $\\Lambda_{\\rm NS}(q)=\\log(q_*/q)$, so $\\Lambda_{\\rm '
   'NS}(\\Phi^{-2}q)=\\Lambda_{\\rm NS}(q)+2\\log\\Phi$'),
  ('boltzmann',
   'Boltzmann — statistical entropy',
   'Entropy is the logarithmic read of compatible microscopic multiplicity.',
   'The [[coarse read|/papers/coarse-grained-entropy-and-exterior-records-v0.1.pdf]] fixes its fiber and the '
   'supplied state-counting measure fixes its multiplicity. [[Version 6 §9.5|@UFT_PDF@]] also gives the '
   'prepared two-level clock’s canonical thermal state; each ensemble retains its measure and temperature.',
   '$S_B=k_B\\log\\Omega$',
   '$E(m)=\\pi_{\\rm th}^{-1}(m)$, $\\Omega(m)=\\mu(E(m))$, $S_B(m)=k_B\\log\\mu(\\pi_{\\rm th}^{-1}(m))$'),
  ('clausius',
   'Clausius — entropy balance',
   'Entropy changes through transfer and irreversible production.',
   'The [[thermodynamic reader|/papers/thermodynamics-typed-root-of-entropy-reader-v0.2.pdf]] carries heat, '
   'work, reservoir exchange and production through one process record. [[Version 6 §§8.3, 9.5|@UFT_PDF@]] '
   'keeps the ensemble and physical thermal reference explicit.',
   '$dS=\\delta Q_{\\rm rev}/T,\\ \\Delta S_{\\rm tot}\\ge0$',
   '$\\nabla_\\mu s^\\mu=r+\\sigma$, $\\sigma\\ge0$, with the corresponding process receipt'),
  ('shannon',
   'Shannon — information and recoverability',
   'A distribution fixes uncertainty; a record carries the distinctions a later read can recover.',
   'The decoder condition states recoverability from a declared read. [[MoneyROOT|/moneyroot/]] supplies the '
   'exact same-read/different-decision obstruction, while [[Version 6 §§8.2.1, 9.3–9.5|@UFT_PDF@]] places '
   'retained phase, occurrence and coarse reads on their own carriers.',
   '$H(X)=-\\sum_xp(x)\\log_2p(x)$',
   '$d_{\\rm req}=\\delta_{\\rm req}\\circ\\rho$'),
  ('bekenstein-hawking',
   'Bekenstein · Hawking — black-hole thermodynamics',
   'Horizon area and surface gravity set semiclassical entropy and temperature.',
   'The semiclassical horizon laws supply the physical area and temperature inputs. The exterior read '
   'followed by its decoder maps equal exterior records to equal decoded results. The [[exterior-record '
   'theorem|/papers/coarse-grained-entropy-and-exterior-records-v0.1.pdf]] states this limit on '
   'distinguishability. The thermodynamic state retains its own physical data.',
   'Planck units (G_N = c = ħ = k_B = 1): $T_H=\\kappa_H/(2\\pi),\\ S_{\\rm BH}=A_H/4$',
   '$P_{\\rm ext}(h_1)=P_{\\rm ext}(h_2)\\Rightarrow R_{\\rm ext}P_{\\rm ext}(h_1)=R_{\\rm ext}P_{\\rm '
   'ext}(h_2)$'),
  ('aharonov-bohm',
   'Aharonov · Bohm — loop phase',
   'Charged quantum paths compare enclosed flux through a relative phase.',
   'The explicit [[connection family|/papers/independent-tunability.pdf]] independently controls local '
   'curvature and global loop transport. [[Version 6 §2.7|@UFT_PDF@]] carries magnetic flux and charged '
   'patching through the same coframe field, with charge and orientation fixed.',
   '$\\Delta\\phi_{\\rm AB}=\\frac q\\hbar\\oint_\\gamma A\\pmod{2\\pi}$',
   "$A_a=a\\eta+f(u)\\,dy$, $F=f'(u)\\,du\\wedge dy$, $\\operatorname{Hol}_{A_a}(\\ell)=e^{-2\\pi aC_1}$")])

S4 = ('structures',
 '4. The mathematical structures that make the references legible',
 [('euler-phase',
   'Euler — phase',
   'Phase returns after a full turn; a retained occurrence records the traversal.',
   'The quarter-turn gives the exact real-matrix phase law. The four-contact [[escapement '
   'update|/papers/mirror-escapement-time-lift.pdf]] returns the phase display while advancing the axial '
   'state in the same register, as recorded in [[Version 6 §9.6.4|@UFT_PDF@]].',
   '$e^{i\\alpha}=\\cos\\alpha+i\\sin\\alpha$',
   '$U(\\alpha)=I\\cos\\alpha+C_1\\sin\\alpha$; $F_{\\rm esc}^{4}(\\varphi,z)=(\\varphi,L_{\\rm ax}z)$'),
  ('fibonacci',
   'Fibonacci — recurrence',
   'Each recurrence carries two prior states into one next state.',
   'The binary Yukawa sign graph fixes the same Q whose integer action is Fibonacci recurrence. Its '
   'polynomial identity and positive eigenline fix Φ, while the axial carriage retains the signed plane. '
   '[[Version 6 §§1.1–1.2|@UFT_PDF@]] gives the construction and minimum.',
   '$F_{n+2}=F_{n+1}+F_n$',
   '$Q(F_{n+1},F_n)^T=(F_{n+2},F_{n+1})^T$, $Q^2=Q+I$'),
  ('poincare',
   'Poincaré — winding and lifted return',
   'Closed paths retain winding while their displayed position returns.',
   'The loop class records winding, and the lifted phase records completed returns. [[Version 6 '
   '§§9.3.1–9.4|@UFT_PDF@]] gives the field recurrence and indexed occurrence sequence; the [[earlier lift '
   'construction|/papers/central_lift_representation_difference_and_retained_occurrence_draft_0_1.pdf]] '
   'supplies its circle carrier.',
   '$\\pi_1(S^1)\\cong\\mathbb Z$',
   '$\\Lambda=kT+v$, $0\\le v<T$, with $[\\Lambda+T]=[\\Lambda]$ and an advanced lift'),
  ('riemann-zeta',
   'Riemann II — zeta, the critical line, and the i-machine',
   'The completed zeta function pairs reflection with an oscillating phase kernel.',
   'The half-trace map on the root’s phase matrices gives the cosine kernel, as recorded in [[Version 6 '
   '§8.5|@UFT_PDF@]] and [[Metric Mirror '
   'Symmetry|/papers/metric-mirror-symmetry-riemanns-i-machine-2026-09-09.pdf]]. Logarithmic carriage '
   'retains the analytic traversal. The [[Riemann register|/riemann-hypothesis/]] owns the external theorem '
   'and adapter status.',
   '$\\xi(s)=\\xi(1-s),\\ \\Xi(t)=\\xi(\\tfrac12+it)$',
   '$\\rho_t(\\lambda)=e^{(t\\lambda/2)C_1}$, $\\Xi(t)=\\int_0^\\infty '
   'K(\\lambda)\\,\\tfrac12\\operatorname{tr}\\rho_t(\\lambda)\\,d\\lambda$'),
  ('godel-rosser',
   'Gödel · Rosser — the formal horizon',
   'A consistent effective arithmetic theory leaves a typed sentence undecided.',
   'Exact encoding and decoding preserve the sentence while the proof reader retains its theory and search '
   'bound. [[Version 6 Appendix B|@UFT_PDF@]] places this formal horizon beside the source-preserving field '
   'and occurrence registers.',
   'For the stated consistent effective arithmetic theory, $T\\nvdash R_T$ and $T\\nvdash\\neg R_T$',
   '$\\operatorname{decode}_T(\\ulcorner\\sigma\\urcorner)=\\sigma$, with the two-sided finite proof reader '
   'retaining its theory and search bound')])

SECTIONS = [(S1, S1_NOTE), (S2, S2_NOTE), (S3, None), (S4, None)]

KEPT_APART = ['Each equation keeps its native carrier. $G_{\\rm root}$ is the root interval form; the Einstein tensor and '
 'electromagnetic Gauss generator keep their indexed labels. H is the root mirror, and the Hamiltonian '
 'retains its own operator label.',
 'Euler–Lagrange variation of the first-order axial action gives the carriage. Noether’s construction gives '
 'the oscillator charge, conserved on its equation of motion. Stationary variation of the coframe field '
 'action and calibration of the prepared clock retain their distinct operations.',
 'The finite Dirac gap carries its mass scale, and the pure Yang–Mills gap carries its physical Hamiltonian '
 'and continuum obligations. The spectral criterion connects the latter gap to centered observable decay.',
 'The [[Riemann register|/riemann-hypothesis/]] retains its external sources and named adapter. The '
 'phase-trace equation here is the explicit kernel representation in the cited construction.']

NAV = ('<a href="/">Home</a><a href="/unified-field-theory/">Field Theory</a><a href="/roster/" '
 'aria-current="page">Roster</a><a href="/library">Library</a><a href="/proofs/uft-continuation/">Lean '
 'sources</a><a href="/verify">Verify</a><a href="/notice/">Notice</a><a href="/about">About</a>')


def mathml(tex_list):
    if "--preserve-mathml" in sys.argv:
        prior = subprocess.run(
            ["git", "show", "HEAD:roster/index.html"], cwd=ROOT,
            capture_output=True, encoding="utf-8")
        if prior.returncode:
            sys.exit("preserve-mathml requires the committed roster at Git HEAD")
        cache = {}
        for markup in re.findall(r'<span class="katex"><math\b.*?</math></span>', prior.stdout, re.S):
            annotation = re.search(r'<annotation encoding="application/x-tex">(.*?)</annotation>', markup, re.S)
            if annotation is None:
                sys.exit("committed MathML lacks its exact TeX annotation")
            tex = html.unescape(annotation.group(1))
            if tex in cache and cache[tex] != markup:
                sys.exit("committed MathML has inconsistent output for one TeX annotation")
            cache[tex] = markup
        missing = [tex for tex in tex_list if tex not in cache]
        if missing:
            sys.exit("preserve-mathml refuses new or changed formulas: " + repr(missing))
        return [cache[tex] for tex in tex_list]
    env = dict(os.environ)
    p = subprocess.run(["node", str(ROOT / "tools" / "katex_mathml.cjs")], input=json.dumps(tex_list),
                       capture_output=True, encoding="utf-8", env=env)
    if p.returncode:
        sys.exit("katex failed: " + p.stderr[-600:])
    return json.loads(p.stdout)


def collect(strings):
    tex = []
    for s in strings:
        parts = s.split("$")
        tex.extend(parts[1::2])
    return tex


def render_text(s, cache):
    s = s.replace("@LAB@", LAB).replace("@UFT_PDF@", UFT_PDF)
    parts = s.split("$")
    out = []
    for i, part in enumerate(parts):
        if i % 2:
            out.append(cache[part])
        else:
            esc = html.escape(part, quote=False)
            esc = re.sub(r"\[\[(.+?)\|(.+?)\]\]", lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', esc)
            out.append(esc)
    return "".join(out)


def build():
    strings = [LEAD] + [s_note for (_, s_note) in SECTIONS if s_note] + KEPT_APART
    for (sid, head, rows), _ in SECTIONS:
        for r in rows:
            strings.extend(r[2:])
    tex = collect(strings)
    uniq = sorted(set(tex))
    rendered = dict(zip(uniq, mathml(uniq)))
    cache = {t: rendered[t] for t in uniq}
    R = lambda s: render_text(s, cache)

    sec_html = []
    toc = []
    for (sid, head, rows), note in SECTIONS:
        toc.append(f'<a href="#{sid}">{html.escape(head, quote=False)}</a>')
        trs = []
        for rid, ref, sent, fit, orig, here in rows:
            trs.append(
                f'<tr id="{rid}"><th scope="row" data-label="Reference">{R(ref)}</th>'
                f'<td data-label="Recognizable sentence">{R(sent)}</td>'
                f'<td data-label="Fit">{R(fit)}</td>'
                f'<td class="roster-eq" data-label="Standard form">{R(orig)}</td>'
                f'<td class="roster-eq" data-label="Mechanical minimum">{R(here)}</td></tr>')
        n = f'<p class="roster-note">{R(note)}</p>' if note else ""
        sec_html.append(
            f'<section class="r59-section roster-section" id="{sid}" aria-labelledby="{sid}-title">'
            f'<h2 id="{sid}-title">{html.escape(head, quote=False)}</h2>'
            f'<div class="roster-scroll"><table class="roster-table"><thead><tr><th scope="col">Reference</th>'
            f'<th scope="col">Recognizable sentence</th><th scope="col">Fit</th><th scope="col">Standard form</th>'
            f'<th scope="col">Mechanical minimum</th></tr></thead><tbody>{"".join(trs)}</tbody></table></div>{n}</section>')

    kept = "".join(f"<li>{R(k)}</li>" for k in KEPT_APART)
    ld = json.dumps({"@context": "https://schema.org", "@type": "WebPage", "name": "Back of the card", "url": "https://eulershiddenl.ink/roster/",
                     "datePublished": DATE, "dateModified": "2026-12-11", "author": {"@type": "Person", "name": "Anthony Vito Coppa"},
                     "isPartOf": {"@type": "WebSite", "name": "Coppalini Architecture", "url": "https://eulershiddenl.ink/"}},
                    ensure_ascii=False, separators=(",", ":"))
    page = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Anthony Vito Coppa">
<meta name="description" content="{html.escape(DESC)}">
<link rel="canonical" href="https://eulershiddenl.ink/roster/"><title>{html.escape(TITLE)} &mdash; Coppalini Architecture</title>
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/svg+xml" href="/coppalini-seam-matrix-favicon.svg"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest"><meta name="theme-color" content="#f7f3eb">
<link rel="stylesheet" href="/assets/site.css"><link rel="stylesheet" href="/assets/proof-led-r59.css"><link rel="stylesheet" href="/assets/capstone.css">
<link rel="stylesheet" href="/assets/site-tuning.css">
{READER_KEY_CSS}
<meta property="og:type" content="article"><meta property="og:site_name" content="Coppalini Architecture"><meta property="og:title" content="{html.escape(TITLE)} &mdash; Coppalini Architecture"><meta property="og:description" content="{html.escape(DESC)}"><meta property="og:url" content="https://eulershiddenl.ink/roster/">
<script type="application/ld+json">{ld}</script>
</head><body class="r59 r60 roster-page"><a class="skip-link" href="#main">Skip to content</a>
<header class="site-header"><div class="header-inner"><a class="brand" href="/">Coppalini Architecture</a><nav class="primary-nav" aria-label="Primary">{NAV}</nav></div></header>
<div class="eq-band" aria-hidden="true"><div class="eq-gradient"></div><div class="eq-ruler"></div></div>
<main id="main">
<section class="r59-section home-entry home-plain roster-top" aria-labelledby="roster-title"><p class="eyebrow">Roster</p><h1 id="roster-title">Back of the card</h1>
<div class="home-entry-body"><p class="home-entry-lead">Where the recognizable theories fit, and how.</p><p>{R(LEAD)}</p>
<p class="home-entry-links">{"".join(toc)}<a href="#kept-apart">Source and scope</a></p>
{READER_KEY}</div></section>
{"".join(sec_html)}
<section class="r59-section roster-section" id="kept-apart" aria-labelledby="kept-apart-title"><h2 id="kept-apart-title">Source and scope</h2><ul class="roster-kept">{kept}</ul>
<nav class="home-entry-links roster-next-links" aria-label="Continue reading"><a href="/unified-field-theory/">Field Theory · version 6</a><a href="/verify">Verify the record</a><a href="/orient/">Lineage map</a></nav></section>
</main>
<footer class="site-footer"><div class="footer-inner"><span>&copy; 2026 Anthony Vito Coppa &middot; Coppalini Architecture</span></div></footer>
</body></html>
'''
    return page


if __name__ == "__main__":
    if "--help" in sys.argv:
        print(__doc__)
        raise SystemExit(0)
    page = build()
    if "--write" in sys.argv:
        OUT.parent.mkdir(exist_ok=True)
        OUT.write_bytes(page.encode("utf-8"))
        print(f"wrote {OUT.relative_to(ROOT)} ({len(page):,} bytes)")
    elif "--check" in sys.argv:
        ok = OUT.exists() and OUT.read_text(encoding="utf-8") == page
        print("PASS: roster page matches its source" if ok else "FAIL: roster page differs from its source")
        sys.exit(0 if ok else 1)
    else:
        print(page[:400])
