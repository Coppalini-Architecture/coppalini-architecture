# Check: root (H,S) on r=(1,-i)/sqrt2, basis (r,Hr)  vs  UV TT Reader v0.6 s.10 (Q+,Qx on |1,1>,|1,-1>); wheel lift.
import sympy as sp
I=sp.I; s5=sp.sqrt(5)
Q=sp.Matrix([[1,1],[1,0]]); Om=sp.Matrix([[0,1],[-1,0]]); C1=-Om
G=Q*Om-Om*Q; H=G/s5; S=Om*H; E=sp.eye(2)
res=[]
def ck(n,c): res.append((n,bool(c))); print(("PASS " if c else "FAIL ")+n)
ck("H2=S2=I, {H,S}=0, HS=C1, [H,S]=2C1", sp.simplify(H*H-E)==sp.zeros(2) and sp.simplify(S*S-E)==sp.zeros(2) and sp.simplify(H*S+S*H)==sp.zeros(2) and sp.simplify(H*S-C1)==sp.zeros(2) and sp.simplify(H*S-S*H-2*C1)==sp.zeros(2))
r=sp.Matrix([1,-I])/sp.sqrt(2); Hr=H*r
B=sp.Matrix.hstack(r,Hr)
ck("(r,Hr) orthonormal (hermitian)", sp.simplify(B.H*B-E)==sp.zeros(2))
ck("<H>_r=<S>_r=0", sp.simplify((r.H*H*r)[0])==0 and sp.simplify((r.H*S*r)[0])==0)
ck("<HS>_r=+i, <SH>_r=-i", sp.simplify((r.H*H*S*r)[0]-I)==0 and sp.simplify((r.H*S*H*r)[0]+I)==0)
Hm=sp.simplify(B.H*H*B); Sm=sp.simplify(B.H*S*B)
print("H in (r,Hr):",Hm.tolist()); print("S in (r,Hr):",Sm.tolist())
# spin-1 reader: basis |1,1>,|1,-1> ; Q+ |1,1>=|1,-1>, Qx|1,1>=i|1,-1>, Q+,Qx hermitian, in span{|1,1>,|1,-1>}
# L_+^2|1,-1>=2|1,1>, L_-^2|1,1>=2|1,-1>;  Q+=(L+^2+L-^2)/2 -> offdiag [[0,1],[1,0]];  Qx=(L+^2-L-^2)/(2i)
Qp=sp.Matrix([[0,1],[1,0]]); Qx=sp.Matrix([[0,-I],[I,0]])  # <1,-1|Qx|1,1> = (−2)/(2i)·... check below
# direct from ladder ops, spin-1
Lp=sp.Matrix([[0,sp.sqrt(2),0],[0,0,sp.sqrt(2)],[0,0,0]]); Lm=Lp.T  # basis m=1,0,-1
Lx=(Lp+Lm)/2; Ly=(Lp-Lm)/(2*I)
QP=Lx**2-Ly**2; QX=Lx*Ly+Ly*Lx
k1=sp.Matrix([1,0,0]); km=sp.Matrix([0,0,1])
ck("UV s.10: Q+|1,1>=|1,-1>, Qx|1,1>=i|1,-1>", QP*k1==km and sp.simplify(QX*k1-I*km)==sp.zeros(3,1))
idx=[0,2]
QPm=QP.extract(idx,idx); QXm=QX.extract(idx,idx)
print("Q+ on (|1,1>,|1,-1>):",QPm.tolist()); print("Qx:",QXm.tolist())
ck("H on (r,Hr) = Q+ on (|1,1>,|1,-1>)", sp.simplify(Hm-QPm)==sp.zeros(2))
ck("S on (r,Hr) = Qx on (|1,1>,|1,-1>)", sp.simplify(Sm-QXm)==sp.zeros(2))
ck("UV: <Q+>=<Qx>=0, sym cov=delta, <QAQB>c=delta+i eps (|1,1>)",
   (k1.T*QP*k1)[0]==0 and (k1.T*QX*k1)[0]==0 and
   (k1.T*QP*QP*k1)[0]==1 and (k1.T*QX*QX*k1)[0]==1 and (k1.T*(QP*QX+QX*QP)*k1)[0]==0 and
   sp.simplify((k1.T*QP*QX*k1)[0]-I)==0 and sp.simplify((k1.T*QX*QP*k1)[0]+I)==0)
