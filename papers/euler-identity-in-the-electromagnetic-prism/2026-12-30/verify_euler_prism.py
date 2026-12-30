#!/usr/bin/env python3
"""Exact symbolic checks of the declared orientation, Hodge phases and stress read.

Requires SymPy. This checks finite tensor identities; the paper gives the
pointwise rank-one recovery proof and the differential Maxwell conditions.
"""
import hashlib, json, sys
from itertools import combinations
from pathlib import Path
import sympy as s

checks = []
def check(name, value):
    if isinstance(value, s.MatrixBase):
        ok = all(s.simplify(x) == 0 for x in value)
    elif isinstance(value, (tuple, list)):
        ok = all(s.simplify(x) == 0 for x in value)
    elif isinstance(value, bool):
        ok = value
    else:
        ok = s.simplify(value) == 0
    if not ok:
        raise AssertionError(name)
    checks.append(name)
    print(f"{len(checks):02d} PASS {name}")

pairs = list(combinations(range(4), 2))
def signperm(indices):
    return 0 if len(set(indices)) != 4 else (-1)**sum(
        indices[i] > indices[j] for i in range(4) for j in range(i+1,4)
    )
def wedge_matrix():
    return s.Matrix(6,6,lambda i,j: signperm(pairs[i]+pairs[j]))
def gram(inv):
    return s.Matrix(6,6,lambda i,j:
        inv[pairs[i][0],pairs[j][0]]*inv[pairs[i][1],pairs[j][1]]
        -inv[pairs[i][0],pairs[j][1]]*inv[pairs[i][1],pairs[j][0]])
def matrix_form(v):
    A=s.zeros(4)
    for (i,j),a in zip(pairs,v):
        A[i,j]=a; A[j,i]=-a
    return A
def form_vector(F):
    return s.Matrix([F[i,j] for i,j in pairs])
def stress(g,F):
    gi=g.inv(); I=s.trace(F.T*gi*F*gi)/2
    return F*gi*F.T-I*g/2

Q=s.Matrix([[1,1],[1,0]])
Omega=s.Matrix([[0,1],[-1,0]])
G=Q*Omega-Omega*Q
phi=(1+s.sqrt(5))/2
check("marked commutator",G-s.Matrix([[-2,1],[1,2]]))
check("marked quarter-turn squares to negative identity",Omega**2+s.eye(2))
check("template square",G**2-5*s.eye(2))
L=s.Matrix([[phi,1],[-1/phi,1]])
check("golden covector pairings",L*G.inv()*L.T-s.Matrix([[0,1],[1,0]]))
check("oriented golden area",L.det()-s.sqrt(5))
# null coframe order (ell+,ell-,theta2,theta3), volume +0123.
g=s.diag(1,1,1,1);g[:2,:2]=s.Matrix([[0,1],[1,0]])
W=wedge_matrix(); K=gram(g.inv())
J=W.inv()*K
check("defining Hodge pairing",W*J-K)
check("Lorentzian Hodge star squares to negative identity",J**2+s.eye(6))
# basis (E,B,a,-b,c,d) in coordinate wedge order (01,02,03,12,13,23).
S=s.Matrix.hstack(*[s.eye(6)[:,i]*sgn for i,sgn in [(0,1),(5,1),(1,1),(2,-1),(3,1),(4,1)]])
check("three identical marked quarter-turns",S.inv()*J*S-s.diag(Omega,Omega,Omega))
check("quarter-turn half phase",J**2+s.eye(6))
check("quarter-turn full phase",J**4-s.eye(6))
check("Hodge anti-isometry",J.T*K*J+K)
check("Hodge symmetry for the induced pairing",J.T*K-K*J)
v=s.Matrix(s.symbols('f01 f02 f03 f12 f13 f23',real=True))
C,D=s.symbols('C D',real=True)
rot=C*s.eye(6)+D*J
I=lambda t:(t.T*K*t)[0]
P=lambda t:(t.T*W*t)[0]
check("signed invariant under duality",I(rot*v)-((C*C-D*D)*I(v)-2*C*D*P(v)))
check("oriented invariant under duality",P(rot*v)-((C*C-D*D)*P(v)+2*C*D*I(v)))
F=matrix_form(v); Fstar=matrix_form(J*v)
check("stress equals its dual",stress(g,F)-stress(g,Fstar))
check("stress recovered from the squared dual pair",stress(g,F)-(F*g.inv()*F.T+Fstar*g.inv()*Fstar.T)/2)
check("cross stress cancels",stress(g,F+Fstar)-2*stress(g,F))
check("rotation preserves stress on the unit circle",stress(g,matrix_form(rot*v))-(C*C+D*D)*stress(g,F))
u1,u2,v1,v2=s.symbols('u1 u2 v1 v2',real=True)
mixed=s.Matrix([0,u1,u2,v1,v2,0])
check("mixed invariant I = 2 u dot v",I(mixed)-2*(u1*v1+u2*v2))
check("mixed wedge orientation",P(mixed)+2*(u1*v2-u2*v1))
for idx in (1,2,3,4):
    a=s.eye(6)[:,idx]
    check(f"null basis invariant {idx}",[I(a),P(a)])
