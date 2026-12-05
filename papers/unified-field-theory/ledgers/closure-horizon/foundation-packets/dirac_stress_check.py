#!/usr/bin/env python3
"""Packets DSTRESS-g-01 and O22-01 (exact, sympy). Addresses DS01.., OT01..
python3 -I dirac_stress_check.py (needs sympy).  Flat background in linear coordinates; Dirac of UFT (3.1),
eta=(-,+,+,+), gamma^0=i beta, D=d-iqA, psibar=psi^dagger beta, j^nu=i q psibar gamma^nu psi, d_mu F^{mu nu}=j^nu."""
import sympy as sp
from sympy import I, Matrix, eye, zeros, sqrt, Rational as R, Function, diff, symbols
N = []
def ok(i, c, d):
    if not c: raise AssertionError(f"{i}: {d}")
    N.append(i); print("PASS", i, d)
eta = sp.diag(-1, 1, 1, 1)
s0 = eye(2); sx = Matrix([[0,1],[1,0]]); sy = Matrix([[0,-I],[I,0]]); sz = Matrix([[1,0],[0,-1]])
sig = [s0, sx, sy, sz]; sigb = [-s0, sx, sy, sz]
blk = lambda a, b, c, d: sp.Matrix(sp.BlockMatrix([[a, b], [c, d]]))
g = [blk(zeros(2), sig[m], sigb[m], zeros(2)) for m in range(4)]
beta = -I*g[0]
X = sp.symbols("x0:4", real=True)
q, m = symbols("q m", real=True)
psi = Matrix([Function(f"p{k}")(*X) for k in range(4)])
chi = Matrix([Function(f"c{k}")(*X) for k in range(4)]).T          # psi^dagger, independent function
A = [Function(f"A{k}")(*X) for k in range(4)]
d = lambda e, mu: diff(e, X[mu])
Dpsi = lambda mu: d(psi, mu) - I*q*A[mu]*psi
Dbar = lambda mu: (d(chi, mu) + I*q*A[mu]*chi)*beta                 # overline{D_mu psi}
pbar = chi*beta
Fl = [[d(A[b], a) - d(A[a], b) for b in range(4)] for a in range(4)]
Fu = [[eta[a, a]*eta[b, b]*Fl[a][b] for b in range(4)] for a in range(4)]
j = [I*q*(pbar*g[n]*psi)[0] for n in range(4)]
gl = [eta[a, a]*g[a] for a in range(4)]                             # gamma_mu (lowered)

# Dirac shell rules: solve for time derivatives
dpsi0 = -I*(-beta*sum((g[i]*d(psi, i) for i in (1, 2, 3)), zeros(4, 1)) + I*q*beta*sum((g[mu]*A[mu] for mu in range(4)), zeros(4, 4))*psi + m*beta*psi)
dpsi0 = Matrix(dpsi0)
dchi0 = I*(chi*beta*(I*q*sum((g[mu]*A[mu] for mu in range(4)), zeros(4, 4)) + m*eye(4)) + sum((d(chi, i)*beta*g[i] for i in (1, 2, 3)), zeros(1, 4)))
rule = {}
for k in range(4):
    rule[(psi[k].func, ())] = dpsi0[k]
    rule[(chi[k].func, ())] = dchi0[k]
def reduce(expr):
    funcs = {psi[k].func: ("psi", k) for k in range(4)}; funcs.update({chi[k].func: ("chi", k) for k in range(4)})
    expr = sp.expand(expr)
    for _ in range(60):
        ds = [a for a in expr.atoms(sp.Derivative) if a.expr.func in funcs and any(v == X[0] for v, c in a.variable_count)]
        if not ds: return expr
        rep = {}
        for a in ds:
            vc = dict(a.variable_count); vc[X[0]] -= 1
            rest = [v for v, c in vc.items() for _ in range(c)]
            kind, k = funcs[a.expr.func]
            base = dpsi0[k] if kind == "psi" else dchi0[k]
            rep[a] = diff(base, *rest) if rest else base
        expr = sp.expand(expr.xreplace(rep))
    raise RuntimeError("reduce did not terminate")
# EL equations of L = chi beta gamma^mu D_mu psi - m chi beta psi reproduce the rules (psi eq and conj eq)
Lag = sum(((chi*beta*g[mu]*Dpsi(mu))[0] for mu in range(4))) - m*(chi*beta*psi)[0]
Epsi = [sp.expand(diff(Lag, chi[k])) for k in range(4)]             # delta/delta chi_k  : Dirac equation
Echi = [sp.expand(diff(Lag, psi[k]) - sum(d(diff(Lag, d(psi[k], mu)), mu) for mu in range(4))) for k in range(4)]
ok("DS01", all(reduce(e) == 0 for e in Epsi) and all(reduce(e) == 0 for e in Echi),
   "Dirac equation (gamma^mu D_mu - m) psi = 0 and its conjugate, from the Euler-Lagrange equations of 3.1/8.1; the time-derivative rules solve both identically")
