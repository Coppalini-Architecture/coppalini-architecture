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
UFT_PDF = "/papers/unified-field-theory/v5.1/Unified_Field_Theory_v5_1_Canonical_Edition_R7.pdf"

# The laboratory link follows the active release in the topology register, so a new
# release only needs the register updated; --check then flags a stale roster page.
_topo = json.loads((ROOT / "research" / "site-topology-v0.1.json").read_text(encoding="utf-8"))
_recs = next(v for v in _topo.values() if isinstance(v, list) and v and isinstance(v[0], dict) and "route" in v[0])
LAB = next(r["route"] for r in _recs if r["id"] == "gauge-matter-lab")

TITLE = "Back of the card: where the recognizable theories fit and how"
DESC = ("Einstein’s field equation, Maxwell’s two-form, Dirac spin, and the timing of a reflected light pulse. "
        "Each roster entry gives the familiar equation and the precise result available here.")

LEAD = ("A metric tells a clock how much time elapses along its path. An electromagnetic field tells a moving charge what force it feels. In [[Exact-Read Physical Field Theory|/unified-field-theory/]], "
        "one local coframe supplies both the spacetime metric and a simple electromagnetic two-form. "
        "[[Continuum Dynamics|/continuum-dynamics/]] follows a change of frame that preserves both. "
        "Two mirrors at equal distances then give different echo times on one clock. "
        "Read across a row for the familiar law, the construction that meets it, and the conditions under which the two agree.")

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
S1 = ("gravity-fields", "1. Gravity, electromagnetism, geometry, and motion", [
 ("einstein",
  "Einstein — general relativity",
  "Energy and momentum enter the equation for spacetime curvature.",
  "For the Bertotti–Robinson family, one coframe gives the metric and the field that supplies its Maxwell stress. [[UFT R7 §2|@UFT_PDF@#page=9]] also verifies the Einstein–Maxwell equations for a non-homogeneous null wave.",
  "$\\mathrm{Ein}_{\\mu\\nu}+\\Lambda g_{\\mu\\nu}=\\kappa T_{\\mu\\nu}$",
  "$g=\\Pi^T\\widehat\\eta\\Pi$, $\\widehat\\eta=G\\oplus I_2$, $G=[Q,\\Omega]$"),
 ("maxwell",
  "Maxwell — electromagnetism",
  "Electric and magnetic fields are components of one electromagnetic field.",
  "The alternating contraction of that same coframe gives a simple two-form of rank two. The named source-free fields satisfy Maxwell’s equations. The charged-matter equations enter through the declared coupling in [[Exact-Read Physical Field Theory|/unified-field-theory/]].",
  "$df=0,\\quad d\\star_g f=0$ in vacuum",
  "$f=\\chi\\Pi^T\\widehat C\\Pi$, $\\chi\\ne0$, $f\\wedge f=0$"),
 ("einstein-radar", "Einstein — accelerated clocks and radar",
  "Send light to a fixed mirror and time its return on the clock that sent it.",
  "The boost preserves both field reads. In the flat accelerated chart, an ideal mirror returns the emitted energy. At equal proper distance the echo arrives later toward the horizon and earlier away from it. [[Continuum Dynamics §2.4|/continuum-dynamics/]] gives both times.",
  r"$ds^2=-\xi^2d\eta^2+d\xi^2$ in the radial plane, with $a=c^2/\xi$",
  r"$x=ah/c^2$, $0<x<1$. Toward: $T=-(2c/a)\ln(1-x)$. Away: $T=(2c/a)\ln(1+x)$. Here $a$ is the sender’s proper acceleration and $h$ the mirror distance."),
 ("riemann-metric", "Riemann I — metric geometry",
  "A metric turns coordinate differences into measured intervals and determines how those intervals curve.",
  "The signed root supplies a Lorentzian two-plane normal form; its stated extension supplies the four-dimensional signature. The field metric retains its ordinary geometric connection and curvature.",
  r"$ds^2=g_{\mu\nu}dx^\mu dx^\nu$",
  r"$H=G_{\rm root}/\sqrt5$, $\operatorname{sig}H=(1,1)$, $\operatorname{sig}(G_{\rm root}\oplus I_2)=(3,1)$"),
 ("hodge", "Hodge — metric duality",
  "Metric and orientation determine the complementary directions through which a field is read.",
  "On Lorentzian four-dimensional two-forms, the dual has the same square law as the root’s quarter-turn. The spacetime metric fixes the actual Hodge operator.",
  r"$\alpha\wedge\star_g\beta=\langle\alpha,\beta\rangle_g\,\mathrm{vol}_g$",
  r"$\star_g^{\,2}=-I$, $C_1^2=-I$; orientation reversal gives $h^*\star_gh^*=-\star_g$"),
 ("euler-lagrange", "Euler–Lagrange · Hamilton — action and evolution",
  "An action fixes the motion by requiring its first variation to vanish.",
  "The stated finite action generates the axial carriage directly and supplies its conserved quadratic quantity.",
  r"$\frac{d}{ds}\partial_{z'}L-\partial_zL=0$",
  r"$L_{\rm ax}=\tfrac12z^T\Omega z'+\tfrac12z^THz$, giving $\Omega z'+Hz=0$, hence $z'=Sz$"),
 ("noether", "Emmy Noether — symmetry and conservation",
  "A continuous symmetry of the action carries a quantity that motion preserves.",
  "The root’s metric-preserving flow has an explicit Noether charge for the v10 oscillator action. Conservation holds along its stated equations of motion.",
  r"$\frac{dJ_X}{ds}=0$",
  r"$S^TH+HS=0$, $J=z'^THSz$, $\frac{dJ}{ds}=0$ on $z''=z$"),
 ("dirac-adm", "Dirac · Arnowitt–Deser–Misner — constrained dynamics",
  "Different ways of advancing a spacetime slice must obey one consistent constraint algebra.",
  "Gravity and electromagnetism share one canonical state and bracket. The classical $C^\\infty$ construction closes on $\\mathbb T^3$; the [[Lean theorem|/proofs/minimum-mechanics/]] retains its seven explicit premises.",
  r"Pure gravity: $\{H[N],H[M]\}=D[w]$",
  r"$\{H[N],H[M]\}=D[w]-G_{\rm EM}[w^iA_i]$, where $w^i=\gamma^{ij}(N\partial_jM-M\partial_jN)$"),
])
S1_NOTE = ("The four-dimensional UFT read above and the earlier [[Suture construction|/proofs/smooth-completion/]] have different domains. "
           "Suture’s regular branch has $\\operatorname{rank}D\\mathcal S_\\Pi=16$ and $b(g,F)<|\\chi|$. "
           "The canonical bracket row belongs to that branch. The radar row belongs to a flat accelerated chart.")