# half-turn tensor 2uu^T - I
t=sp.symbols('t',real=True); u=sp.Matrix([sp.cos(t),sp.sin(t)])
T=lambda u:2*u*u.T-E
Tt=sp.simplify(T(u)); ut=sp.Matrix([sp.cos(t+sp.pi),sp.sin(t+sp.pi)])
ck("u->-u at pi, 2uu^T-I returns", sp.simplify(ut+u)==sp.zeros(2,1) and sp.simplify(T(ut)-Tt)==sp.zeros(2))
ck("2uu^T-I = cos2t*Z + sin2t*X (span of two traceless symmetric), traceless", sp.simplify(Tt-(sp.cos(2*t)*sp.diag(1,-1)+sp.sin(2*t)*sp.Matrix([[0,1],[1,0]])))==sp.zeros(2) and Tt.trace()==0)
ck("H,S real symmetric traceless, independent: span{H,S} = traceless symmetric 2x2", H==H.T and S==S.T and sp.simplify(H.trace())==0 and sp.simplify(S.trace())==0 and sp.Matrix.hstack(H.reshape(4,1),S.reshape(4,1)).rank()==2)
# nine-step wheel lift: U(theta)=cos th I + sin th C1 ; v_m=(-1)^m U(2 pi m/9) v0
v0=sp.Matrix([sp.Rational(3,5),sp.Rational(4,5)])
U=lambda th: sp.cos(th)*E+sp.sin(th)*C1
v=lambda m:((-1)**m*U(2*sp.pi*m/9)*v0)
# exact by U(a)U(b)=U(a+b), U(2pi)=I; the sympy zero-test on cos(2 pi k/9) does not close for every k, so the script checks to 60 digits
def small(M): return max(abs(complex(x)) for x in M.evalf(60))<1e-50
ok1=all(small(v(m+9)+v(m)) for m in range(0,18))
ok2=all(small(v(m+18)-v(m)) for m in range(0,18))
ck("v_{m+9}=-v_m and v_{m+18}=v_m, m=0..17 (60-digit residual < 1e-50)", ok1 and ok2)
ck("line of v_m (v v^T) returns at m=9, vector reverses", sp.simplify(v(9)*v(9).T-v(0)*v(0).T)==sp.zeros(2) and sp.simplify(v(9)+v(0))==sp.zeros(2,1))
ck("v_m lifts U(2pi m/9) orbit: line of v_m = line of U(2pi m/9)v0", all(sp.simplify(v(m)*v(m).T-(U(2*sp.pi*m/9)*v0)*(U(2*sp.pi*m/9)*v0).T)==sp.zeros(2) for m in range(18)))

# TT05: the operators named in UV s.8 (D_TT(alpha)=exp(-2 alpha C_TT), H_TT, Pi_{+-2}) realized on span{H,S}
al=sp.symbols('alpha',real=True)
def coords(X): return sp.Matrix([sp.simplify((H*X).trace()/2), sp.simplify((S*X).trace()/2)])   # X = a H + b S, tr(HS)=0, tr(H^2)=tr(S^2)=2
Ual=sp.cos(al)*E+sp.sin(al)*C1
cols=[]
for B_ in (H,S):
    cols.append(coords((Ual.T*B_*Ual).applyfunc(sp.simplify)).applyfunc(sp.simplify))
R=sp.Matrix.hstack(*cols)
CTT=sp.simplify(-sp.diff(R,al).subs(al,0)/2)          # R(alpha)=exp(-2 alpha C_TT)
Mh=sp.Matrix.hstack(*[coords(H*B_*H) for B_ in (H,S)])  # X -> H X H in (a,b) coordinates
Pp=(sp.eye(2)-sp.I*CTT)/2; Pm=(sp.eye(2)+sp.I*CTT)/2
ck("TT05a: U(a)^T X U(a) on span{H,S} is R(a)=cos2a I - sin2a C_TT with C_TT^2=-I, R(pi)=I (D_TT(a)=exp(-2a C_TT))",
   sp.simplify(CTT*CTT+sp.eye(2))==sp.zeros(2) and sp.simplify(R-(sp.cos(2*al)*sp.eye(2)-sp.sin(2*al)*CTT))==sp.zeros(2) and sp.simplify(R.subs(al,sp.pi)-sp.eye(2))==sp.zeros(2))
ck("TT05b: H_TT: X->HXH is the reflection (a,b)->(a,-b); H_TT^2=I and H_TT C_TT H_TT=-C_TT",
   Mh==sp.diag(1,-1) and Mh*Mh==sp.eye(2) and sp.simplify(Mh*CTT*Mh+CTT)==sp.zeros(2))
ck("TT05c: Pi_{+2}=(I-iC_TT)/2, Pi_{-2}=(I+iC_TT)/2 are complementary rank-one projectors and H_TT exchanges them",
   sp.simplify(Pp*Pp-Pp)==sp.zeros(2) and sp.simplify(Pm*Pm-Pm)==sp.zeros(2) and sp.simplify(Pp+Pm-sp.eye(2))==sp.zeros(2) and sp.simplify(Pp*Pm)==sp.zeros(2) and sp.simplify(Mh*Pp*Mh-Pm)==sp.zeros(2))
ck("TT05d: C1 r = i r and C1 (Hr) = -i (Hr): r and Hr are the two C1-eigenvectors, exchanged by H",
   sp.simplify(C1*r-I*r)==sp.zeros(2,1) and sp.simplify(C1*Hr+I*Hr)==sp.zeros(2,1))

# TT06: M06 state (k,o) of the oriented return and the lift v_m = (-1)^m U(2 pi m/9) v0
def Rstep(k,o): return ((k+1)%9,-o)
kk,oo=0,1; okM=True
for m in range(0,37):
    okM &= small(v(m)-oo*U(2*sp.pi*kk/9)*v0)
    if m==9: okM &= (kk,oo)==(0,-1)
    kk,oo=Rstep(kk,oo)
ck("TT06: along the M06 oriented return (k,o)->(k+1 mod 9,-o) from (0,+1), v_m = o_m U(2 pi k_m/9) v0 for m=0..36 (o_m=(-1)^m); at m=9 (k,o)=(0,-1)", okM)

n=sum(1 for _,c in res if c); print(f"\n{n}/{len(res)} checks, {len(res)-n} fail")
