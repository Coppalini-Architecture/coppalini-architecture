#!/usr/bin/env python3
"""UFT v4.2 K-checker: exact replay of the closure entries K1-K26 of Unified Field Theory,
version 1.0 of 2 December 2026 (unified_field_theory_11.tex), bound to that source.

Run:  python3 -I uft_k_check.py [--tex PATH] [--out RECEIPT.json]
(repo address: papers/unified-field-theory/ledgers/closure-horizon/uft_k_check.py; source sources/unified_field_theory_11.tex)
Needs sympy and mpmath.  The tex source is pinned by sha256 below.  K1-K20 and K22-K26 are exact
(sympy over Q(sqrt5), polynomial reduction modulo s^2+c^2=1); the Riemann cosine form in K21 and the
Planck ratio in K23 are 30-digit numerics and are typed NUMERIC.  Every entry carries a mutation
control that must be rejected.  The historical version-1 pair (check_uft.py, RESULTS.txt) is carried by
hash under UFT1: and is not replayed here.
K-index (from the receipt-line marks of the tex): K1-K5 Theorem stress items 1-5; K6-K9 Theorem
solution (metric and f; Einstein-Maxwell; df=0, d*f=0; curvature); K10-K14 Theorem motion items 1-5;
K15-K20 Theorem spin items 1-6; K21, K22 Theorem reader items 1-2 and 3-4; K23-K26 Theorem charged
items 1-4.
"""
import sys, hashlib, json, argparse, re
from pathlib import Path
import sympy as sp
from sympy import Matrix, Rational, sqrt, symbols, eye, zeros, cos, sin, I, pi, LeviCivita
from sympy.physics.quantum import TensorProduct as TP
import mpmath as mp
_simplify = sp.simplify

TEX_SHA = "be884bf9c29e167875b434b9ddd3ccc6909fb021e495d04075265b690441cf82"
UFT1 = {  # historical v1 pair: carried by hash; bytes are not in this record and are not replayed
    "check_uft.py": "fa0872804c950c56175e05e69a33e6761d6a04d51d044f05a9c82193596b5cc7",
    "RESULTS.txt": "b3c5374e6dda448e8e70934c3d23cf29289ad897a45f3b8014ca6b273475140a",
    "replay": {"pass": 129, "fail": 0},
}
ap = argparse.ArgumentParser()
_here = Path(__file__).resolve().parent
ap.add_argument("--tex", default=str(_here / "sources" / "unified_field_theory_11.tex" if (_here / "sources" / "unified_field_theory_11.tex").is_file() else _here / "unified_field_theory_11.tex"))
ap.add_argument("--out", default=None)
args = ap.parse_args()

RES = []
def ok(addr, cond, desc, kind="EXACT"):
    cond = bool(cond)
    RES.append({"id": addr, "ok": cond, "kind": kind, "desc": desc})
    print(("PASS" if cond else "FAIL"), addr, f"[{kind}]", desc)
    if not cond:
        raise SystemExit(f"{addr} failed: {desc}")
def mut(addr, cond_that_must_be_false, desc):
    c = not bool(cond_that_must_be_false)
    RES.append({"id": addr, "ok": c, "kind": "MUTATION", "desc": desc})
    print(("PASS" if c else "FAIL"), addr, "[MUTATION]", desc)
    if not c:
        raise SystemExit(f"{addr}: mutation was not rejected")
def simp(e):
    e = sp.sympify(e)
    if e.has(sp.cosh, sp.sinh, sp.tanh):
        e = e.rewrite(sp.exp)
    return sp.simplify(e)
def Z(e):
    """exact zero test of a scalar or matrix expression over Q(sqrt5, i)"""
    if isinstance(e, sp.MatrixBase):
        return all(Z(x) for x in e)
    return simp(sp.expand(sp.radsimp(sp.expand(e)))) == 0

# ---------------- source binding ----------------
tex_b = Path(args.tex).read_bytes()
tex = tex_b.decode("utf-8")
ok("K42:SRC01", hashlib.sha256(tex_b).hexdigest() == TEX_SHA, f"unified_field_theory_11.tex sha256 {TEX_SHA[:8]}")
for lab in [r"Receipt lines K1--K5.", r"Receipt lines K6--K9.", r"Receipt lines K10--K14.", r"Receipt lines K15--K20.",
            r"Receipt lines K21, K22.", r"Receipt lines K23--K26."]:
    ok("K42:SRC02:" + lab[14:-1], lab in tex, f"tex carries the line '{lab}'")
for lab in ["thm:stress", "thm:solution", "thm:motion", "thm:spin", "thm:reader", "thm:charged"]:
    ok("K42:SRC03:" + lab, "\\label{%s}" % lab in tex, f"tex carries theorem label {lab}")
ok("K42:SRC04", all(re.fullmatch(r"[0-9a-f]{64}", UFT1[k]) for k in ("check_uft.py", "RESULTS.txt")) and UFT1["replay"] == {"pass": 129, "fail": 0},
   "UFT1: historical v1 pair carried by hash (check_uft.py fa087280..., RESULTS.txt b3c5374e...), replay 129 pass / 0 fail; bytes not replayed here", "CARRIED")

# ---------------- root algebra ----------------
s5 = sqrt(5); Phi = (1 + s5) / 2; Psi = (1 - s5) / 2
Q = Matrix([[1, 1], [1, 0]]); Om = Matrix([[0, 1], [-1, 0]]); C1 = -Om
G = Q * Om - Om * Q; H = G / s5; S = Om * H
L = (Q + 2 * eye(2)) / s5
I2 = eye(2)
ok("K42:ROOT", G == Matrix([[-2, 1], [1, 2]]) and Z(H * H - I2) and Z(S * S - I2) and Z(C1 * C1 + I2)
   and Z(C1 * H + H * C1) and Z(S * H + H * S) and Z(S * C1 + C1 * S) and Z(L * L - Q * Q) and G.det() == -5 and Z(S - H * C1),
   "root algebra: G=[Q,Omega], H^2=S^2=I, C1^2=-I, H,S,C1 pairwise anticommute, S=H C1, L^2=Q^2, det G=-5")
eta = sp.diag(G, I2); Chat = sp.diag(sp.zeros(2), C1)
B4 = sp.diag(S, sp.zeros(2)); J4 = sp.diag(sp.zeros(2), C1)
chi, kE, r, q, m = symbols("chi kappa_E r q m", positive=True)
c_, s_ = symbols("c_ s_", real=True)
def expm_sq(M, x, sq):
    """explicit exp(x M) for M^2 = sq*I: cos/sin for sq=-1, cosh/sinh for sq=+1"""
    n = M.shape[0]
    return (cos(x) * eye(n) + sin(x) * M) if sq == -1 else (sp.cosh(x) * eye(n) + sp.sinh(x) * M)