S2 = ("quantum-gauge", "2. Quantum states, matter, and gauge fields", [
 ("dirac-spinor",
  "Dirac — relativistic spinors",
  "A full spatial turn changes a spinor’s sign. A second turn returns the spinor to its starting value.",
  "Four real matrices built from the root satisfy the spacetime Clifford relations. In the coframe’s magnetic field the minimally coupled Dirac operator gives the tree-level gyromagnetic factor 2. [[UFT R7 §§3.2–3.5|@UFT_PDF@#page=12]] gives the matrices, spin lift and charged operator. The [[2+1 laboratory|@LAB@?carrier=dirac]] illustrates spectral evolution on its own carrier.",
  "$(i\\gamma^\\mu D_\\mu-m)\\psi=0$ in natural units",
  "$\\{\\Gamma_a,\\Gamma_b\\}=2\\eta_{ab}I$, $\\eta=\\mathrm{diag}(-1,1,1,1)$; $R(2\\pi)=-I$, $R(4\\pi)=I$"),
 ("yang-mills", "Yang–Mills — non-Abelian gauge theory",
  "A gauge connection compares internal states across space, and its curvature records the dependence on the path.",
  "[[UFT R7 §§6.3, 7.1|@UFT_PDF@#page=24]] assembles the standard gauge kinetic terms on the coframe metric. The gauge groups, representations and couplings enter as declared inputs. The [[SU(3) laboratory|@LAB@?carrier=su3]] checks link covariance and loop traces. The continuum mass gap remains open here.",
  r"$F_A=dA+A\wedge A,\ D_A\star F_A=0$, in an anti-Hermitian convention",
  r"$U_{xy}\mapsto G_xU_{xy}G_y^\dagger$; $\operatorname{tr}\prod_{\ell}U_{xy}$ is unchanged around a closed loop"),
 ("higgs", "Brout–Englert–Higgs — electroweak mass",
  "The Higgs vacuum gives the weak bosons mass while retaining a massless photon direction.",
  "A local algebra map identifies the root doublet with the weak doublet and sends the positive golden-ratio eigenline to the neutral Higgs vacuum direction. Yukawa invariance and anomaly cancellation fix the hypercharge ratios under the stated matter assignments. The vacuum scale and couplings are inputs. [[UFT R7 §§4–5|@UFT_PDF@#page=15]] and the [[neutral mass matrix|@LAB@?carrier=higgs]] give the two calculations.",
  r"$m_W=g_2v/2,\ m_Z=v\sqrt{g_2^2+g_Y^2}/2$",
  r"$M_{\rm neutral}=\tfrac{v^2}{4}uu^T$, $u=(g_2,-g_Y)^T$; $\det M_{\rm neutral}=0$"),
 ("coupled-emd", "Einstein–Maxwell–Dirac — coupled matter",
  "The charged spinor contributes current and stress to the very fields that govern its motion.",
  "[[UFT R7 §9.3.1|@UFT_PDF@#page=32]] constructs a massless null wave that solves all three coupled equations. Sampling the wave in the displayed gauge gives a record of its steps. A law for deriving the next coupled source from a previous record remains open (O-14).",
  r"$T=T_{\rm EM}+T_{\rm Dirac}$, with the Dirac current sourcing Maxwell’s equation",
  "The spinor current supplies Maxwell’s source, $j^v=-1$. The electromagnetic and spinor stresses together supply Einstein’s source."),
 ("schrodinger", "Schrödinger — quantum evolution",
  "The Hamiltonian determines how a quantum state’s amplitudes and phases evolve.",
  "Native unitary evolution supplies a concrete distinction between the return of a ray and the return of its state vector. The harmonic-oscillator witness records that distinction exactly.",
  r"$i\hbar\partial_t\psi=\widehat H\psi$",
  r"For $T_\omega=2\pi/\omega$, $e^{-i\widehat H_\omega T_\omega/\hbar}\lvert0\rangle=-\lvert0\rangle$, while the projective state returns"),
 ("born-pauli", "Born · Pauli — probability and spin",
  "A specified quantum measurement reads probabilities from the state, while Pauli observables read its spin direction.",
  "The normalized doublet has an exact projective direction and an SU(2) lift. A central sign change preserves the direction while changing the lift.",
  r"$p(P\mid\psi)=\langle\psi,P\psi\rangle,\ \|\psi\|=1$",
  r"$n_j(z)=z^\dagger\sigma_jz$, $\|n(z)\|=1$, $n(-z)=n(z)$, $U_H(-z)=-U_H(z)$"),
 ("bell-chsh", "J. S. Bell · CHSH · Tsirelson — correlations",
  "The assumptions of a correlation model fix the correlations it can produce.",
  "The root’s two anticommuting involutions form an exact quantum witness attaining $2\\sqrt2$. Its integer certificate and explicit Bell vector are in the [[pinned CHSH proof|/proofs/checker/sources/CHSH.lean]].",
  r"Under the standard local CHSH assumptions, $\lvert\langle\mathcal B\rangle\rvert\le2$",
  r"$\mathcal B=\sqrt2(H\otimes H+S\otimes S)$, with $\langle\Phi^+\rvert\mathcal B\lvert\Phi^+\rangle=2\sqrt2$"),
 ("quantum-geometry", "Ashtekar–Lewandowski · Rovelli and collaborators — quantum geometry",
  "Quantum geometry carries connections and fluxes through states whose physical meaning must survive constraints and refinement.",
  "[[Contact Recognition|/papers/contact_recognition_continuum.pdf]] specifies compatibility, the physical quotient, and a positive spin-two readout. The [[continuum interface|/papers/continuum-closure-covariant-lqg-v1.1.pdf]] retains its premises and its fixed-packet overlap obligation.",
  r"Native construction: connection holonomies $h_e=\mathcal P\exp\int_eA$, with a physical quotient formed under the rigging-map hypotheses",
  r"$F_{\rm comp}=0$ together with $W_2[P_{\rm phys}]=Z_h^{-1}\Pi^{(2)}$, $Z_h^{-1}>0$"),
])
S2_NOTE = ("The Bell row connects the recognizable theorem to the actual $H,S$ matrices already used by the architecture. "
           "The named saturation witness is $\\Phi^+=(\\lvert00\\rangle+\\lvert11\\rangle)/\\sqrt2$; that identity stays attached to the certificate.")

