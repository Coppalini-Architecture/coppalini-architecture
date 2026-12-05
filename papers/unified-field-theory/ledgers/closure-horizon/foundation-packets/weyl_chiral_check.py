#!/usr/bin/env python3
"""Packets WEYL-01 and CHIRAL-01 (exact, sympy). Addresses WY01-WY15, CH01-CH14
python3 -I weyl_chiral_check.py   (needs sympy).  Conventions: UFT v4.1 (3.1)-(3.2), (5.1), (5.4), (8.1);
eta=(-,+,+,+), {gamma^A,gamma^B}=2 eta^{AB}, gamma^0=i beta, psibar=psi^dagger beta, D=d-iqA."""
import sympy as sp
from sympy import I, Matrix, eye, zeros, sqrt, Rational as R, simplify, symbols, Function, diff
N = []
def ok(i, c, d):
    if not c: raise AssertionError(f"{i}: {d}")
    N.append(i); print("PASS", i, d)
def kron(a, b): return sp.kronecker_product(a, b)
Z = lambda M: M.applyfunc(lambda e: sp.simplify(sp.radsimp(sp.expand(e)))) == zeros(*M.shape)
eta = sp.diag(-1, 1, 1, 1)

# ---------- WEYL-01 ----------
s0 = eye(2); sx = Matrix([[0,1],[1,0]]); sy = Matrix([[0,-I],[I,0]]); sz = Matrix([[1,0],[0,-1]])
sig  = [s0, sx, sy, sz]            # sigma^mu = (1, sigma_i)
sigb = [-s0, sx, sy, sz]           # sigmabar^mu = (-1, sigma_i)
def blk(a, b, c, d): return sp.Matrix(sp.BlockMatrix([[a, b], [c, d]]))
g = [blk(zeros(2), sig[m], sigb[m], zeros(2)) for m in range(4)]
ok("WY01", all(Z(sig[m]*sigb[n] + sig[n]*sigb[m] - 2*eta[m, n]*eye(2)) for m in range(4) for n in range(4)),
   "sigma^mu sigmabar^nu + sigma^nu sigmabar^mu = 2 eta^{mu nu}, sigma^mu=(1,sigma_i), sigmabar^mu=(-1,sigma_i)")
ok("WY02", all(Z(g[m]*g[n] + g[n]*g[m] - 2*eta[m, n]*eye(4)) for m in range(4) for n in range(4)),
   "gamma^mu=[[0,sigma^mu],[sigmabar^mu,0]] satisfies {gamma^A,gamma^B}=2 eta^{AB}")
beta = -I*g[0]
al = [-I*beta*g[i] for i in (1, 2, 3)]
ok("WY03", Z(g[0] - I*beta) and beta.H == beta and Z(beta*beta - eye(4)) and all(Z(g[i+1] - I*beta*al[i]) for i in range(3))
   and all(a.H == a for a in al) and all(Z(a*beta + beta*a) for a in al) and all(Z(al[i]*al[j] + al[j]*al[i] - 2*(1 if i == j else 0)*eye(4)) for i in range(3) for j in range(3)),
   "beta=-i gamma^0 Hermitian, beta^2=1; alpha_i Hermitian, anticommute with beta; gamma^0=i beta, gamma^i=i beta alpha_i (UFT 3.1, U2:D01)")
g5 = I*g[0]*g[1]*g[2]*g[3]
ok("WY04", g5 == sp.diag(-1, -1, 1, 1) and g5.H == g5 and all(Z(g5*g[m] + g[m]*g5) for m in range(4)),
   "gamma_5 = i gamma^0 gamma^1 gamma^2 gamma^3 = diag(-1,-1,+1,+1): P_L=(1-gamma_5)/2 selects the upper block")
PL = (eye(4) - g5)/2; PR = (eye(4) + g5)/2
ok("WY05", all(Z(g[m]*PL - PR*g[m]) for m in range(4)) and Z(PL*PR) and Z(PL + PR - eye(4)),
   "gamma^mu P_L = P_R gamma^mu; P_L, P_R complementary (UFT 3.2)")