def is_exp(Ex, M, x):
    """Ex solves dEx/dx = M Ex with Ex(0) = I (hence Ex = exp(xM))"""
    return Z(sp.diff(Ex, x) - M * Ex) and Z(Ex.subs(x, 0) - eye(M.shape[0]))

# ================= K1-K5 : stress and symmetry =================
def stress_cov(Pi, ch, sign=1):
    g = Pi.T * eta * Pi; f = ch * Pi.T * Chat * Pi; gi = g.inv()
    ff = (f.T * gi * f * gi).trace()                  # f_ab f^ab
    return g, f, gi, f * gi * f.T - sign * Rational(1, 4) * g * ff
def posdet(P): return sp.diag(-1, 1, 1, 1) * P if P.det() < 0 else P
Ps = [posdet(P) for P in (Matrix([[1, 2, 0, 1], [0, 1, 3, 0], [2, 0, 1, 1], [1, 1, 0, 3]]),
                          Matrix([[2, 0, 1, 1], [1, 3, 0, 0], [0, 1, 1, 2], [1, 0, 2, 1]]),
                          Matrix([[1, 0, 0, 2], [3, 1, 0, 0], [0, 2, 1, 1], [1, 0, 3, 1]]))]
assert all(P.det() > 0 for P in Ps)
target = lambda Pi: chi**2 / 2 * Pi.T * sp.diag(-G, I2) * Pi
ok("K42:K01", all(Z(stress_cov(Pi, chi)[3] - target(Pi)) and Z((stress_cov(Pi, chi)[2] * stress_cov(Pi, chi)[3]).trace()) for Pi in Ps)
   and Z(eta.inv() * (chi**2 / 2 * sp.diag(-G, I2)) - chi**2 / 2 * sp.diag(-I2, I2)),
   "K1: T = (chi^2/2) Pi^T(-G+I2)Pi on three coframes, traceless; frame mixed stress (chi^2/2)(-I2+I2)")
mut("K42:K01m", all(Z(stress_cov(Pi, chi, sign=-1)[3] - target(Pi)) for Pi in Ps), "MUT: wrong sign of the trace term fails")
mixed = lambda Pi: stress_cov(Pi, chi)[2] * stress_cov(Pi, chi)[3]
ok("K42:K02", all(Z(mixed(Pi)**2 - chi**4 / 4 * eye(4)) for Pi in Ps), "K2: T^mu_alpha T^alpha_nu = (chi^4/4) delta on three coframes")
mut("K42:K02m", all(Z(mixed(Pi)**2 - chi**4 / 2 * eye(4)) for Pi in Ps), "MUT: chi^4/2 fails")
def hodge(g, f, sg=None):
    gi = g.inv(); sg = sp.sqrt(abs(g.det())) if sg is None else sg; fu = gi * f * gi
    return Matrix(4, 4, lambda a, b: Rational(1, 2) * sg * sum(LeviCivita(a, b, c, d) * fu[c, d] for c in range(4) for d in range(4)))
star0 = lambda Pi: s5 * chi * Pi.T * sp.diag(C1, sp.zeros(2)) * Pi
def hodge_ok(Pi):
    g = Pi.T * eta * Pi; f = chi * Pi.T * Chat * Pi; hs = hodge(g, f)
    return Z(hs - star0(Pi)) and Z(hodge(g, hs) + f)
ok("K42:K03", all(hodge_ok(Pi) for Pi in Ps), "K3: *f = sqrt5 chi Pi^T(C1+0)Pi for det Pi>0 and **f = -f, on three coframes")
mut("K42:K03m", all(Z(hodge(Pi.T * eta * Pi, chi * Pi.T * Chat * Pi) + star0(Pi)) for Pi in Ps), "MUT: opposite orientation sign fails")
idx = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
def antisym(vals):
    M_ = zeros(4, 4)
    for v, (i, j) in zip(vals, idx): M_[i, j] = v; M_[j, i] = -v
    return M_
Fg = antisym(symbols("a01 a02 a03 a12 a13 a23"))
ok("K42:K03b", Z(hodge(eta, hodge(eta, Fg)) + Fg), "K3: ** = -1 on every 2-form of the frame metric (signature (3,1))")
ei = eta.inv()
Tf = lambda F: F * ei * F.T - Rational(1, 4) * eta * (F.T * ei * F * ei).trace()
F0 = chi * Chat; sF0 = chi * s5 * sp.diag(C1, sp.zeros(2))
red = lambda e: sp.reduced(sp.expand(e), [s_**2 + c_**2 - 1], s_, c_)[1]
dT = (Tf(c_ * F0 + s_ * sF0) - Tf(F0))
ok("K42:K04", all(red(x) == 0 for x in dT) and Z(Tf(-F0) - Tf(F0)),
   "K4: T(cos a f + sin a *f) = T(f) for every a (mod s^2+c^2=1); at a = pi the field is -f and T is unchanged")
mut("K42:K04m", all(red(x) == 0 for x in (Tf(c_ * F0 + 2 * s_ * sF0) - Tf(F0))), "MUT: rescaled dual breaks the invariance")
X = Matrix(4, 4, symbols("x0:16"))
eqs = list(X.T * eta + eta * X) + list(X.T * Chat + Chat * X)
Amat, _ = sp.linear_eq_to_matrix(eqs, list(X)); ns = Amat.nullspace()
okB = all(Z(M_.T * E_ + E_ * M_) for M_ in (B4, J4) for E_ in (eta, Chat))
ok("K42:K05", len(eqs) == 32 and len(ns) == 2 and okB and Matrix.hstack(Matrix(list(B4)), Matrix(list(J4)), *ns).rank() == 2,
   "K5: 32 linear equations in 16 entries, solution space of dimension 2 = span of B=S+0 and J_Sigma=0+C1")
A_met, _ = sp.linear_eq_to_matrix(list(X.T * eta + eta * X), list(X))
mut("K42:K05m", len(A_met.nullspace()) == 2, "MUT: the metric condition alone leaves a space of dimension 6, not 2")