S3 = ("classical-horizons", "3. Classical motion, entropy, information, and horizons", [
 ("newton-euler", "Newton · Euler — gravitation and the three-body orbit",
  "Force changes momentum; mutual gravitation gives a worked system of moving bodies.",
  "On the hyperbolic plane of the specified [[Euler-orbit linearization|/papers/the-3-body-mirror.pdf]], sampled Newtonian evolution is conjugate to $Q^2$, and its reversor becomes the root mirror.",
  r"$\mathbf F=d\mathbf p/dt$",
  r"$e^{A_h\sigma_*}C=CQ^2$, $R_hC=CH$, with $\sigma_*=2\log\Phi/\nu$"),
 ("navier-stokes", "Navier–Stokes — fluid motion",
  "A viscous incompressible flow balances momentum transport, pressure, forcing, and dissipation.",
  "The full momentum residual is retained, and concentration scale becomes an exact logarithmic address. This is the stated residual and scale adapter.",
  r"$\partial_tu+(u\cdot\nabla)u-\nu\Delta u+\nabla p=f,\ \nabla\cdot u=0$",
  r"$\Delta_{\rm NS}=0$; $\Lambda_{\rm NS}(q)=\log(q_*/q)$, so $\Lambda_{\rm NS}(\Phi^{-2}q)=\Lambda_{\rm NS}(q)+2\log\Phi$"),
 ("boltzmann", "Boltzmann — statistical entropy",
  "Entropy reads the multiplicity of microscopic states compatible with one macroscopic condition.",
  "A declared [[coarse read|/papers/coarse-grained-entropy-and-exterior-records-v0.1.pdf]] fixes the compatible fiber; the supplied physical measure counts it. Finite refinement identities retain the relation between coarse and finer counts.",
  r"$S_B=k_B\log\Omega$",
  r"$E(m)=\pi_{\rm th}^{-1}(m)$, $\Omega(m)=\mu(E(m))$, $S_B(m)=k_B\log\mu(\pi_{\rm th}^{-1}(m))$"),
 ("clausius", "Clausius — entropy balance",
  "Entropy accounts separately for transfer and irreversible production.",
  "The [[thermodynamic reader|/papers/thermodynamics-typed-root-of-entropy-reader-v0.2.pdf]] retains heat, work, reservoirs, entropy supply, and production in their own physical roles.",
  r"$dS=\delta Q_{\rm rev}/T,\ \Delta S_{\rm tot}\ge0$",
  r"$\nabla_\mu s^\mu=r+\sigma$, $\sigma\ge0$, with the corresponding process receipt"),
 ("shannon", "Shannon — information and recoverability",
  "A probability law measures uncertainty; a usable record preserves the distinctions its reader needs.",
  "Shannon retains its distribution and channel. The architecture’s decoder condition states exactly when a required distinction remains recoverable from a read.",
  r"$H(X)=-\sum_xp(x)\log_2p(x)$",
  r"$d_{\rm req}=\delta_{\rm req}\circ\rho$"),
 ("bekenstein-hawking", "Bekenstein · Hawking — black-hole thermodynamics",
  "A semiclassical black-hole horizon carries temperature and entropy related to its surface gravity and area.",
  "The horizon laws enter as native physical inputs. The [[exterior-record theorem|/papers/coarse-grained-entropy-and-exterior-records-v0.1.pdf]] fixes which historical distinctions a specified exterior record can resolve.",
  r"Natural units: $T_H=\kappa_H/(2\pi),\ S_{\rm BH}=A_H/4$",
  r"$P_{\rm ext}(h_1)=P_{\rm ext}(h_2)\Rightarrow R_{\rm ext}P_{\rm ext}(h_1)=R_{\rm ext}P_{\rm ext}(h_2)$"),
 ("aharonov-bohm", "Aharonov · Bohm — loop phase",
  "Coherent paths can register enclosed magnetic flux through their relative phase.",
  "An explicit connection gives [[independently adjustable local curvature and global loop transport|/papers/independent-tunability.pdf]]. The phase keeps the loop’s information available to the reader.",
  r"$\Delta\phi_{\rm AB}=\frac q\hbar\oint_\gamma A\pmod{2\pi}$",
  r"$A_a=a\eta+f(u)\,dy$, $F=f'(u)\,du\wedge dy$, $\operatorname{Hol}_{A_a}(\ell)=e^{-2\pi aC_1}$"),
])