check("plus-edge polarization stays on edge",J*s.eye(6)[:,1]-s.eye(6)[:,2])
check("minus-edge polarization stays on edge",J*s.eye(6)[:,3]+s.eye(6)[:,4])
# Orthonormal observer, signature (-+++), F_0i=E_i and F_ij=epsilon_ijk B_k.
E=s.Matrix(s.symbols('E1 E2 E3',real=True)); B=s.Matrix(s.symbols('B1 B2 B3',real=True))
m=s.diag(-1,1,1,1)
f=s.zeros(4)
for i in range(3):
 f[0,i+1]=E[i];f[i+1,0]=-E[i]
 for j in range(3):
  f[i+1,j+1]=sum(s.LeviCivita(i,j,k)*B[k] for k in range(3))
T=stress(m,f)
w=(E.dot(E)+B.dot(B))/2
check("observer energy",T[0,0]-w)
check("signed energy flux",s.Matrix(T[0,1:]).T-E.cross(B))
check("spatial stress",T[1:,1:]-(w*s.eye(3)-E*E.T-B*B.T))
z=E+s.I*B
R=s.Matrix(3,3,lambda i,j: w*int(i==j)-T[i+1,j+1]-s.I*sum(s.LeviCivita(i,j,k)*T[0,k+1] for k in range(3)))
check("stress determines the Hermitian rank-one read",R-z*z.conjugate().T)
check("orthonormal Hodge duality action on observer variables",matrix_form(W.inv()*gram(m.inv())*form_vector(f))-matrix_form(form_vector(f).subs({**{E[i]:B[i] for i in range(3)},**{B[i]:-E[i] for i in range(3)}},simultaneous=True)))
# Explicit wave: F=-x ell+ wedge theta2, *F=-x ell+ wedge theta3.
x=s.symbols('x',real=True)
wave=-x*s.eye(6)[:,1]
target=s.zeros(4);target[0,0]=x*x
check("null wave light-type field",[I(wave),P(wave)])
check("wave dual stays on the same null edge",J*wave+x*s.eye(6)[:,2])
check("wave stress along light edge",stress(g,matrix_form(wave))-target)
check("wave stress invariant under polarization turn",stress(g,matrix_form(rot*wave))-(C*C+D*D)*target)
print(f"{len(checks)}/{len(checks)} exact checks passed")
if len(sys.argv)>1:
 out=Path(sys.argv[1])
 out.write_text(json.dumps({'status':'PASS','checks_passed':len(checks),'checks_failed':0,'checks':checks,
 'scope':'finite symbolic identities; pointwise electromagnetic stress and orientation; no claim of full sourced dynamical duality or new experimental result',
 'sympy':s.__version__,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},indent=2)+'\n')