# ================= K6-K9 : the solution AdS2 x S2 =================
t, rho, th, ph = symbols("t rho theta phi", real=True)
X4 = [t, rho, th, ph]
Nn = Matrix([[1 / sqrt(2), 1 / sqrt(10)], [0, 2 / sqrt(10)]])
D4 = sp.diag(r * sp.cosh(rho), r, r, r * sp.sin(th))
Pi = sp.diag(Nn, I2) * D4
gS = (Pi.T * eta * Pi).applyfunc(simp)
fS = (chi * Pi.T * Chat * Pi).applyfunc(simp)
ok("K42:K06", Z(Nn.T * G * Nn - sp.diag(-1, 1)) and Z(gS - sp.diag(-r**2 * sp.cosh(rho)**2, r**2, r**2, r**2 * sp.sin(th)**2))
   and Z(fS[2, 3] + chi * r**2 * sp.sin(th)) and Z(fS[3, 2] - chi * r**2 * sp.sin(th))
   and sum(1 for i in range(4) for j in range(4) if simp(fS[i, j]) != 0) == 2
   and Z(Pi.det() - r**4 * sp.cosh(rho) * sp.sin(th) / s5),
   "K6: N^T G N = diag(-1,1); g = r^2(-cosh^2 rho dt^2 + drho^2) + r^2(dtheta^2 + sin^2 theta dphi^2); f = -chi r^2 sin theta dtheta^dphi; det Pi = r^4 cosh rho sin theta/sqrt5")
mut("K42:K06m", Z(gS - sp.diag(-r**2 * sp.cosh(rho)**2, r**2, r**2, r**2)), "MUT: sphere without sin^2 theta fails")
def christoffel(g, Xc):
    gi = g.inv(); n = len(Xc)
    return [[[simp(sum(gi[a, d] * (sp.diff(g[d, b], Xc[c]) + sp.diff(g[d, c], Xc[b]) - sp.diff(g[b, c], Xc[d])) for d in range(n)) / 2)
              for c in range(n)] for b in range(n)] for a in range(n)]
Gam = christoffel(gS, X4)
def riemann(Gm, Xc):
    n = len(Xc)
    return [[[[simp(sp.diff(Gm[a][nu][b], Xc[mu]) - sp.diff(Gm[a][mu][b], Xc[nu])
              + sum(Gm[a][mu][l] * Gm[l][nu][b] - Gm[a][nu][l] * Gm[l][mu][b] for l in range(n)))
              for nu in range(n)] for mu in range(n)] for b in range(n)] for a in range(n)]      # R^a_{b mu nu}
Rm = riemann(Gam, X4)
Ric = Matrix(4, 4, lambda b, nu: simp(sum(Rm[a][b][a][nu] for a in range(4))))
gi_S = gS.inv(); Rs = simp((gi_S * Ric).trace())
Ein_mixed = (gi_S * Ric - Rs / 2 * eye(4)).applyfunc(simp)
ffS = (fS.T * gi_S * fS * gi_S).trace()
Tmix = (gi_S * (fS * gi_S * fS.T - Rational(1, 4) * gS * ffS)).applyfunc(simp)
E_minus_kT = (Ein_mixed - kE * Tmix).applyfunc(simp)
sgn = sp.diag(-1, -1, 1, 1)
ok("K42:K07", Z(Rs) and Z(Ein_mixed - sgn / r**2) and Z(Tmix - chi**2 / 2 * sgn)
   and Z(E_minus_kT - (1 / r**2 - kE * chi**2 / 2) * sgn) and Z(E_minus_kT.subs(r, sqrt(2 / (kE * chi**2)))),
   "K7: R=0, G^mu_nu = diag(-1,-1,1,1)/r^2, T^mu_nu = (chi^2/2)diag(-1,-1,1,1); G = kappa T exactly when r^2 = 2/(kappa chi^2)")
mut("K42:K07m", Z(E_minus_kT.subs(r, sqrt(1 / (kE * chi**2)))), "MUT: r^2 = 1/(kappa chi^2) fails Einstein's equation")
def d3(F):
    return [simp(sp.diff(F[b, c], X4[a]) - sp.diff(F[a, c], X4[b]) + sp.diff(F[a, b], X4[c]))
            for a in range(4) for b in range(a + 1, 4) for c in range(b + 1, 4)]
sgS = r**4 * sp.cosh(rho) * sp.sin(th)            # sqrt|det g| on 0 < theta < pi
sf = hodge(gS, fS, sgS).applyfunc(simp)
ok("K42:K08", Z(sgS**2 + gS.det()) and all(v == 0 for v in d3(fS)) and Z(sf[0, 1] + chi * r**2 * sp.cosh(rho))
   and sum(1 for i in range(4) for j in range(i + 1, 4) if sf[i, j] != 0) == 1 and all(v == 0 for v in d3(sf)),
   "K8: df = 0; *f = -chi r^2 cosh rho dt^drho; d*f = 0")
mut("K42:K08m", all(v == 0 for v in d3((fS * rho))), "MUT: f multiplied by rho is not closed")
Pi_inv = Pi.inv()
Omg = lambda mu, nu: (Pi * Matrix(4, 4, lambda a, b: Rm[a][b][mu][nu]) * Pi_inv).applyfunc(simp)
Om_tr, Om_thph = Omg(0, 1), Omg(2, 3)
ok("K42:K09", Z(Om_tr + sp.cosh(rho) * B4) and Z(Om_thph + sp.sin(th) * J4)
   and all(Z(Omg(a, b)) for a in range(4) for b in range(a + 1, 4) if (a, b) not in [(0, 1), (2, 3)])
   and Z((1 / (chi * r**2)) * J4 * fS[2, 3] - Om_thph),
   "K9: in the frame Omega = -(1/r^2)(B vol_plane + J_Sigma vol_sphere), only along B and J_Sigma with equal weight; Omega_J = J_Sigma f/(chi r^2)")
mut("K42:K09m", Z(Om_tr + 2 * sp.cosh(rho) * B4), "MUT: doubled plane weight fails")

# ================= K10-K14 : motion =================
ok("K42:K10", Z(eta.inv() * Chat * chi - chi * J4) and Z(eta.inv() * sF0 - chi * B4),
   "K10: eta^-1 f = chi J_Sigma and eta^-1 *f = chi B in the frame")
mut("K42:K10m", Z(eta.inv() * sF0 - chi * J4), "MUT: dual read as J_Sigma fails")
tau, a_ = symbols("tau a", real=True)          # a = q chi / m
EJ = sp.diag(I2, cos(a_ * tau) * I2 + sin(a_ * tau) * C1)
ok("K42:K11", is_exp(EJ, a_ * J4, tau) and Z(EJ.T * eta * EJ - eta),
   "K11: u(tau) = e^{tau q chi J/m} u(0) solves m Du/dtau = q chi J u (d/dtau u = a J u, u(0) = u0), keeps eta(u,u); angular rate q chi/m")