ok("DS02", sp.simplify(sp.expand(j[0] + q*(chi*psi)[0])) == 0, "j^0 = i q psibar gamma^0 psi = -q psi^dagger psi (U2:D13)")
# symmetric (Belinfante) stress
def Tmn(mu, nu):
    val = (pbar*gl[mu]*Dpsi(nu))[0] + (pbar*gl[nu]*Dpsi(mu))[0] - (Dbar(nu)*gl[mu]*psi)[0] - (Dbar(mu)*gl[nu]*psi)[0]
    return -R(1, 4)*val
T = [[Tmn(a, b) for b in range(4)] for a in range(4)]
ok("DS03", all(sp.expand(T[a][b] - T[b][a]) == 0 for a in range(4) for b in range(4)),
   "T_{mu nu} = -(1/4)[psibar gamma_mu D_nu psi + (mu<->nu) - overline(D_nu psi) gamma_mu psi - (mu<->nu)] is symmetric identically")
tr = reduce(sum(eta[a, a]*T[a][a] for a in range(4)))
ok("DS04", sp.expand(tr + m*(pbar*psi)[0]) == 0, "on the Dirac shell the trace is T^mu_mu = -m psibar psi: zero at m = 0 (chirally symmetric massless case)")
# energy positivity: positive-energy plane wave at rest
E0 = symbols("E0", positive=True)
# rest-frame check by direct evaluation, A=0, chi=psi^dagger
ps = Matrix([sp.exp(-I*m*X[0]), 0, I*sp.exp(-I*m*X[0]), 0])
# check it solves the Dirac eq: (gamma^0 d_0 - m) ps = 0 with A = 0
okdir = sp.simplify(sum((g[mu]*diff(ps, X[mu]) for mu in range(4)), zeros(4, 1)) - m*ps)
cs = ps.conjugate().T
T00 = -R(1,4)*((cs*beta*gl[0]*diff(ps, X[0]))[0]*2 - (diff(cs, X[0])*beta*gl[0]*ps)[0]*2)
ok("DS05", okdir == zeros(4, 1) and sp.simplify(T00 - m*(cs*ps)[0]) == 0,
   "positive-energy solution at rest: Dirac equation holds and T_00 = +m psi^dagger psi: the sign of T is fixed by positive energy")
# balance law
def div(nu):   # d^mu T_{mu nu}
    return sum(eta[mu, mu]*d(T[mu][nu], mu) for mu in range(4))
force = [sum(Fl[nu][lam]*j[lam] for lam in range(4)) for nu in range(4)]
res_minus = [reduce(div(nu) + force[nu]) for nu in range(4)]
res_plus = [reduce(div(nu) - force[nu]) for nu in range(4)]
ok("DS06", all(r == 0 for r in res_minus) and not all(r == 0 for r in res_plus),
   "on the Dirac shell d^mu T_{mu nu} = -F_{nu lambda} j^lambda (the Lorentz force on the Dirac current); the opposite sign fails")
# Maxwell stress identity and total conservation
Tem = [[sum(Fl[a][al]*Fl[b][be]*eta[al, be] for al in range(4) for be in range(4)) - R(1,4)*eta[a, b]*sum(Fl[al][be]*Fu[al][be] for al in range(4) for be in range(4)) for b in range(4)] for a in range(4)]
divF = [sum(d(Fu[mu][al], mu) for mu in range(4)) for al in range(4)]          # d_mu F^{mu al}
divTem = [sum(eta[mu, mu]*d(Tem[mu][nu], mu) for mu in range(4)) for nu in range(4)]
ok("DS07", all(sp.expand(divTem[nu] - sum(Fl[nu][al]*divF[al] for al in range(4))) == 0 for nu in range(4)),
   "for every A: d^mu T^{em}_{mu nu} = F_{nu alpha} d_mu F^{mu alpha} (the Maxwell stress of 2.1, via dF=0)")
# with Maxwell sourced: d_mu F^{mu al} = j^al the sum is T^psi + T^em, residual = (d T^psi + F j) + (d T^em - F divF) + F (divF - j)
ok("DS08", all(sp.expand(reduce(div(nu)) + divTem[nu] - sum(Fl[nu][al]*(divF[al] - j[al]) for al in range(4))) == 0 for nu in range(4)),
   "d^mu(T^psi_{mu nu} + T^em_{mu nu}) = F_{nu alpha}(d_mu F^{mu alpha} - j^alpha) on the Dirac shell: total stress is conserved exactly when (2.2b) holds")