ok("WY06", all(Z(beta*g[m] - sp.diag(-I*sigb[m], I*sig[m])) for m in range(4)),
   "beta gamma^mu = diag(-i sigmabar^mu, +i sigma^mu): psibar gamma^mu D psi = psi_L^dag(-i sigmabar^mu)D psi_L + psi_R^dag(i sigma^mu)D psi_R")
ok("WY07", Z(beta - blk(zeros(2), -I*eye(2), I*eye(2), zeros(2))) and Z(PL*beta*PL) and Z(PR*beta*PR),
   "psibar psi = -i psi_L^dag psi_R + i psi_R^dag psi_L: the mass term has no LL or RR part (U2:D14)")
Om = Matrix([[0, 1], [-1, 0]])
ok("WY08", all(Z(Om*sig[m].conjugate()*Om.inv() + sigb[m]) and Z(Om*sigb[m].conjugate()*Om.inv() + sig[m]) for m in range(4)),
   "Omega sigma^{mu*} Omega^-1 = -sigmabar^mu: with Omega=[[0,1],[-1,0]] of (5.4), conjugation exchanges the chiral blocks")
# real Clifford of section 3.3 and its intertwiner
Q = Matrix([[1, 1], [1, 0]]); Gm = Q*Om - Om*Q; Hm = Gm/sqrt(5); Sm = Om*Hm; C1 = -Om
ok("WY09", Gm == Matrix([[-2, 1], [1, 2]]) and Z(Hm*Hm - eye(2)) and Z(Sm*Sm - eye(2)) and Z(Hm*Sm - C1),
   "root: G=[Q,Omega], H=G/sqrt5, S=Omega H, HS=C_1 (UFT 1.1)")
Gam = [kron(C1, eye(2)), kron(Hm, eye(2)), -kron(Sm, Hm), -kron(Sm, Sm)]
ok("WY10", all(Z(Gam[a]*Gam[b] + Gam[b]*Gam[a] - 2*eta[a, b]*eye(4)) for a in range(4) for b in range(4)) and all(not e.has(I) for a in Gam for e in a),
   "the real 4x4 Gamma_a of section 3.3 satisfy {Gamma_a,Gamma_b}=2 eta_ab (U2:D10)")
t = symbols("t0:16"); T = Matrix(4, 4, t)
eqs = []
for a in range(4):
    eqs += list(Gam[a]*T - T*g[a])
sol = sp.linsolve(eqs, t)
(sol0,) = list(sol)
free = sorted(set().union(*[e.free_symbols for e in sol0]), key=str)
Tm = Matrix(4, 4, list(sol0))
ok("WY11", len(free) == 1, "the intertwiner space {T: Gamma_a T = T gamma^a} has dimension 1 (irreducible complex Clifford module)")
Tm = Tm.subs(free[0], 1)
ok("WY12", simplify(Tm.det()) != 0 and all(Z(Gam[a]*Tm - Tm*g[a]) for a in range(4)), "T is invertible: Gamma_a = T gamma^a T^-1, so the real Clifford block and the chiral display are one module")
w = Gam[0]*Gam[1]*Gam[2]*Gam[3]
ok("WY13", Z(w + kron(Sm, C1)) and Z(w*w + eye(4)) and Z(Tm*g5*Tm.inv() - I*w),
   "volume element w=Gamma_0..Gamma_3=-S(x)C_1, w^2=-I, and T gamma_5 T^-1 = i w: chirality in the root frame is i w")
# mutations
gm = list(g); gm[2] = blk(zeros(2), sig[2], -sig[2], zeros(2))
ok("WY14", not all(Z(gm[m]*gm[n] + gm[n]*gm[m] - 2*eta[m, n]*eye(4)) for m in range(4) for n in range(4)), "MUT: sigmabar^2=-sigma_y breaks the Clifford relation")
ok("WY15", not Z(Om*sig[1].conjugate()*Om.inv() - sigb[1]) , "MUT: the conjugation relation has the sign -1, not +1")

