#!/usr/bin/env python3
"""Exact finite checks for The Geometry of Reference (v1.0).

Requires Python 3 and SymPy. Checks identities and the specified wave,
not the external RH proof, general canonical-form theorem, or inverse
stability theorem. The paper supplies their mathematical arguments.
"""
import sympy as sp
from itertools import combinations
from math import comb

N = 0
def simplify(x):
    if isinstance(x, sp.MatrixBase):
        return x.applyfunc(sp.simplify)
    return sp.simplify(x)

def equals(label, lhs, rhs=0):
    global N
    d = simplify(lhs - rhs)
    assert d == (sp.zeros(*d.shape) if isinstance(d, sp.MatrixBase) else 0), (label, d)
    N += 1
    print(f"{N:02d} PASS {label}")

def check(label, statement):
    global N
    assert statement, label
    N += 1
    print(f"{N:02d} PASS {label}")

def comm(a,b):
    return a*b-b*a

I2 = sp.eye(2)
Q = sp.Matrix([[1,1],[1,0]])
P = sp.diag(0,1)
O = comm(Q,P)
G = comm(Q,O)
r5 = sp.sqrt(5)
phi = (1+r5)/2
eta = sp.diag(-1,1,1,1)
root = sp.diag(G,I2)
M = G/r5
J = Q-I2/2

# Central signs, root, invariant transport, clock.
check("both Yukawa sign rows preserve the product", (-1)*1*(-1)==(-1)*(-1)*1==1)
equals("marked quarter-turn", O, sp.Matrix([[0,1],[-1,0]]))
equals("second commutator", G, sp.Matrix([[-2,1],[1,2]]))
equals("Q polynomial", Q**2,Q+I2)
equals("quarter-turn square", O**2,-I2)
equals("metric square", G**2,5*I2)
equals("metric determinant", G.det(),sp.Integer(-5))
equals("integer transport sign", Q.T*G*Q,-G)
equals("mirror involution", M*M,I2)
equals("mirror reverses traceless generator", M*J*M,-J)
equals("traceless generator square", J*J,5*I2/4)
equals("first projector derivative", sp.I*comm(Q,P),sp.I*O)
equals("second projector derivative", -comm(Q,comm(Q,P)),-G)
Pc=(3*I2-Q)/5
equals("center commutes with generator", comm(Q,Pc),sp.zeros(2))
equals("initial oscillator equation", -G+5*(P-Pc),sp.zeros(2))
equals("one-period traceless lift", sp.cos(sp.pi)*I2-sp.I*sp.sin(sp.pi)*2*J/r5,-I2)
equals("two-period traceless lift", sp.cos(2*sp.pi)*I2-sp.I*sp.sin(2*sp.pi)*2*J/r5,I2)
equals("one-period projector", (-I2)*P*(-I2),P)

psi0=sp.Matrix([1,sp.I])/sp.sqrt(2)
def mean(a): return simplify((psi0.conjugate().T*a*psi0)[0])
equals("Q variance",mean(Q*Q)-mean(Q)**2,sp.Rational(5,4))
equals("P variance",mean(P*P)-mean(P)**2,sp.Rational(1,4))
equals("covariance",mean((Q*P+P*Q)/2)-mean(Q)*mean(P),-sp.Rational(1,4))
equals("commutator expectation",mean(O),sp.I)
equals("Robertson-Schrodinger equality",sp.Rational(5,4)*sp.Rational(1,4),sp.Rational(1,16)+sp.Rational(1,4))

# Golden covectors, normalized two-form decomposition.
inv=root.inv()
lp=sp.Matrix([phi,1,0,0]); lm=sp.Matrix([-1/phi,1,0,0])
e2=sp.Matrix([0,0,1,0]); e3=sp.Matrix([0,0,0,1])
def dot(a,b,metric=inv): return simplify((a.T*metric*b)[0])
def wedge(a,b): return simplify(a*b.T-b*a.T)
def norm(F,metric=inv):
    return simplify(sum(F[i,j]*(metric*F*metric)[i,j] for i in range(4) for j in range(4))/2)
def wedge_square(F):
    return simplify(2*(F[0,1]*F[2,3]-F[0,2]*F[1,3]+F[0,3]*F[1,2]))