S4 = ("structures", "4. The mathematical structures that make the references legible", [
 ("euler-phase", "Euler — phase",
  "A turn can return the visible phase while the completed traversal remains in the record.",
  "Complex phase has an exact real-matrix representation. The [[escapement|/papers/mirror-escapement-time-lift.pdf]] keeps phase return and carriage advance as separately readable coordinates.",
  r"$e^{i\alpha}=\cos\alpha+i\sin\alpha$",
  r"$U(\alpha)=I\cos\alpha+C_1\sin\alpha$; $F_{\rm esc}^{4}(\varphi,z)=(\varphi,L_{\rm ax}z)$"),
 ("fibonacci", "Fibonacci — recurrence",
  "The next state carries the previous two states into one new step.",
  "The recurrence is the integer action of $Q$; its polynomial identity fixes the same root used by the carriage.",
  r"$F_{n+2}=F_{n+1}+F_n$",
  r"$Q(F_{n+1},F_n)^T=(F_{n+2},F_{n+1})^T$, $Q^2=Q+I$"),
 ("poincare", "Poincaré — winding and lifted return",
  "A closed loop returns its position while retaining an integer winding class.",
  "[[UFT R7 §9.3.1|@UFT_PDF@#page=31]] counts turns zero through eleven. The fields give one read, each central endpoint gives two parities, and an indexed record distinguishes all twelve histories. In the earlier circle construction, the [[lifted coordinate|/papers/central_lift_representation_difference_and_retained_occurrence_draft_0_1.pdf]] retains the completed cells. The loop class and the occurrence receipt keep their respective roles.",
  r"$\pi_1(S^1)\cong\mathbb Z$",
  r"$\Lambda=kT+v$, $0\le v<T$, with $[\Lambda+T]=[\Lambda]$ and an advanced lift"),
 ("riemann-zeta", "Riemann II — zeta, the critical line, and the i-machine",
  "The completed zeta function reads arithmetic through a reflected complex variable and an oscillating phase kernel.",
  "The [[cosine kernel|/papers/metric-mirror-symmetry-riemanns-i-machine-2026-09-09.pdf]] becomes the trace of the root’s phase transport. Logarithmic carriage cells retain the analytic traversal. The current RH adapter carries its separately stated status; see [[the Riemann hypothesis in this record|/riemann-hypothesis/]].",
  r"$\xi(s)=\xi(1-s),\ \Xi(t)=\xi(\tfrac12+it)$",
  r"$\rho_t(\lambda)=e^{(t\lambda/2)C_1}$, $\Xi(t)=\int_0^\infty K(\lambda)\,\tfrac12\operatorname{tr}\rho_t(\lambda)\,d\lambda$"),
 ("godel-rosser", "Gödel · Rosser — the formal horizon",
  "A formal system can preserve a sentence exactly while its axioms decide neither that sentence nor its negation.",
  "Exact encoding, decoding, proof search, and provability occupy distinct roles. The record retains which theory owns the undecided sentence.",
  r"For the stated consistent effective arithmetic theory, $T\nvdash R_T$ and $T\nvdash\neg R_T$",
  r"$\operatorname{decode}_T(\ulcorner\sigma\urcorner)=\sigma$, with the two-sided finite proof reader retaining its theory and search bound"),
])