mut("K42:K11m", Z(sp.diff(EJ, tau) - 2 * a_ * J4 * EJ), "MUT: rate 2 q chi/m fails")
al, gm, tt = symbols("alpha g tau_", real=True)
ok("K42:K12", Z(eta.inv() * (cos(al) * chi * Chat + sin(al) * sF0) - chi * (cos(al) * J4 + sin(al) * B4)) and Z(J4 * B4 - B4 * J4),
   "K12: the duality turn gives the force chi(cos a J + sin a B); [J_Sigma, B] = 0")
EJq = sp.diag(I2, cos(q * tt) * I2 + sin(q * tt) * C1)
EBg = sp.diag(sp.cosh(gm * tt) * I2 + sp.sinh(gm * tt) * S, I2)
prod = EJq * EBg
ok("K42:K12b", is_exp(EJq, q * J4, tt) and is_exp(EBg, gm * B4, tt) and is_exp(prod, q * J4 + gm * B4, tt),
   "K12: e^{tau(qJ+gB)} = e^{tau qJ} e^{tau gB}: a turn times a boost")
mut("K42:K12m", is_exp(EJq * EBg.subs(gm, 2 * gm), q * J4 + gm * B4, tt),
    "MUT: boost rate 2g does not solve the equation")
th0, pd, td = symbols("theta0 phidot tdot", real=True)
u4 = [td, 0, 0, pd]; fud = gi_S * fS
rs = [simp((m * sum(Gam[mu][a][b] * u4[a] * u4[b] for a in range(4) for b in range(4))
                   - q * sum(fud[mu, nu] * u4[nu] for nu in range(4))).subs({rho: 0, th: th0})) for mu in range(4)]
pdot = q * chi / (m * sp.cos(th0)); tdot = sp.sqrt(1 + r**2 * sp.sin(th0)**2 * pdot**2) / r
g0 = gS.subs({rho: 0, th: th0})
ok("K42:K13", all(Z(x.subs(pd, pdot)) for x in rs) and Z((g0[0, 0] * td**2 + g0[3, 3] * pd**2).subs({pd: pdot, td: tdot}) + 1) and not Z(rs[2]),
   "K13: rho=0, theta=theta0, dphi/dtau = q chi/(m cos theta0), dt/dtau = sqrt(1+r^2 sin^2 theta0 phidot^2)/r solves m(Du/dtau) = q f u with g(u,u) = -1")
mut("K42:K13m", Z(rs[2].subs(pd, 2 * pdot)), "MUT: doubled angular rate fails the theta equation")
pp = symbols("varphi", real=True)
Rph = lambda p_: cos(p_ / 2) * I2 + sin(p_ / 2) * C1
ok("K42:K14", is_exp(Rph(pp), C1 / 2, pp) and Z(Rph(pp) * Rph(pp) - (cos(pp) * I2 + sin(pp) * C1)) and Z(Rph(2 * pi) + I2) and Z(Rph(4 * pi) - I2),
   "K14: R(phi) = e^{(phi/2)C1}, R^2 = e^{phi C1}, R(2 pi) = -I = U_pi, R(4 pi) = I")
mut("K42:K14m", Z(Rph(2 * pi) - I2), "MUT: R(2 pi) = +I fails")

# ================= K15-K20 : spin =================
Ms = Matrix([[symbols("ma"), symbols("mb")], [symbols("mb"), symbols("md")]])
Asy, _ = sp.linear_eq_to_matrix(list(S.T * Ms + Ms * S), list(symbols("ma mb md")))
nsS = Asy.nullspace()
ev = S.eigenvects(); lines = [v for (_, _, vs) in ev for v in vs]
ok("K42:K15", Z(C1 * H + S) and Z(C1 * H + H * C1) and len(nsS) == 1
   and Z(Matrix([G[0, 0], G[0, 1], G[1, 1]]).cross(Matrix([nsS[0][0], nsS[0][1], nsS[0][2]])) if False else Matrix([[G[0, 0] * nsS[0][1] - G[0, 1] * nsS[0][0]], [G[1, 1] * nsS[0][1] - G[0, 1] * nsS[0][2]]]))
   and len(lines) == 2 and Matrix.hstack(*lines).det() != 0 and all(Z((v.T * G * v)[0, 0]) for v in lines),
   "K15: chirality C1 H = -S; the symmetric forms kept by every e^{tS} (S^T M + M S = 0) form a line spanned by G; the two eigenlines of S are the light lines of G")
mut("K42:K15m", Z(C1 * H - S), "MUT: chirality +S fails")
ok("K42:K16", Z(Rational(1, 2) * (Phi**2 + Phi**-2) - Rational(3, 2)) and Z(Rational(1, 2) * (Phi**2 - Phi**-2) - s5 / 2)
   and Z(L * C1 * L.inv() - (Rational(3, 2) * C1 - s5 / 2 * H)) and Z(L * H * L.inv() - (-s5 / 2 * C1 + Rational(3, 2) * H))
   and Z((-L) * C1 * (-L).inv() - L * C1 * L.inv()) and Z(L * L - Q * Q),
   "K16: cosh(2 log Phi) = 3/2, sinh = sqrt5/2; L C1 L^-1 = (3/2)C1 - (sqrt5/2)H and L H L^-1 = -(sqrt5/2)C1 + (3/2)H; -L gives the same boost; L^2 = Q^2")
mut("K42:K16m", Z(L * C1 * L.inv() - (Rational(3, 2) * C1 + s5 / 2 * H)), "MUT: sign of the sinh term fails")
Gam0, Gam1, Gam2, Gam3 = TP(C1, I2), TP(H, I2), -TP(S, H), -TP(S, S)
Gs = [Gam0, Gam1, Gam2, Gam3]; eo = sp.diag(-1, 1, 1, 1)
ok("K42:K17a", all(Z(Gs[a] * Gs[b] + Gs[b] * Gs[a] - 2 * eo[a, b] * eye(4)) for a in range(4) for b in range(4)),
   "K17: Gamma_a Gamma_b + Gamma_b Gamma_a = 2 eta_o,ab I")
Ninv = sp.diag(Nn, I2).inv()
Gh = [sum((Ninv[b, a] * Gs[b] for b in range(4)), zeros(4, 4)) for a in range(4)]
ok("K42:K17", all(Z(Gh[a] * Gh[b] + Gh[b] * Gh[a] - 2 * eta[a, b] * eye(4)) for a in range(4) for b in range(4)),
   "K17: hat Gamma_a = sum_b ((N+I2)^-1)_{ba} Gamma_b satisfy {hat Gamma_a, hat Gamma_b} = 2 hat eta_ab: the metric is the Clifford square of the root")