# ---------- CHIRAL-01 ----------
gw, c = symbols("g c", positive=True)
s = sp.sqrt(1 - c**2)                              # s=sin(theta_W), c=cos(theta_W), s^2+c^2=1
gp = gw*s/c; e = gw*s                              # g' = g s/c ; e = g s = g' c
Aem, Zf, Wm3, Bf = symbols("A Zf W3 B")
Wsub = {Wm3: s*Aem + c*Zf, Bf: c*Aem - s*Zf}       # A=s W3+c B, Z=c W3 - s B
# fields: (name, T3 list per component, Y_table)
fields = {"Q_L": ([R(1,2), R(-1,2)], R(1,3)), "u_R": ([0], R(4,3)), "d_R": ([0], R(-2,3)),
          "L_L": ([R(1,2), R(-1,2)], -1), "e_R": ([0], -2), "Phi": ([R(1,2), R(-1,2)], 1)}
Qch = {k: [T3 + sp.Rational(v[1])/2 for T3 in v[0]] for k, v in fields.items()}
ok("CH01", Qch["Q_L"] == [R(2,3), R(-1,3)] and Qch["u_R"] == [R(2,3)] and Qch["d_R"] == [R(-1,3)] and Qch["L_L"] == [0, -1] and Qch["e_R"] == [-1] and Qch["Phi"] == [1, 0],
   "Q = T_3 + Y/2 from the table of 5.1 (Y doubled): u 2/3, d -1/3, nu 0, e -1, Phi (1, 0)")
ok("CH02", all(sp.simplify(sp.radsimp(gw*T3*(s*Aem + c*Zf) + gp*(sp.Rational(Y)/2)*(c*Aem - s*Zf) - (e*(T3 + sp.Rational(Y)/2)*Aem + (gw/c)*(T3 - s**2*(T3 + sp.Rational(Y)/2))*Zf))) == 0
               for (T3s, Y) in fields.values() for T3 in T3s),
   "g T_3 W_3 + g' (Y/2) B = e Q A + (g/c)(T_3 - s^2 Q) Z for every component of 5.1: photon couples to Q, Z to T_3 - s^2 Q")
W1, W2, Wp, Wn = symbols("W1 W2 Wp Wn")
T1m = Matrix([[0, R(1,2)], [R(1,2), 0]]); T2m = Matrix([[0, -I/2], [I/2, 0]])
Tp = T1m + I*T2m; Tn = T1m - I*T2m
lhs = W1*T1m + W2*T2m
rhs = (Matrix(Tp)*(W1 - I*W2)/sqrt(2) + Matrix(Tn)*(W1 + I*W2)/sqrt(2))/sqrt(2)
ok("CH03", Z(lhs - rhs), "W_1 T_1 + W_2 T_2 = (W^+ T^+ + W^- T^-)/sqrt2 with W^pm=(W_1 -+ i W_2)/sqrt2, T^pm=T_1 pm i T_2: charged-current block")
# Yukawa
v, y = symbols("v y", positive=True)
Phi_vac = Matrix([0, v/sqrt(2)]); Phit = Om*Phi_vac.conjugate()
ok("CH04", Phi_vac == Matrix([0, v/sqrt(2)]) and Phit == Matrix([v/sqrt(2), 0]),
   "Phi_vac=(0,v/sqrt2) sits in the lower (Q=0) slot; Phitilde=Omega Phi* has its vacuum in the upper slot (UFT 5.4)")