SECTIONS = [(S1, S1_NOTE), (S2, S2_NOTE), (S3, None), (S4, None)]

KEPT_APART = [
 "The equation pairs keep their native types. $G_{\\rm root}$, the Einstein tensor, and the electromagnetic Gauss generator carry distinct labels. The mirror $H$ and a Hamiltonian $\\widehat H$ keep distinct offices.",
 "The two mechanics actions stay identifiable. The first-order $L_{\\rm ax}$ generates $z'=Sz$. The Noether row uses v10’s separately specified oscillator action and its equation $z''=z$. On the axial orbit, its additional identity is $J=E=-z^THz$.",
 "Riemann’s analytic row carries two different accomplishments. The phase-trace representation is an explicit construction in [[Metric Mirror Symmetry|/papers/metric-mirror-symmetry-riemanns-i-machine-2026-09-09.pdf]]. The [[Riemann hypothesis register|/riemann-hypothesis/]] marks this record’s statement Offered. The adapter remains open.",
]

NAV = ('<a href="/">Home</a><a href="/unified-field-theory/">Field Theory</a><a href="/roster/" aria-current="page">Roster</a>'
       '<a href="/proofs/uft-continuation/">Lean sources</a><a href="/verify">Verify</a><a href="/library">Library</a>'
       '<a href="/notice/">Notice</a><a href="/about">About</a>')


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
                     "datePublished": DATE, "dateModified": "2026-12-09", "author": {"@type": "Person", "name": "Anthony Vito Coppa"},
                     "isPartOf": {"@type": "WebSite", "name": "Coppalini Architecture", "url": "https://eulershiddenl.ink/"}},
                    ensure_ascii=False, separators=(",", ":"))
    page = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Anthony Vito Coppa">