mut("K42:K17m", all(Z(Gs[a] * Gs[b] + Gs[b] * Gs[a] - 2 * eta[a, b] * eye(4)) for a in range(4) for b in range(4)), "MUT: unhatted Gamma against hat eta fails")
w4 = Gam0 * Gam1 * Gam2 * Gam3
# e^{-(log Phi) Gamma0 Gamma1} = cosh(log Phi) I + sinh(log Phi) (S x I), (S x I)^2 = I
lift_L = ((Phi + 1 / Phi) / 2) * eye(4) + ((Phi - 1 / Phi) / 2) * TP(S, I2)
ok("K42:K18", Z(Gam0 * Gam1 + TP(S, I2)) and Z(Gam2 * Gam3 - TP(I2, C1)) and Z(w4 + TP(S, C1)) and Z(w4 * w4 + eye(4))
   and Z((Gam2 * Gam3) * w4 + Gam0 * Gam1) and Z((Gam0 * Gam1) * w4 - Gam2 * Gam3)
   and is_exp(TP(I2, Rph(pp)), (Gam2 * Gam3) / 2, pp) and Z(TP(S, I2) * TP(S, I2) - eye(4)) and Z(lift_L - TP(L, I2)),
   "K18: Gamma0 Gamma1 = -S x I, Gamma2 Gamma3 = I x C1, w = -S x C1, w^2 = -I, duality relations; e^{(phi/2)Gamma2Gamma3} = I x R(phi); e^{-(log Phi)Gamma0Gamma1} = L x I")
mut("K42:K18m", Z(w4 - TP(S, C1)), "MUT: w = +S x C1 fails")
Ug = Matrix(4, 4, symbols("u0:16"))
eqc = [e_ for G_ in Gs for e_ in (Ug * G_ - G_ * Ug)]
Ac, _ = sp.linear_eq_to_matrix(eqc, list(Ug)); nsc = Ac.nullspace()
ok("K42:K19", len(eqc) == 64 and len(nsc) == 1 and Z(nsc[0] - nsc[0][0] * Matrix(list(eye(4)))),
   "K19: real matrices commuting with all Gamma_a: 64 equations, solution space of dimension 1, the multiples of I")
mut("K42:K19m", len(Ac.nullspace()) == 2, "MUT: dimension 2 fails")
eoi = eo.inv(); Gup = [eoi[a, a] * Gs[a] for a in range(4)]
rep = lambda Xm: sum((Rational(1, 4) * (eo * Xm)[a, b] * Gup[a] * Gup[b] for a in range(4) for b in range(4)), zeros(4, 4))
Xso = eoi * antisym(symbols("w01 w02 w03 w12 w13 w23"))
cm = all(Z(rep(Xso) * Gs[c] - Gs[c] * rep(Xso) - sum((Gs[d] * Xso[d, c] for d in range(4)), zeros(4, 4))) for c in range(4))
Jeo = sp.diag(sp.zeros(2), C1); fab = eo * (chi * Jeo)
Pauli = sum((Rational(1, 2) * fab[a, b] * Gup[a] * Gup[b] for a in range(4) for b in range(4)), zeros(4, 4))
rJ = rep(Jeo)
ok("K42:K20a", cm and Z(rJ * rJ + Rational(1, 4) * eye(4)) and Z(Pauli - 2 * rep(chi * Jeo))
   and Z(expm_sq(rJ * 2, pi, -1) + eye(4)),
   "K20: [rep X, Gamma_c] = Gamma_d X^d_c for generic X in so(1,3); rep(J_Sigma)^2 = -I/4 so e^{2 pi rep J_Sigma} = -I; Pauli term (1/2) f_ab Gamma^a Gamma^b = 2 rep(chi J_Sigma): g = 2")
mut("K42:K20am", Z(Pauli - rep(chi * Jeo)), "MUT: Pauli term = rep(chi J) (g = 1) fails")
Ssym = Matrix(4, 4, lambda i, j: sp.Symbol("s%d%d" % (min(i, j), max(i, j))))
Csym = antisym(symbols("c01 c02 c03 c12 c13 c23"))
DD = Ssym + Csym / 2
sq = sum((Gup[a] * Gup[b] * DD[a, b] for a in range(4) for b in range(4)), zeros(4, 4))
ok("K42:K20b", Z(sq - sum((eoi[a, b] * Ssym[a, b] for a in range(4) for b in range(4))) * eye(4)
                 - sum((Rational(1, 2) * Gup[a] * Gup[b] * Csym[a, b] for a in range(4) for b in range(4)), zeros(4, 4))),
   "K20: (Gamma^a D_a)^2 = eta^ab D_(a D_b) + (1/2) Gamma^a Gamma^b [D_a, D_b]")
Aas = antisym(symbols("f01 f02 f03 f12 f13 f23")); Fs = eoi * Aas
Sv = Matrix(symbols("S0:4")); uv = Matrix(symbols("U0:4")); gg = symbols("gfac")
dS = (q / m) * (gg / 2 * Fs * Sv + (1 - gg / 2) * uv * (Sv.T * eo * Fs * uv)[0, 0]); du = (q / m) * Fs * uv
dSu = (dS.T * eo * uv)[0, 0] + (Sv.T * eo * du)[0, 0]; uu = (uv.T * eo * uv)[0, 0]
ok("K42:K20c", Z(dSu - (q / m) * (1 - gg / 2) * (1 + uu) * (Sv.T * eo * Fs * uv)[0, 0]) and Z(dSu.subs(gg, 2)),
   "K20: d(S.u)/dtau = (q/m)(1-g/2)(1+u.u)(S.Fu): zero at u.u = -1 for every g; at g = 2 the S equation is the Lorentz force equation")
mut("K42:K20cm", Z(dSu.subs(gg, 1)), "MUT: g = 1 does not keep S.u at generic u.u")
S0v = Matrix(symbols("T0:4")); u0v = Matrix(symbols("V0:4"))
Sn, un = EJ * S0v, EJ * u0v
ok("K42:K20d", Z(sp.diff(Sn, tau) - a_ * J4 * Sn) and Z(sp.diff(un, tau) - a_ * J4 * un) and Z((Sn.T * eta * un)[0, 0] - (S0v.T * eta * u0v)[0, 0]),
   "K20: S and u turn by the same e^{tau q chi J/m} (g = 2) and eta(S,u) is kept")

