#!/usr/bin/env python3
"""Source-papers read, 5 December 2026: replays of the root-side statements in
The Miracle of Mercy, Closed Return and Critical-Seam Fixation (Draft 0.3), Infinity One Zero Lift
(working edition 0.2), The Color-QCD Seam v0.1 / 28-Seam Color-Bracket Adapter v0.1 (audit script)
and the flavor-transport boundary of row O-27 (SR09).  Exact where sympy closes; 60-digit residual < 1e-50 elsewhere."""
import sys, itertools
import sympy as sp
from mpmath import mp, mpf, mpc, pi as mpi, cos as mcos, sin as msin, zeta as mzeta, gamma as mgamma, matrix as mmat
mp.dps = 60
R = sp.Rational; s5 = sp.sqrt(5); I2 = sp.eye(2)
Q = sp.Matrix([[1,1],[1,0]]); Om = sp.Matrix([[0,1],[-1,0]]); C1 = -Om
G = Q*Om - Om*Q; H = G/s5; S = Om*H
res = []
def chk(name, ok, note=""):
    res.append((name, bool(ok))); print(("PASS " if ok else "FAIL ") + name + (("  " + note) if note else ""))
Z0 = lambda M: sp.simplify(M) == sp.zeros(*M.shape)
def Ucl(th): return sp.cos(th)*I2 + sp.sin(th)*C1
# --- SR01 Mercy (18 July 2026) ---
Upi = Ucl(sp.pi)
chk("SR01a U(pi)=-I; q->-q; [-q]=[q]", Z0(Upi + I2))
chk("SR01b U(pi)^T I U(pi)=I and U(pi)^T G U(pi)=G", Z0(Upi.T*Upi - I2) and Z0(Upi.T*G*Upi - G), "G=[[-2,1],[1,2]]")
chk("SR01c memory U(pi)-I=-2I (nonzero); silence I+U(pi)=0", Z0(Upi - I2 + 2*I2) and Z0(I2 + Upi))
# --- SR02 IOZL Prop 3: P H P^-1 = M ---
P = sp.Matrix([[1, 2+s5],[0, s5]]); M = sp.Matrix([[1,0],[1,-1]])
chk("SR02a P H P^-1 = M, M^2=I, det M=-1", Z0(P*H*P.inv() - M) and Z0(M*M - I2) and M.det() == -1)
Lax = (Q + 2*I2)/s5; LM = P*Lax*P.inv()
chk("SR02b L_M=[[1+s5,-2-s5],[1,-1]] and M L_M M = L_M^-1", Z0(LM - sp.Matrix([[1+s5,-2-s5],[1,-1]])) and Z0(M*LM*M - LM.inv()))
GM = P.inv().T*G*P.inv()
chk("SR02c G_M and L_M^T G_M L_M=G_M", Z0(GM - sp.Matrix([[-2,2+s5],[2+s5,-4-2*s5]])) and Z0(LM.T*GM*LM - GM))
f0 = sp.Matrix([0,1]); f2 = sp.Matrix([2,1])
e0 = P.inv()*f0; e2 = P.inv()*f2
chk("SR02d fixed addresses 0,2 of R are the H-eigenlines (eigenvalues -1 and +1)", Z0(M*f0 + f0) and Z0(M*f2 - f2) and Z0(H*e0 + e0) and Z0(H*e2 - e2))
# S eigenlines at pi/4 from H eigenlines (euclidean), via eigenvectors of S
sv = [v for (ev, mult, vs) in S.eigenvects() for v in vs]
hv = [v for (ev, mult, vs) in H.eigenvects() for v in vs]
cs = {sp.nsimplify(sp.simplify((a.dot(b))**2/(a.dot(a)*b.dot(b)))) for a in hv for b in sv}
chk("SR02e H- and S-eigenlines meet at pi/4: cos^2 = 1/2 for all four pairs", cs == {R(1,2)})
# --- SR03 IOZL section 2: U=iM, Z ---
Zm = sp.Matrix([[1, sp.I],[0, sp.I]]); U = sp.I*M
Kk = (Zm.inv().H)*Zm.inv()
chk("SR03a U=iM, U^2=-I, U^4=I; U=Z C1 Z^-1", Z0(U*U + I2) and Z0(U**4 - I2) and Z0(Zm*C1*Zm.inv() - U))
chk("SR03b K=(Z^-1)^dagger Z^-1=[[1,-1],[-1,2]]; U^dagger K U=K; minors 1,1", Z0(Kk - sp.Matrix([[1,-1],[-1,2]])) and Z0(U.H*Kk*U - Kk) and Kk[0,0]==1 and Kk.det()==1)
chk("SR03c iH has C1's spectrum {i,-i}: same characteristic polynomial", sp.simplify((sp.I*H).charpoly().as_expr() - C1.charpoly().as_expr()) == 0)
# --- SR04 IOZL Theorem 6 at n=2 against Mercy ---
m = sp.Matrix([R(3,5), R(4,5)]); th = sp.symbols('theta', real=True)
r = Ucl(th)*m
a = sp.simplify((m.T*r)[0]); D = sp.simplify(m[0]*r[1] - m[1]*r[0])
Dm = sp.Matrix([[0, D],[-D, 0]])
chk("SR04a r=U(theta)m gives (a,D12)=(cos theta, sin theta); r=a m + D^T m; a^2+D12^2=1",
    sp.simplify(a - sp.cos(th))==0 and sp.simplify(D - sp.sin(th))==0 and Z0(r - (a*m + Dm.T*m)) and sp.simplify(a**2 + D**2 - 1)==0)