<meta name="description" content="{html.escape(DESC)}">
<link rel="canonical" href="https://eulershiddenl.ink/roster/"><title>{html.escape(TITLE)} &mdash; Coppalini Architecture</title>
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/svg+xml" href="/coppalini-seam-matrix-favicon.svg"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest"><meta name="theme-color" content="#f7f3eb">
<link rel="stylesheet" href="/assets/site.css"><link rel="stylesheet" href="/assets/proof-led-r59.css"><link rel="stylesheet" href="/assets/capstone.css">
{READER_KEY_CSS}
<meta property="og:type" content="article"><meta property="og:site_name" content="Coppalini Architecture"><meta property="og:title" content="{html.escape(TITLE)} &mdash; Coppalini Architecture"><meta property="og:description" content="{html.escape(DESC)}"><meta property="og:url" content="https://eulershiddenl.ink/roster/">
<script type="application/ld+json">{ld}</script>
</head><body class="r59 r60 roster-page"><a class="skip-link" href="#main">Skip to content</a>
<header class="site-header"><div class="header-inner"><a class="brand" href="/">Coppalini Architecture</a><nav class="primary-nav" aria-label="Primary">{NAV}</nav></div></header>
<div class="eq-band" aria-hidden="true"><div class="eq-gradient"></div><div class="eq-ruler"></div></div>
<main id="main">
<section class="r59-section home-entry home-plain roster-top" aria-labelledby="roster-title"><p class="eyebrow">Roster</p><h1 id="roster-title">Back of the card</h1>
<div class="home-entry-body"><p class="home-entry-lead">Where the recognizable theories fit, and how.</p><p>{R(LEAD)}</p>
<p class="home-entry-links">{"".join(toc)}<a href="#kept-apart">Kept apart</a></p>
{READER_KEY}</div></section>
{"".join(sec_html)}
<section class="r59-section roster-section" id="kept-apart" aria-labelledby="kept-apart-title"><h2 id="kept-apart-title">Kept apart</h2><ul class="roster-kept">{kept}</ul>
<p class="home-entry-links"><a href="/unified-field-theory/">Field Theory · version 6</a><a href="/theory-of-everything/">The Theory of Everything · v10 register</a><a href="/verify">Verify the record</a><a href="/orient/">Lineage map</a></p></section>
</main>
<footer class="site-footer"><div class="footer-inner"><span>&copy; 2026 Anthony Vito Coppa &middot; Coppalini Architecture</span><nav aria-label="Secondary"><a href="/proofs/minimum-mechanics/">Proofs</a><a href="/verify">Verify</a><a href="/library">Library</a><a href="/about">About</a></nav></div></footer>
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