equals("positive golden edge null",dot(lp,lp))
equals("negative golden edge null",dot(lm,lm))
equals("golden cross-pair",dot(lp,lm),1)
equals("golden wedge coefficient",wedge(lp,lm)[0,1],r5)
equals("oriented metric volume",sp.sqrt(-root.det()),r5)
equals("root covector model", lp*lm.T+lm*lp.T+e2*e2.T+e3*e3.T,root)
check("six exterior-square components", comb(4,2)==1+4+1)
E,B=sp.symbols("E B",real=True)
Fcan=E*wedge(lp,lm)+B*wedge(e2,e3)
equals("electric norm",norm(wedge(lp,lm)),-1)
equals("magnetic norm",norm(wedge(e2,e3)),1)
equals("non-null canonical norm",norm(Fcan),B**2-E**2)
equals("non-null canonical wedge square",wedge_square(Fcan),2*E*B*r5)
a,b,c,d=sp.symbols("a b c d",real=True)
uvec=a*e2+b*e3; vvec=c*e2+d*e3
Fmix=wedge(lp,uvec)+wedge(lm,vvec)
equals("mixed sector norm",norm(Fmix),2*(a*c+b*d))
equals("mixed sector wedge square",wedge_square(Fmix),-2*r5*(a*d-b*c))
equals("one-edge light norm",norm(wedge(lp,e2)))
equals("one-edge light wedge square",wedge_square(wedge(lm,e3)))
equals("two edges plus transverse",norm(wedge(lp+lm,e2)),2)
equals("two edges minus transverse",norm(wedge(lp-lm,e2)),-2)
equals("mixed-sector exact determinant identity",(norm(Fmix)/2)**2+(wedge_square(Fmix)/(2*r5))**2,(a*a+b*b)*(c*c+d*d))

# Explicit wave in coordinates (u,v,x,y).
u,v,x,y=sp.symbols("u v x y",real=True)
kap,q=sp.symbols("kappa q",positive=True)
coords=(u,v,x,y)
H=-kap*(x*x+x**4/4)
g=sp.Matrix([[H,-1,0,0],[-1,0,0,0],[0,0,1,0],[0,0,0,1]])
gi=g.inv()
du,dv,dx,dy=[sp.eye(4)[:,i] for i in range(4)]
n=dv-H*du/2
th=sp.Matrix.vstack(((du+n)/r5).T,((du/phi-phi*n)/r5).T,dx.T,dy.T)
equals("golden coframe metric pullback",th.T*root*th,g)
equals("first golden edge is du",th.T*lp,du)
equals("second golden edge is minus n",th.T*lm,-n)
A=(x*x/2)*du
F=sp.Matrix(4,4,lambda i,j:sp.diff(A[j],coords[i])-sp.diff(A[i],coords[j]))
equals("potential differential",F,x*wedge(dx,du))
equals("wave in golden coframe",F,-x*th.T*wedge(lp,e2)*th)
equals("wave norm",norm(F,gi))
equals("wave wedge square",wedge_square(F))
equals("wave metric determinant",g.det(),-1)
Fup=simplify(gi*F*gi)
j=sp.Matrix([sum(sp.diff(Fup[i,k],coords[i]) for i in range(4)) for k in range(4)])
equals("Maxwell source",j,sp.Matrix([0,-1,0,0]))
# Exterior derivative.
for a,b,c in combinations(range(4),3):
    equals(f"Maxwell Bianchi {a}{b}{c}", sp.diff(F[b,c],coords[a])+sp.diff(F[c,a],coords[b])+sp.diff(F[a,b],coords[c]))

Gamma=[[[simplify(sum(gi[i,l]*(sp.diff(g[l,k],coords[j])+sp.diff(g[l,j],coords[k])-sp.diff(g[j,k],coords[l])) for l in range(4))/2) for k in range(4)] for j in range(4)] for i in range(4)]
Ric=sp.Matrix(4,4,lambda j,k:simplify(sum(sp.diff(Gamma[i][j][k],coords[i])-sp.diff(Gamma[i][j][i],coords[k])+sum(Gamma[i][i][l]*Gamma[l][j][k]-Gamma[i][k][l]*Gamma[l][j][i] for l in range(4)) for i in range(4))))
expected_R=kap*(1+3*x*x/2)*du*du.T
equals("Ricci tensor",Ric,expected_R)
scalar=simplify(sp.trace(gi*Ric))
equals("scalar curvature",scalar)
equals("transverse geodesic connection x",Gamma[2][0][0],kap*(x+x**3/2))
equals("transverse geodesic connection y",Gamma[3][0][0])
Tem=simplify(F*gi*F.T-g*norm(F,gi)/2)
equals("Maxwell stress",Tem,x*x*du*du.T)