rpi = Upi*m; apm = (m.T*rpi)[0]; Dpm = m[0]*rpi[1]-m[1]*rpi[0]
chk("SR04b theta=pi: D=0, a=-1 (record keeps what the projective read forgets); theta=0: D=0, a=+1", apm==-1 and Dpm==0 and (m.T*m)[0]==1)
# --- SR05 the nine-step wheel as the orbit of a cyclic subgroup of order 18 ---
def Un(t):
    return mmat([[mcos(t), -msin(t)],[msin(t), mcos(t)]])
g = Un(11*mpi/9); Id = mmat([[1,0],[0,1]])
def mx(Mm): return max(abs(Mm[i,j]) for i in range(2) for j in range(2))
def gp(k):
    A = Id
    for _ in range(k): A = A*g
    return A
v0 = mmat([mpf(3)/5, mpf(4)/5])
ok = mx(gp(9) + Id) < mpf(10)**-50 and mx(gp(18) - Id) < mpf(10)**-50 and all(mx(gp(k) - Id) > mpf('0.1') for k in range(1,18))
chk("SR05a g=U(11pi/9) has order exactly 18 and g^9=-I", ok)
ok = True; pts = []; lines = []
for mm in range(36):
    vm = gp(mm)*v0
    w = ((-1)**mm) * Un(2*mpi*mm/9)*v0
    ok &= max(abs(vm[i]-w[i]) for i in range(2)) < mpf(10)**-50
for mm in range(18):
    vm = gp(mm)*v0
    pts.append((vm[0], vm[1]))
    ang = mp.atan2(vm[1], vm[0]) % mpi
    lines.append(ang)
dist = lambda p,q: abs(p[0]-q[0]) + abs(p[1]-q[1])
sep18 = min(dist(pts[i],pts[j]) for i in range(18) for j in range(i))
sep9 = min(abs(lines[i]-lines[j]) for i in range(9) for j in range(i))
same_line = all(abs(((lines[k] - lines[(k+9) % 18]) + mpi/2) % mpi - mpi/2) < mpf(10)**-50 for k in range(18))
chk("SR05b v_m=g^m v0=(-1)^m U(2 pi m/9)v0 for m<36; 18 distinct vectors, 9 distinct lines, [v_{m+9}]=[v_m]", ok and sep18 > mpf('0.1') and sep9 > mpf('0.1') and same_line, "min separations %.3f, %.3f" % (float(sep18), float(sep9)))
chk("SR05c record (a_m,D_m)=((-1)^m cos(2 pi m/9),(-1)^m sin(2 pi m/9)) separates all 18 points of Z/18; the line read separates 9",
    all(max(abs(pts[k][i]-pts[j][i]) for i in range(2)) > 0 for k in range(18) for j in range(k)) and sep18 > mpf('0.1'))