# ================= K21-K22 : reader =================
lam, tp = symbols("lambda t", real=True)
rho_t = lambda tv, lv: cos(tv * lv / 2) * I2 + sin(tv * lv / 2) * C1
ok("K42:K21a", is_exp(rho_t(tp, lam), tp * C1 / 2, lam) and Z(rho_t(tp, lam) - Rph(tp * lam)) and Z(rho_t(tp, lam).trace() / 2 - cos(tp * lam / 2)),
   "K21: rho_t(lambda) = e^{(t lambda/2)C1} = R(t lambda); (1/2) tr rho_t(lambda) = cos(t lambda/2)")
xs = symbols("x", positive=True)
psiN = sum(sp.exp(-pi * n**2 * xs) for n in range(1, 4))
Ux = xs**Rational(3, 2) * sp.diff(psiN, xs)
Kl = 4 * sp.exp(-lam / 4) * sp.diff(Ux.subs(xs, sp.exp(lam)), lam)
integrand = 4 * sp.diff(Ux, xs).subs(xs, sp.exp(lam)) * sp.exp(-lam / 4) * sp.exp(lam)
ok("K42:K21b", Z(sp.expand(sp.powsimp(Kl - integrand))), "K21: x = e^lambda carries Riemann's integrand 4 d/dx(x^{3/2} psi') x^{-1/4} dx to K(lambda) dlambda term by term (psi truncated at n=3, exact)")
mut("K42:K21bm", Z(sp.expand(sp.powsimp(Kl - 2 * integrand))), "MUT: factor 2 on the integrand fails")
mp.mp.dps = 30
def Xi_num(tv):
    s = mp.mpf(1) / 2 + 1j * mp.mpf(tv)
    return mp.mpf(1) / 2 * s * (s - 1) * mp.pi**(-s / 2) * mp.gamma(s / 2) * mp.zeta(s)
def Xi_int(tv):
    Ufn = lambda x: x**mp.mpf(1.5) * sum(-mp.pi * n * n * mp.e**(-mp.pi * n * n * x) for n in range(1, 9))
    f = lambda x: 4 * mp.diff(Ufn, x) * x**(-mp.mpf(1) / 4) * mp.cos(mp.mpf(tv) / 2 * mp.log(x))
    return mp.quad(f, [1, 2, 4, 8, 30])
ok("K42:K21c", all(abs(Xi_num(tv) - Xi_int(tv)) < mp.mpf(10)**-18 for tv in (0, 5, 14)),
   "K21: Xi(t) = 4 int_1^inf d/dx(x^{3/2} psi') x^{-1/4} cos((t/2) log x) dx at t = 0, 5, 14 (mp.dps 30, difference < 1e-18)", "NUMERIC")
mut("K42:K21cm", abs(Xi_num(5) - 2 * Xi_int(5)) < mp.mpf(10)**-18, "MUT: factor 2 on the integral fails")
kap = pi / sp.log(Phi); tPhi = 4 * kap
ok("K42:K21d", Z(2 * kap * lam * C1 - tPhi * lam / 2 * C1) and Z(H * rho_t(tp, lam) * H - rho_t(-tp, lam)) and Z(rho_t(-tp, lam) - rho_t(tp, lam).T)
   and Z(H * (sp.cosh(lam) * I2 + sp.sinh(lam) * S) * H - (sp.cosh(lam) * I2 - sp.sinh(lam) * S)) and Z(rho_t(tp, lam).trace() - rho_t(-tp, lam).trace()),
   "K21: seam holonomy e^{2 kappa lambda C1} = rho_{t_Phi}(lambda), t_Phi = 4 pi/log Phi; H rho_t H = rho_{-t} = rho_t^T; H e^{lambda S} H = e^{-lambda S}; half-traces even")
mut("K42:K21dm", Z(H * rho_t(tp, lam) * H - rho_t(tp, lam)), "MUT: H rho_t H = rho_t fails")
Ee = symbols("Ee", positive=True)
eS = lambda E_: (E_ + 1 / E_) / 2 * I2 + (E_ - 1 / E_) / 2 * S         # e^{lambda S} at E = e^lambda
lg = sp.log(Phi)
ok("K42:K22a", Z(eS(Phi) - L) and Z(eS(Phi**2) - Q**2) and Z(eS(Phi**3) - L**3) and all(Z(eS(Phi**(2 * k)) - Q**(2 * k)) for k in range(1, 6))
   and Z(lam / lg - 2 * (lam / (2 * lg))) and Z(rho_t(tPhi, lam).trace() / 2 - cos(2 * pi * lam / lg)),
   "K22: u_pi = 2 u_Phi; e^{lambda S} = L, Q^2, L^3 at u_pi = 1,2,3 and Q^{2k} at u_Phi = k (k = 1..5); phase read (1/2) tr rho_{t_Phi} = cos 2 pi u_pi")
vv = symbols("v", real=True)
ok("K42:K22b", all(Z(rho_t(tPhi, vv + k * 2 * lg) - rho_t(tPhi, vv)) for k in range(-3, 4))
   and all(Z(eS(Ee * Phi**(2 * k)) - eS(Ee) * Q**(2 * k)) for k in range(0, 5)) and all(not Z(Q**(2 * k) - I2) for k in range(1, 6)),
   "K22: on Riemann's cells lambda = v + kT, T = 2 log Phi, the phase read returns, rho_{t_Phi}(v+kT) = rho_{t_Phi}(v), while the axial read advances, e^{(v+kT)S} = e^{vS} Q^{2k}, Q^{2k} != I")
mut("K42:K22bm", all(Z(eS(Ee * Phi**(2 * k)) - eS(Ee)) for k in range(1, 3)), "MUT: axial read returning to the cell fails")
zc = symbols("zc")
mob = lambda M_, z_: (M_[0, 0] * z_ + M_[0, 1]) / (M_[1, 0] * z_ + M_[1, 1])
chi_ax = lambda z_: (Phi - z_) / (z_ + 1 / Phi)
ok("K42:K22c", simp(sp.radsimp(sp.together(chi_ax(mob(eS(Ee), zc)) - chi_ax(zc) / Ee**2))) == 0 and Z(Psi + 1 / Phi),
   "K22: chi_ax(e^{lambda S} z) = e^{-2 lambda} chi_ax(z), chi_ax(z) = (Phi - z)/(z + Phi^-1) = (Phi - z)/(z - Psi): log(Phi/|chi_ax|) moves by 2 lambda")
mut("K42:K22cm", simp(sp.radsimp(sp.together(chi_ax(mob(eS(Ee), zc)) - chi_ax(zc) / Ee))) == 0, "MUT: e^{-lambda} in place of e^{-2 lambda} fails")