# Spinor calculation in the source's orthonormal coframe, Dirac basis.
sqrt2=sp.sqrt(2)
tetrad=sp.Matrix.vstack((((1-H/2)*du+dv)/sqrt2).T,dx.T,dy.T,(((-1-H/2)*du+dv)/sqrt2).T)
frame=simplify(tetrad.inv())
equals("source orthonormal coframe metric",tetrad.T*eta*tetrad,g)
sig=[sp.Matrix([[0,1],[1,0]]),sp.Matrix([[0,-sp.I],[sp.I,0]]),sp.diag(1,-1)]
beta=sp.diag(1,1,-1,-1)
alpha=[sp.BlockMatrix([[sp.zeros(2),s],[s,sp.zeros(2)]]).as_explicit() for s in sig]
gam=[sp.I*beta]+[sp.I*beta*a for a in alpha]
for a in range(4):
    for b in range(a,4):
        equals(f"Clifford {a}{b}",gam[a]*gam[b]+gam[b]*gam[a],2*eta[a,b]*sp.eye(4))
gup=[simplify(sum((frame[mu,a]*gam[a] for a in range(4)),sp.zeros(4))) for mu in range(4)]
gdown=[simplify(sum((g[mu,k]*gup[k] for k in range(4)),sp.zeros(4))) for mu in range(4)]
spin=[]
for mu in range(4):
    # Cartan/Levi-Civita connection omega^a_b = e^a_nu nabla e_b^nu.
    cov=sp.Matrix(4,4,lambda nu,b:sp.diff(frame[nu,b],coords[mu])+sum(Gamma[nu][mu][l]*frame[l,b] for l in range(4)))
    omega=simplify(eta*tetrad*cov)
    equals(f"spin connection antisymmetry {mu}",omega+omega.T,sp.zeros(4))
    spin.append(simplify(sum((omega[a,b]*gam[a]*gam[b]/4 for a in range(4) for b in range(4)),sp.zeros(4))))
psi=sp.exp(-sp.I*q*u)*sp.Matrix([1,0,1,0])/sp.sqrt(2*sp.sqrt(2)*q)
bar=simplify(psi.conjugate().T*beta)
D=[simplify(psi.diff(coords[mu])+spin[mu]*psi-sp.I*q*A[mu]*psi) for mu in range(4)]
Db=[simplify(bar.diff(coords[mu])-bar*spin[mu]+sp.I*q*A[mu]*bar) for mu in range(4)]
equals("massless Dirac equation",sum((gup[mu]*D[mu] for mu in range(4)),sp.zeros(4,1)),sp.zeros(4,1))
jpsi=sp.Matrix([simplify((sp.I*q*bar*gup[mu]*psi)[0]) for mu in range(4)])
equals("spinor current equals Maxwell source",jpsi,j)
Tpsi=sp.Matrix(4,4,lambda mu,nu:simplify(-(bar*gdown[mu]*D[nu]+bar*gdown[nu]*D[mu]-Db[mu]*gdown[nu]*psi-Db[nu]*gdown[mu]*psi)[0]/4))
equals("Dirac stress",Tpsi,(1+x*x/2)*du*du.T)
equals("Einstein equation all components",Ric-scalar*g/2,kap*(Tem+Tpsi))

# Representative analytic identities on the Poisson carrier.
t,rr=sp.symbols("t r",real=True,positive=True)
Pker=rr/(sp.pi*(rr*rr+t*t))
equals("Poisson kernel is harmonic",sp.diff(Pker,t,2)+sp.diff(Pker,rr,2))
equals("angular primitive",sp.diff(sp.atan(t/rr),t),sp.pi*Pker)
equals("unit mass per occurrence",sp.limit(sp.atan(t/rr),t,sp.oo)/sp.pi-sp.limit(sp.atan(t/rr),t,-sp.oo)/sp.pi,1)
equals("endpoint weight",sp.limit(sp.atan(1/rr)/sp.pi,rr,0,dir="+"),sp.Rational(1,2))
s,k=sp.symbols("s k",positive=True)
equals("scope multiplier composition",sp.exp(-s*k)*sp.exp(-rr*k),sp.exp(-(rr+s)*k))
print(f"\n{N}/{N} checks passed. Finite identities and the stated wave only.")