U2 = Ucl(sp.pi/2)
chk("SR05d g^9=-I=U(pi/2)^2: the sign character chi(g^m)=(-1)^m takes -I to -1, but -I has a square root in SO(2), so no homomorphism SO(2)->Z/2 extends chi (Closed Return Prop 3.6)",
    Z0(U2*U2 + I2) and Z0(Upi + I2))
# --- SR06 Closed Return, section 4 ---
sg, t = sp.symbols('sigma t', real=True); s = sg + sp.I*t
Js = 1 - sp.conjugate(s)
chk("SR06a J(s)=1-conj(s): J^2=id; |s-J(s)|^2=(2 sigma-1)^2; Fix(J)={sigma=1/2}",
    sp.simplify(1 - sp.conjugate(Js) - s) == 0 and sp.simplify(sp.expand(sp.Abs(s - Js)**2) - (2*sg-1)**2) == 0 and sp.solve(sp.Eq(sp.re(sp.expand(s - Js)), 0), sg) == [R(1,2)])
p = sp.symbols('p', real=True)
chk("SR06b J restricted to the real axis is p->1-p with the single real fixed value 1/2 (the involution of overlap row O03)",
    sp.simplify(Js.subs(t, 0) - (1 - p).subs(p, sg)) == 0 and sp.solve(sp.Eq(1 - p, p), p) == [R(1,2)])
def xi(z): return mpf(1)/2*z*(z-1)*mp.power(mpi, -z/2)*mgamma(z/2)*mzeta(z)
pts_s = [mpc('0.3','2.1'), mpc('0.8','-5.4'), mpc('1.7','0.9'), mpc('-0.6','3.3'), mpc('0.5','14.134725141734693')]
chk("SR06c xi(J(s))=conj(xi(s)) at five test points (60 digits); xi(J(s))=xi(s) as printed in Draft 0.3 Prop 4.2 fails at the four points off the critical line and holds at the critical-line point (xi real there)",
    all(abs(xi(1-sv.conjugate()) - xi(sv).conjugate()) < mpf(10)**-45 for sv in pts_s)
    and all(abs(xi(1-sv.conjugate()) - xi(sv)) > mpf('0.01') for sv in pts_s[:4])
    and abs(xi(1-pts_s[4].conjugate()) - xi(pts_s[4])) < mpf(10)**-45)