# ================= K23-K26 : charged spin =================
Ap = chi * r**2 * (cos(th) - 1); Am = chi * r**2 * (cos(th) + 1); nq = 2 * q * chi * r**2
ok("K42:K23", Z(sp.diff(Ap, th) - fS[2, 3]) and Z(sp.diff(Am, th) - fS[2, 3]) and Z(Ap.subs(th, 0)) and Z(Am.subs(th, pi)) and Z(Ap - Am + 2 * chi * r**2)
   and Z(nq.subs(r, sqrt(2 / (kE * chi**2))) - 4 * q / (kE * chi)) and Z(kE * (4 * q / (kE * chi))**2 / (8 * q**2) - 2 / (kE * chi**2))
   and Z(-4 * pi * chi * r**2 + 2 * pi * nq / q),
   "K23: dA_pm = f; A_+ vanishes at theta=0, A_- at theta=pi; A_+ - A_- = -2 chi r^2 dphi; n = 2 q chi r^2 = 4q/(kappa chi); r^2 = kappa n^2/(8 q^2); flux of f = -4 pi chi r^2 = -2 pi n/q")
mut("K42:K23m", Z(nq.subs(r, sqrt(2 / (kE * chi**2))) - 2 * q / (kE * chi)), "MUT: n = 2q/(kappa chi) fails")
Gn, al_f = symbols("G_N alpha_f", positive=True)
alpha_inv = mp.mpf("137.035999177"); rP = mp.sqrt(alpha_inv) / 2
ok("K42:K23b", Z((8 * pi * Gn) / (8 * (4 * pi * al_f)) - Gn / (4 * al_f)) and mp.mpf("5.85") < rP < mp.mpf("5.86"),
   f"K23: n=1, kappa = 8 pi G, q^2 = 4 pi alpha: r^2 = G/(4 alpha), r = {mp.nstr(rP, 5)} l_P at alpha^-1 = 137.035999177", "NUMERIC")
Eo = sp.diag(r * sp.cosh(rho), r, r, r * sp.sin(th)); Eoi = Eo.inv()
go = (Eo.T * eo * Eo).applyfunc(simp)
Gamo = christoffel(go, X4)
omega = [Matrix(4, 4, lambda a, b: simp(sum(Eo[a, nu] * (sp.diff(Eoi[nu, b], X4[mu_]) + sum(Gamo[nu][mu_][lm] * Eoi[lm, b] for lm in range(4))) for nu in range(4))))
         for mu_ in range(4)]
Sig = [sum((Rational(1, 4) * (eo * omega[mu_])[a, b] * Gup[a] * Gup[b] for a in range(4) for b in range(4)), zeros(4, 4)).applyfunc(simp) for mu_ in range(4)]
ok("K42:K24a", Z(go - gS) and all(Z(eo * omega[mu_] + (eo * omega[mu_]).T) for mu_ in range(4))
   and all(Z(Sig[mu_] * Gup[c] - Gup[c] * Sig[mu_] + sum((omega[mu_][c, d] * Gup[d] for d in range(4)), zeros(4, 4))) for mu_ in range(4) for c in range(4)),
   "K24: orthonormal coframe diag(r cosh rho, r, r, r sin theta) gives g; omega_{mu ab} antisymmetric; Sigma_mu = (1/4) omega_{mu ab} Gamma^a Gamma^b satisfies [Sigma_mu, Gamma^c] = -omega_mu^c_d Gamma^d")
mut("K42:K24am", all(Z(Sig[mu_] * Gup[c] - Gup[c] * Sig[mu_] - sum((omega[mu_][c, d] * Gup[d] for d in range(4)), zeros(4, 4))) for mu_ in range(4) for c in range(4)),
    "MUT: opposite sign in the commutator fails")
psis = Matrix([sp.Function("p%d" % i)(*X4) for i in range(4)])
Aph = chi * r**2 * cos(th)
def Dfull(ps):
    out = zeros(4, 1)
    for a in range(4):
        out += Gup[a] * Eoi[a, a] * (sp.diff(ps, X4[a]) + Sig[a] * ps - (I * q * Aph * ps if a == 3 else zeros(4, 1)))
    return out.applyfunc(simp)
Dp_claim = lambda ps: (-TP(C1, I2)) * sp.diff(ps, t) / (r * sp.cosh(rho)) + TP(H, I2) * (sp.diff(ps, rho) + sp.tanh(rho) / 2 * ps) / r
def Dsph_full(ps, cot=True):
    return (TP(I2, H) * (sp.diff(ps, th) + (sp.cot(th) / 2 * ps if cot else zeros(4, 1))) + TP(I2, S) * (sp.diff(ps, ph) - I * q * Aph * ps) / sp.sin(th)) / r
Dc = lambda ps, cot=True: Dp_claim(ps) + (-TP(S, I2)) * Dsph_full(ps, cot)
ok("K42:K24b", all(simp(x) == 0 for x in (Dfull(psis) - Dc(psis))),
   "K24: D = Gamma^a E_a^mu(d_mu + Sigma_mu - i q A_mu) = D_plane + (-S x I)(I x D_sphere), D_sphere = (1/r)[H(d_theta + (1/2)cot theta) + S(d_phi - i q A_phi)/sin theta], A = chi r^2 cos theta dphi")
mut("K42:K24bm", all(simp(x) == 0 for x in (Dfull(psis) - Dc(psis, cot=False))), "MUT: dropping the (1/2)cot theta spin-connection term fails")
dp, dq_, mus, uq, vq = symbols("dp dq mu_s uq vq", real=True)
Xs = -TP(S, I2); Dpl = TP(dp * C1 + dq_ * H, I2); Dsq = TP(I2, uq * H + vq * S)
ok("K42:K24c", Z(Dpl * Xs + Xs * Dpl) and Z(Xs * Xs - eye(4)) and Z((Dpl + I * mus * Xs)**2 - (Dpl**2 - mus**2 * eye(4))) and Z((Dpl + Xs * Dsq)**2 - (Dpl**2 + Dsq**2)),
   "K24: D_plane anticommutes with -S x I; D^2 = D_plane^2 + I x D_sphere^2; (D_plane + i mu chi_p)^2 = D_plane^2 - mu^2: a sphere mode D_sphere^2 = -mu^2 gives a plane Dirac field of mass M^2 = m^2 + mu^2")
mut("K42:K24cm", Z(Dpl * Xs - Xs * Dpl), "MUT: D_plane commuting with -S x I fails")
# K25-K26 on the sphere: s = sin(theta/2), c = cos(theta/2), reduction modulo s^2 + c^2 = 1
dth = lambda F: sp.diff(F, s_) * c_ / 2 - sp.diff(F, c_) * s_ / 2
sinT, cosT = 2 * s_ * c_, c_**2 - s_**2
Lop = lambda F, mm, aa, sgn: dth(F) + cosT / (2 * sinT) * F + sgn * (mm - aa * cosT) / sinT * F        # L_pm
def zero_mod(e):
    nn, dd = sp.fraction(sp.together(sp.expand(e)))
    return sp.reduced(sp.expand(nn), [s_**2 + c_**2 - 1], s_, c_)[1] == 0