ok("DS09", not all(reduce(div(nu) + 2*force[nu]) == 0 for nu in range(4)), "MUT: a doubled force term fails the balance")

# ---------- O22-01: coframe stress, descent, balance ----------
eps = symbols("eps")
H = Matrix(4, 4, lambda a, mu: Function(f"H{a}{mu}")(*X))          # H[A][mu]: first-order coframe variation, e = I + eps H
etaM = eta
trH = sum(H[a, a] for a in range(4))
g1 = H.T*etaM + etaM*H                                              # delta g_{mu nu} = g1[mu][nu]
Gam1 = lambda lam, mu, nu: R(1, 2)*eta[lam, lam]*(d(g1[lam, nu], mu) + d(g1[lam, mu], nu) - d(g1[mu, nu], lam))
om1 = lambda mu, a, b: -d(H[a, b], mu) + Gam1(a, mu, b)             # omega_mu^A_B to first order
omlow = lambda mu, a, b: eta[a, a]*om1(mu, a, b)
ok("OT01", all(sp.expand(omlow(mu, a, b) + omlow(mu, b, a)) == 0 for mu in range(4) for a in range(4) for b in range(4)),
   "the Levi-Civita spin connection omega_{mu AB} = eta_AA e^A_nu nabla_mu E_B^nu is antisymmetric in AB to first order in the coframe variation")
spin = lambda mu: sum((R(1, 4)*omlow(mu, a, b)*g[a]*g[b] for a in range(4) for b in range(4)), zeros(4, 4))
L0 = Lag
L1 = trH*L0 - (chi*beta*sum((g[a]*H[mu, a]*(Dpsi(mu)) for a in range(4) for mu in range(4)), zeros(4, 1)))[0] \
     + (chi*beta*sum((g[mu]*spin(mu) for mu in range(4)), zeros(4, 4))*psi)[0]
L1 = sp.expand(L1)
Eten = [[None]*4 for _ in range(4)]
for a in range(4):
    for nu in range(4):
        e_ = diff(L1, H[a, nu]) - sum(d(diff(L1, d(H[a, nu], mu)), mu) for mu in range(4))
        Eten[a][nu] = sp.expand(e_)
Tlow = T
resp = [[reduce(Eten[a][nu] - eta[nu, nu]*Tlow[a][nu]) for nu in range(4)] for a in range(4)]
resm = [[reduce(Eten[a][nu] + eta[nu, nu]*Tlow[a][nu]) for nu in range(4)] for a in range(4)]
signp = all(resp[a][nu] == 0 for a in range(4) for nu in range(4))
signm = all(resm[a][nu] == 0 for a in range(4) for nu in range(4))
ok("OT02", signp and not signm,
   "coframe variation of the Dirac action (Levi-Civita spin connection, first order about flat): delta S/delta e^A_nu = eta^{nu nu} T^{Bel}_{A nu} on the Dirac shell, all 16 components; the opposite sign fails")
ok("OT03", all(reduce(Eten[a][nu] - Eten[nu][a]*eta[nu, nu]*eta[a, a]) == 0 for a in range(4) for nu in range(4)),
   "the tetrad stress is symmetric on shell, T^{A nu} = T^{nu A} (local Lorentz invariance of the action, with the spinor transported)")
off = [sp.expand(Eten[a][nu] - eta[nu, nu]*Eten[nu][a]*eta[a, a]) for a in range(4) for nu in range(4) if a != nu]
ok("OT04", any(o != 0 for o in off), "off shell the antisymmetric part is non-zero: its vanishing is the matter equation, not an identity")
# root frame
N_ = Matrix([[1/sqrt(2), 1/sqrt(10)], [0, 2/sqrt(10)]])
Gb = Matrix([[-2, 1], [1, 2]])
ok("OT05", sp.simplify(N_.T*Gb*N_ - sp.diag(-1, 1)) == zeros(2, 2) and sp.simplify(N_.det() - 1/sqrt(5)) == 0, "N^T G N = diag(-1,1), det N = 1/sqrt5 (UFT 1.2, U2:R05)")
Lam = sp.diag(N_.inv(), eye(2)); Lam = Matrix(sp.BlockMatrix([[N_.inv(), zeros(2, 2)], [zeros(2, 2), eye(2)]]))
etah = Matrix(sp.BlockMatrix([[Gb, zeros(2, 2)], [zeros(2, 2), eye(2)]]))
Pi = Matrix(4, 4, symbols("P0:16"))
ok("OT06", sp.simplify(Lam.T*eta*Lam - etah) == zeros(4, 4) and sp.simplify(Lam.det() - sqrt(5)) == 0 and
   sp.simplify(sp.expand((Lam*Pi).T*eta*(Lam*Pi) - Pi.T*etah*Pi)) == zeros(4, 4) and sp.simplify(sp.expand(((Lam*Pi).det())**2 - 5*Pi.det()**2)) == 0,
   "e = (N^-1 + I_2) Pi is an orthonormal tetrad: e^T eta e = Pi^T etahat Pi = g, det e = sqrt5 det Pi, so sqrt(-g) = sqrt5 |det Pi|")