# --- SR07 Classical Gauge Spine root su(2): T1=Om/2, T2=iH/2, T3=iS/2 ---
T = [Om/2, sp.I*H/2, sp.I*S/2]
eps = lambda a,b,c: sp.LeviCivita(a,b,c)
okb = all(Z0(T[a]*T[b]-T[b]*T[a] - sum((eps(a,b,c)*T[c] for c in range(3)), sp.zeros(2))) for a in range(3) for b in range(3))
okm = all(sp.simplify(-2*(T[a]*T[b]).trace() - (1 if a==b else 0)) == 0 for a in range(3) for b in range(3))
chk("SR07a T1=Om/2, T2=iH/2, T3=iS/2 (K=Om H=S): [Ta,Tb]=eps Tc, -2tr(TaTb)=delta; [T2,T3]=T1 is [H,S]=2C1", okb and okm and Z0(H*S-S*H-2*C1))
# adapter beta(T_a)=S_a=-i sigma_a/2 : exact map exists; check bracket-preserving linear map on the 3-dim span
sig = [sp.Matrix([[0,1],[1,0]]), sp.Matrix([[0,-sp.I],[sp.I,0]]), sp.Matrix([[1,0],[0,-1]])]
Sd = [-sp.I*x/2 for x in sig]
okd = all(Z0(Sd[a]*Sd[b]-Sd[b]*Sd[a] - sum((eps(a,b,c)*Sd[c] for c in range(3)), sp.zeros(2))) for a in range(3) for b in range(3))
chk("SR07b device frame S_a=-i sigma_a/2 has the same structure constants, so beta(T_a)=S_a is a bracket- and trace-preserving map (Non-Abelian Holonomy Carrier section 6)", okd)
Xg = sig[0]; Hd = (sig[2]-sig[0])/sp.sqrt(2)
chk("SR07c device order witness: XH=-(I+i sigma_y)/sqrt2, HX=(i sigma_y-I)/sqrt2, HX=(XH)^-1 (two involutions: (AB)^-1=BA)",
    Z0(Xg*Hd + (I2 + sp.I*sig[1])/sp.sqrt(2)) and Z0(Hd*Xg - (sp.I*sig[1]-I2)/sp.sqrt(2)) and Z0(Hd*Xg - (Xg*Hd).inv()))
chk("SR07d root order pair: HS=C1, SH=C1^-1 (the same two-involution form)", Z0(H*S - C1) and Z0(S*H - C1.inv()))
# --- SR08 IOZL matchings equal the audit scanner ---
def ioz(a_): return frozenset([frozenset(['inf', a_])] + [frozenset([(a_+b) % 7, (a_-b) % 7]) for b in (1,2,3)])
ioz_set = [ioz(a_) for a_ in range(7)]
audit = []
for a_ in range(7):
    cur = [(7, a_)] + [((a_+j) % 7, (a_-j) % 7) for j in range(1,4)]
    audit.append(frozenset(frozenset(['inf' if x==7 else x for x in pr]) for pr in cur))
alle = set().union(*ioz_set)
chk("SR08 IOZL eq.(match) M_a = audit scanner_rounds() round a for a in Z/7; the 7 matchings partition all 28 edges of K8", ioz_set == audit and len(alle) == 28 and sum(len(x) for x in ioz_set) == 28 and 6+16+6 == 28)
# --- SR09 / SR09: flavor transport boundary ---
xs = sp.symbols('x0:4'); X = sp.Matrix([[xs[0], xs[1]],[xs[2], xs[3]]])
sol = sp.solve(list(X*H - H*X) + list(X*S - S*X), xs, dict=True)
chk("SR09a centralizer of {H,S} in M_2(R) is the scalars (trivial stabilizer of the root pair)",
    len(sol)==1 and sol[0] == {xs[0]: xs[3], xs[1]: 0, xs[2]: 0})
ps = sp.symbols('psi', real=True)
Rr = sp.Matrix([[sp.cos(ps), -sp.sin(ps)],[sp.sin(ps), sp.cos(ps)]])
Hp = sp.simplify(Rr*H*Rr.T)
dF = sp.simplify(((Hp - H)*(Hp - H).T).trace())
chk("SR09b |R(psi) H R(psi)^T - H|_F^2 = 8 sin^2(psi): equal to H only at psi in pi Z, so transports into a flavor plane form a one-parameter family modulo pi",
    sp.simplify(dF - 8*sp.sin(ps)**2) == 0)
chk("SR09c R H R^T and R S R^T are again anticommuting traceless symmetric involutions with product R C1 R^T = C1 for rotations (the transported pair keeps the root relations)",
    Z0(sp.simplify(Hp*(Rr*S*Rr.T) - Rr*C1*Rr.T)) and Z0(sp.simplify(Hp*(Rr*S*Rr.T) + (Rr*S*Rr.T)*Hp)) and sp.simplify(Hp.trace()) == 0)
nf = sum(1 for _, ok_ in res if not ok_)
print("%d source-read checks, %d fail" % (len(res), nf)); sys.exit(1 if nf else 0)