wp = Matrix([1, -I]); wm = Matrix([1, I])
Fth = sp.Function("F")(th); mm_, aa_ = symbols("mm aa", real=True)
Dsp = lambda vec: (H * sp.diff(vec, th) + H * sp.cot(th) / 2 * vec + S * (I * mm_ - I * q * chi * r**2 * cos(th)) * vec / sp.sin(th)) / r
Lth = lambda F_, sgn: sp.diff(F_, th) + sp.cot(th) / 2 * F_ + sgn * (mm_ - aa_ * cos(th)) * F_ / sp.sin(th)
kp = simp((H * wp)[0] / wm[0]); km = simp((H * wm)[0] / wp[0])
rel_p = (Dsp(Fth * wp) - Lth(Fth, -1) * (H * wp) / r).subs(q * chi * r**2, aa_)
rel_m = (Dsp(Fth * wm) - Lth(Fth, +1) * (H * wm) / r).subs(q * chi * r**2, aa_)
ok("K42:K25a", Z(-I * C1 * wp - wp) and Z(-I * C1 * wm + wm) and Z(H * wp - kp * wm) and Z(H * wm - km * wp) and Z(kp * km - 1)
   and Z(S * wp - I * H * wp) and Z(S * wm + I * H * wm) and Z(rel_p.subs(q, aa_ / (chi * r**2))) and Z(rel_m.subs(q, aa_ / (chi * r**2))),
   "K25: -iC1 w_pm = pm w_pm; H w_pm = kappa_pm w_mp, kappa_+ kappa_- = 1; S w_pm = pm i H w_pm; D_sphere(F e^{i m phi} w_pm) = (1/r)(L_mp F) e^{i m phi} H w_pm with L_pm = d_th + (1/2)cot th pm (m - a cos th)/sin th")
zm_ok = True; zmc = {}
for n in range(1, 9):
    aa = Rational(n, 2); cnt = 0
    for p in range(n):
        mm = Rational(n - 1, 2) - p
        zm_ok &= zero_mod(Lop(s_**p * c_**(n - 1 - p), mm, aa, +1)); cnt += 1
    zmc[n] = cnt
    for k in range(-12, 13):                     # all m in a + 1/2 + Z in a window: the L_- kernel has exponent sum -n-1
        mm = aa + Rational(1, 2) + k
        al_e, be_e = mm - aa - Rational(1, 2), -mm - aa - Rational(1, 2)
        zm_ok &= (al_e + be_e == -n - 1) and not (al_e >= 0 and be_e >= 0)
ok("K42:K25", zm_ok and all(zmc[n] == n for n in zmc),
   "K25: for n = 1..8 the n spinors s^p c^{n-1-p} e^{i m phi} w_-, m = (n-1)/2 - p, are annihilated by D_sphere (L_+ F = 0 exactly); the kernel of L_- has exponents summing to -n-1 < 0, so no smooth w_+ solution; index n, one chirality")
mut("K42:K25m", zero_mod(Lop(s_ * c_**2, 0, Rational(1), +1)), "MUT: a wrong exponent pair is not a zero mode")
lv_ok = True; counts = {}; sm_ok = True
for n in range(1, 9):
    aa = Rational(n, 2)
    fams = {1: [-aa - Rational(1, 2) + j for j in range(n + 2)], 2: [-aa - Rational(3, 2) + j for j in range(n + 4)]}
    counts[n] = (len(fams[1]), len(fams[2]))
    for kk, ms in fams.items():
        for mm in ms:
            base = s_**(aa + Rational(1, 2) - mm) * c_**(aa + Rational(1, 2) + mm)
            F = sp.expand(base if kk == 1 else base * ((n + 2 * mm + 3) * s_**2 - (n - 2 * mm + 3) * c_**2))
            pl = sp.Poly(F, s_, c_)
            sm_ok &= all(e1 >= 0 and e2 >= 0 for (e1, e2) in pl.monoms())
            lv_ok &= zero_mod(Lop(Lop(F, mm, aa, -1), mm, aa, +1) + kk * (kk + n) * F)
ok("K42:K26a", sm_ok and lv_ok and all(counts[n] == (n + 2, n + 4) for n in counts),
   "K26: on w_+ (D_sphere^2 = (1/r^2) L_+ L_-), the n+2 spinors of level k=1 and the n+4 of level k=2, n = 1..8, are smooth (nonnegative exponents) and L_+ L_- F = -k(k+n) F exactly")
Fk = s_**2          # n = 1, m = -1: the k = 1 spinor s^2 c^0, with L_+ L_- F = -2 F
mut("K42:K26am", zero_mod(Lop(Lop(Fk, -1, Rational(1, 2), -1), -1, Rational(1, 2), +1) + 3 * Fk), "MUT: eigenvalue -3 in place of -k(k+n) = -2 (n=1, k=1) fails")
kq = symbols("k", positive=True)
ok("K42:K26b", Z(kq * (kq + nq) / r**2 - (2 * kq * q * chi + kq**2 / r**2)) and Z((kq**2 / r**2).subs(r, sqrt(2 / (kE * chi**2))) - kq**2 * kE * chi**2 / 2)
   and Z((kq**2 / r**2) / (2 * kq * q * chi) - kq / nq),
   "K26: k(k+n)/r^2 = 2 k q chi + k^2/r^2 with n = 2 q chi r^2; the curvature term is k^2 kappa chi^2/2; ratio curvature : Landau = k/n")
mut("K42:K26bm", Z(kq * (kq + nq) / r**2 - (kq * q * chi + kq**2 / r**2)), "MUT: Landau term k q chi fails")

n_pass = sum(1 for x in RES if x["ok"] and x["kind"] != "MUTATION")
n_mut = sum(1 for x in RES if x["ok"] and x["kind"] == "MUTATION")
n_fail = sum(1 for x in RES if not x["ok"])
print(f"K42 PASS={n_pass} MUTATIONS_REJECTED={n_mut} FAIL={n_fail}")
if args.out:
    Path(args.out).write_text(json.dumps({"date": "2026-12-05", "source": "unified_field_theory_11.tex", "source_sha256": TEX_SHA,
        "carried_v1": UFT1, "pass": n_pass, "mutations_rejected": n_mut, "fail": n_fail, "results": RES}, indent=1) + "\n", encoding="utf-8")