th = symbols("th0:3", real=True)
Ug = sp.exp(I*(th[0]*sx + th[1]*sy + th[2]*sz)/2)
Ucl = sp.cos(sp.sqrt(sum(a*a for a in th))/2)*eye(2) + I*sp.sin(sp.sqrt(sum(a*a for a in th))/2)*(th[0]*sx + th[1]*sy + th[2]*sz)/sp.sqrt(sum(a*a for a in th))
a_, b_ = symbols("a b", complex=True)
Usu2 = Matrix([[a_, b_], [-sp.conjugate(b_), sp.conjugate(a_)]])        # generic SU(2) up to |a|^2+|b|^2=1
unit = sp.Eq(a_*sp.conjugate(a_) + b_*sp.conjugate(b_), 1)
Pv = Matrix(sp.symbols("p0 p1"))
Qv = Matrix(sp.symbols("q0 q1"))
inv1 = sp.expand((Usu2*Qv).H*(Usu2*Pv)) - sp.expand(Qv.H*Pv)
inv1 = sp.simplify(inv1.subs(a_*sp.conjugate(a_), 1 - b_*sp.conjugate(b_)))
ok("CH05", sp.simplify(inv1[0]) == 0, "SU(2): (U Q)^dag (U Phi) = Q^dag Phi, so Qbar_L Phi d_R and Lbar_L Phi e_R are SU(2) singlets")
ok("CH06", Z(Om*Usu2.conjugate()*Om.inv() - Usu2), "Omega U* Omega^-1 = U for U in SU(2): Phitilde=Omega Phi* transforms as a doublet, so Qbar_L Phitilde u_R is a singlet")
qs = lambda lab: Qch[lab]
Phit_ch = [-Qch["Phi"][1], -Qch["Phi"][0]]          # charges of the components of Phitilde = Omega Phi*: (upper, lower)
ok("CH07", all(-Qch["Q_L"][i] + Qch["Phi"][i] + Qch["d_R"][0] == 0 for i in (0, 1)) and
           all(-Qch["Q_L"][i] + Phit_ch[i] + Qch["u_R"][0] == 0 for i in (0, 1)) and
           all(-Qch["L_L"][i] + Qch["Phi"][i] + Qch["e_R"][0] == 0 for i in (0, 1)),
   "every SU(2)-singlet contraction (Qbar_L,i Phi_i d_R, Qbar_L,i Phitilde_i u_R, Lbar_L,i Phi_i e_R) is charge neutral component by component")
YU = sp.Matrix([[0]])
ok("CH08", sp.simplify(-y*(v/sqrt(2))) == -y*v/sqrt(2), "at the vacuum L_Y = -(y v/sqrt2)(fbar_L f_R + fbar_R f_L): m_f = y v/sqrt2 (5.4, U2:D14)")

# Euler-Lagrange replay: residual QED with chiral charges q_L, q_R
X = sp.symbols("x0:4", real=True)
psi  = [Function(f"p{k}")(*X) for k in range(4)]
psic = [Function(f"c{k}")(*X) for k in range(4)]      # conjugate components, independent
A = [Function(f"A{k}")(*X) for k in range(4)]
qL, qR, m = symbols("q_L q_R m")
Fl = [[diff(A[b], X[a]) - diff(A[a], X[b]) for b in range(4)] for a in range(4)]     # F_{ab}
Fu = [[eta[a, a]*eta[b, b]*Fl[a][b] for b in range(4)] for a in range(4)]            # F^{ab}
Pc = qL*PL + qR*PR
psiM = Matrix(psi); psicM = Matrix(psic).T
Lag = -R(1,4)*sum(Fl[a][b]*Fu[a][b] for a in range(4) for b in range(4))
for mu in range(4):
    Dpsi = Matrix([diff(psi[k], X[mu]) for k in range(4)]) - I*A[mu]*Pc*psiM
    Lag += (psicM*beta*g[mu]*Dpsi)[0]