# coframe stress at Pi0 = Lambda^-1 (e = I): T_Pi[alpha][mu] = sum_A Lam[A][alpha] E[A][mu]
TPi = Lam.T*Matrix(4, 4, lambda a, nu: Eten[a][nu])
Pi0 = Lam.inv()
Xs = Matrix(4, 4, symbols("X0:16"))
dPi = Xs*Pi0                                                         # delta Pi = X Pi
CX = sum(TPi[al, mu]*dPi[al, mu] for al in range(4) for mu in range(4))
dg = Pi0.T*(etah*Xs + Xs.T*etah)*Pi0                                 # delta g = Pi^T(etahat X + X^T etahat)Pi
Tup = lambda mu, nu: eta[mu, mu]*eta[nu, nu]*T[mu][nu]
bal = CX - R(1, 2)*sum(Tup(mu, nu)*dg[mu, nu] for mu in range(4) for nu in range(4))
bal_r = reduce(sp.expand(bal))
ok("OT07", sp.expand(bal_r) == 0,
   "descent for every coframe variation delta Pi = X Pi, X in gl(4): <T_Pi, delta Pi> = (1/2) T^{mu nu} delta g_{mu nu} on the Dirac shell. The eta-hat-antisymmetric part of X (local Lorentz, delta g = 0) contributes 0; the symmetric part gives the metric stress")
Xso = (Xs - etah.inv()*Xs.T*etah)/2
CX_so = sum(TPi[al, mu]*(Xso*Pi0)[al, mu] for al in range(4) for mu in range(4))
ok("OT08", reduce(sp.expand(CX_so)) == 0 and sp.expand((Pi0.T*(etah*Xso + Xso.T*etah)*Pi0)) == zeros(4, 4),
   "for X with X^T etahat + etahat X = 0 the metric is unchanged and the coframe pairing vanishes on shell")
# stabilizer generators of (etahat, Chat)
Chat = Matrix(sp.BlockMatrix([[zeros(2, 2), zeros(2, 2)], [zeros(2, 2), Matrix([[0, -1], [1, 0]])]]))   # 0 + C_1 with C_1=-Omega
Om2 = Matrix([[0, 1], [-1, 0]]); Cm1 = -Om2
Chat = Matrix(sp.BlockMatrix([[zeros(2, 2), zeros(2, 2)], [zeros(2, 2), Cm1]]))
Q2 = Matrix([[1, 1], [1, 0]]); G2 = Q2*Om2 - Om2*Q2; H2 = G2/sqrt(5); S2 = Om2*H2
gens = {"boost S (+) 0": Matrix(sp.BlockMatrix([[S2, zeros(2, 2)], [zeros(2, 2), zeros(2, 2)]])),
        "rotation 0 (+) C_1": Matrix(sp.BlockMatrix([[zeros(2, 2), zeros(2, 2)], [zeros(2, 2), Cm1]]))}
stab_ok = True
for nm, Xg in gens.items():
    inv_eta = sp.simplify(Xg.T*etah + etah*Xg) == zeros(4, 4)
    inv_C = sp.simplify(Xg.T*Chat + Chat*Xg) == zeros(4, 4)
    pair = reduce(sp.expand(sum(TPi[al, mu]*(Xg*Pi0)[al, mu] for al in range(4) for mu in range(4))))
    stab_ok = stab_ok and inv_eta and inv_C and sp.simplify(pair) == 0
ok("OT09", stab_ok, "the two stabilizer generators of (etahat, Chat), the boost S on the G-plane and the turn C_1 on the Euclidean plane, preserve both and have vanishing coframe pairing on shell (Stab = O(1,1) x SO(2), UFT 1.3)")
ok("OT10", all(sp.expand(reduce(div(nu)) + sum(Fl[nu][al]*j[al] for al in range(4))) == 0 for nu in range(4)),
   "conserved balance in the coframe frame: d^mu T_{mu nu} = -F_{nu lambda} j^lambda with T the descended stress (DS06)")
ok("OT11", not reduce(sp.expand(CX - 2*R(1, 2)*sum(Tup(mu, nu)*dg[mu, nu] for mu in range(4) for nu in range(4)))) == 0,
   "MUT: a doubled metric term fails the descent identity")
print(f"DIRAC_STRESS PASS={len(N)} FAIL=0")