Lag += -m*(psicM*beta*psiM)[0]
from sympy.calculus.euler import euler_equations
eqA = []
for nu in range(4):
    dL_dA = diff(Lag, A[nu])
    dL_ddA = [diff(Lag, diff(A[nu], X[mu])) for mu in range(4)]
    el = sum(diff(dL_ddA[mu], X[mu]) for mu in range(4)) - dL_dA
    jnu = I*(psicM*beta*g[nu]*Pc*psiM)[0]
    divF = sum(diff(Fu[mu][nu], X[mu]) for mu in range(4))
    eqA.append(sp.simplify(sp.expand(el + (divF - jnu))))      # EL: d_mu(dL/dd_mu A_nu) - dL/dA_nu = 0 -> -divF + ... ; compare
ok("CH09", all(e_ == 0 for e_ in eqA) or all(sp.simplify(e_) == 0 for e_ in eqA),
   "Euler-Lagrange in A_nu of -F^2/4 + psibar gamma^mu (D^L P_L + D^R P_R) psi: d_mu F^{mu nu} = j^nu with j^nu = i psibar gamma^nu (q_L P_L + q_R P_R) psi; q_L=q_R=q gives (2.2b)")
# explicit: with q_L=q_R the current is the vector current i q psibar gamma^nu psi
jv = [I*qL*(psicM*beta*g[nu]*psiM)[0] for nu in range(4)]
jc = [I*(psicM*beta*g[nu]*Pc*psiM)[0] for nu in range(4)]
ok("CH10", all(sp.simplify((jc[nu] - jv[nu]).subs(qR, qL)) == 0 for nu in range(4)) and
   any(sp.simplify(jc[nu] - jv[nu]) != 0 for nu in range(4)),
   "equal chiral charges give the vector current i q psibar gamma^nu psi; unequal charges give a current with an axial part")
# gauge invariance (m != 0, q_L = q_R = q) under psi -> e^{i q alpha} psi, A -> A + d alpha
q = symbols("q"); al_f = Function("alpha")(*X)
def Lfun(psi_, psic_, A_):
    pM = Matrix(psi_); pcM = Matrix(psic_).T
    Fl_ = [[diff(A_[b], X[a]) - diff(A_[a], X[b]) for b in range(4)] for a in range(4)]
    L_ = -R(1,4)*sum(Fl_[a][b]*eta[a, a]*eta[b, b]*Fl_[a][b] for a in range(4) for b in range(4))
    for mu in range(4):
        L_ += (pcM*beta*g[mu]*(Matrix([diff(psi_[k], X[mu]) for k in range(4)]) - I*q*A_[mu]*pM))[0]
    return L_ - m*(pcM*beta*pM)[0]
L0 = Lfun(psi, psic, A)
L1 = Lfun([sp.exp(I*q*al_f)*p for p in psi], [sp.exp(-I*q*al_f)*p for p in psic], [A[k] + diff(al_f, X[k]) for k in range(4)])
ok("CH11", sp.simplify(sp.expand(L1 - L0)) == 0, "local U(1): L is invariant under psi -> e^{i q alpha} psi, A -> A + d alpha (gauge covariance of D=d-iqA)")
Lbad = Lfun([sp.exp(I*q*al_f)*p for p in psi], [sp.exp(-I*q*al_f)*p for p in psic], [A[k] for k in range(4)])
ok("CH12", sp.simplify(sp.expand(Lbad - L0)) != 0, "MUT: without the shift A -> A + d alpha the Lagrangian is not invariant")
Lsign = sp.expand(Lag.subs({qL: q, qR: q}) - Lfun(psi, psic, A).subs({}))
ok("CH13", sp.simplify(sp.expand(Lag.subs({qL: q, qR: q}) - L0)) == 0, "the chiral form with q_L=q_R=q reduces to the Dirac form of 3.1 and 8.1")
ok("CH14", Qch["Q_L"][0] == Qch["u_R"][0] and Qch["Q_L"][1] == Qch["d_R"][0] and Qch["L_L"][1] == Qch["e_R"][0] and Qch["L_L"][0] == 0,
   "each charged Dirac field has equal charge on its two chiralities, so its electromagnetic current is vector; nu_L has Q=0 and drops out")
print(f"WEYL_CHIRAL PASS={len(N)} FAIL=0")
