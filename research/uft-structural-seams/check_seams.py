#!/usr/bin/env python3
"""Exact symbolic replay of five R7 seams; independent of published receipts."""
import hashlib,json,sys
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
rows=[]
def zero(x):
 if isinstance(x,s.MatrixBase): return all(s.simplify(t)==0 for t in x)
 return s.simplify(x)==0
def check(name,expr):
 ok=zero(expr);rows.append({'id':f'S{len(rows)+1:03}','claim':name,'pass':ok})
 if not ok:raise AssertionError(name+': '+str(expr))
I=s.eye(2);C=s.Matrix([[0,-1],[1,0]]);O=-C
Q=s.Matrix([[1,1],[1,0]]);G=Q*O-O*Q;D=O*G
H=G/s.sqrt(5);S=D/s.sqrt(5)
kron=s.kronecker_product
Xi=kron(G,G)+kron(D,D);P=Xi**2/100
eta=s.diag(G,I);eta0=s.diag(-1,1,1,1);axial=s.diag(s.zeros(2),C)
J=kron(I,C)
check('Xi active projection is idempotent',P**2-P)
check('Xi anticommutes with the phase complex structure',Xi*J+J*Xi)
check('phase complex structure preserves both Xi planes',P*J-J*P)
check('Xi active and kernel planes have two real dimensions each',s.Integer(P.rank()-2))
E=s.Matrix([[1/(2*s.sqrt(10)),1/s.sqrt(10)],[-1/(2*s.sqrt(2)),0],[1/(2*s.sqrt(2)),0],[1/(2*s.sqrt(10)),1/s.sqrt(10)]])
check('retained embedding pulls Xi back to G',E.T*Xi*E-G)
check('embedding is active',P*E-E)
check('root antipode transports to active-plane antipode',E*(-I)-(-s.eye(4))*E)
check('active-plane antipode preserves Xi',(-s.eye(4)).T*Xi*(-s.eye(4))-Xi)
# The full real Clifford display, including the disconnected frame lift.
gamma=[kron(C,I),kron(H,I),-kron(S,H),-kron(S,S)]
for a in range(4):
 for b in range(a,4):check(f'Clifford relation {a}{b}',gamma[a]*gamma[b]+gamma[b]*gamma[a]-2*eta0[a,b]*s.eye(4))
K=s.diag(-I,I);B=gamma[0]*gamma[1];spinminus=-s.eye(4)
check('coframe antipode preserves eta',K.T*eta*K-eta)
check('coframe antipode preserves axial form',K.T*axial*K-axial)
check('disconnected Pin lift squares to identity',B**2-s.eye(4))
for a in range(4):
 check(f'Pin lift projects to root-plane antipode on vector {a}',B*gamma[a]*B-K[a,a]*gamma[a])
 check(f'spin central sign projects to vector identity {a}',spinminus*gamma[a]*spinminus-gamma[a])
check('Pin lift commutes with spin central sign',B*spinminus-spinminus*B)
check('spatial rotor generator squares to minus identity',J**2+s.eye(4))
# Xi loses the chosen basis and cannot reconstruct a distinguished axis.
check('root quadratic sign is invisible on comparison tensor',kron(-G,-G)+kron(-D,-D)-Xi)
# Two amplitude extension and a null sector, all on one fixed reference metric.
a,b=s.symbols('a b',real=True)
F=s.diag(a*C,b*C)
def pf(f):return f[0,1]*f[2,3]-f[0,2]*f[1,3]+f[0,3]*f[1,2]
inv=eta.inv()
check('two-amplitude electromagnetic invariant',-s.trace((inv*F)**2)/2-(b*b-a*a/5))
check('two-amplitude Pfaffian',pf(F)-a*b)
check('two-amplitude determinant',F.det()-a*a*b*b)
check('original reference field is a=0 b=chi',F.subs({a:0,b:1})-axial)
# In an orthonormal frame, (e0+e1) wedge e2 is nonzero and null.
null=s.zeros(4);null[0,2]=null[1,2]=1;null[2,0]=null[2,1]=-1
check('null Maxwell reference is simple',pf(null))
check('null Maxwell reference has zero invariant',-s.trace((eta0*null)**2)/2)
check('null Maxwell reference has rank two',s.Integer(null.rank()-2))
# This calculation is algebraic: Maxwell closure dF=0 remains a differential input.
q,u,d,l,e,h=s.symbols('q u d l e h',real=True)
charges=[q,u,d,l,e,h]
conditions=[-q-h+u,-q+h+d,-l+h+e,3*q+l,6*q-3*u-3*d+2*l-e]
sol=s.linsolve(conditions,charges)
expected=(q,4*q,-2*q,-3*q,-6*q,3*q)
assert len(sol)==1
parametric=next(iter(sol))
for actual,wanted in zip(parametric,expected):
 assert s.simplify(actual.subs(h,3*q)-wanted)==0
check('hypercharge constraints have exactly the stated one-dimensional kernel',s.Integer(s.linear_eq_to_matrix(conditions,charges)[0].rank()-5))
sub=dict(zip(charges,expected))
check('remaining color-hypercharge anomaly vanishes',(2*q-u-d).subs(sub))
check('cubic hypercharge anomaly vanishes',(6*q**3-3*u**3-3*d**3+2*l**3-e**3).subs(sub))
# Complete color algebra and the minimum added seed for Lie closure.
def unit(i,j):
 m=s.zeros(3);m[i,j]=1;return m
lambdas=[unit(0,1)+unit(1,0),-s.I*unit(0,1)+s.I*unit(1,0),unit(0,0)-unit(1,1),unit(0,2)+unit(2,0),-s.I*unit(0,2)+s.I*unit(2,0),unit(1,2)+unit(2,1),-s.I*unit(1,2)+s.I*unit(2,1),(unit(0,0)+unit(1,1)-2*unit(2,2))/s.sqrt(3)]
Z=[-s.I*t/2 for t in lambdas]
br=lambda x,y:x*y-y*x
check('color complement seed recovers Z5',2*br(Z[2],Z[3])-Z[4])
check('color complement seed recovers Z7',2*br(Z[0],Z[3])-Z[6])
check('color complement seed recovers Z6',2*br(Z[1],Z[3])-Z[5])
check('color complement seed recovers Z8',(2*br(Z[3],Z[4])-Z[2])/s.sqrt(3)-Z[7])
for i in range(3):check(f'color singlet commutes with root su2 direction {i+1}',br(Z[7],Z[i]))
check('color basis has eight real-linearly independent directions',s.Integer(s.Matrix.hstack(*[z.reshape(9,1) for z in Z]).rank()-8))
# General metric-variation right inverse, at an invertible symbolic coframe.
x0,x1,x2,x3=s.symbols('x0:4',nonzero=True,real=True)
T=s.Matrix([[x0,1,0,0],[0,x1,1,0],[0,0,x2,1],[0,0,0,x3]])
hs=s.symbols('h0:10',real=True);dh=s.Matrix([[hs[0],hs[1],hs[2],hs[3]],[hs[1],hs[4],hs[5],hs[6]],[hs[2],hs[5],hs[7],hs[8]],[hs[3],hs[6],hs[8],hs[9]]])
g=T.T*eta*T;dt=T*g.inv()*dh/2
check('coframe metric differential has a right inverse',dt.T*eta*T+T.T*eta*dt-dh)
check('coframe right inverse agrees with inverse-transpose formula',dt-eta.inv()*T.T.inv()*dh/2)
# Source witness: metric curvature, Maxwell source and stress are recomputed.
u0,v0,x,y=s.symbols('u v x y',real=True);kap=s.symbols('kappa',positive=True);qq=s.symbols('q',positive=True)
coords=[u0,v0,x,y];profile=-kap*(x*x+x**4/4)
gw=s.Matrix([[profile,-1,0,0],[-1,0,0,0],[0,0,1,0],[0,0,0,1]]);gi=gw.inv()
conn=[[[s.simplify(sum(gi[r,t]*(s.diff(gw[t,n],coords[m])+s.diff(gw[t,m],coords[n])-s.diff(gw[m,n],coords[t])) for t in range(4))/2) for n in range(4)]for m in range(4)]for r in range(4)]
ric=s.Matrix(4,4,lambda m,n:s.simplify(sum(s.diff(conn[r][m][n],coords[r])-s.diff(conn[r][m][r],coords[n])+sum(conn[r][r][t]*conn[t][m][n]-conn[r][n][t]*conn[t][m][r] for t in range(4)) for r in range(4))))
rr=s.zeros(4);rr[0,0]=kap*(1+s.Rational(3,2)*x*x);check('R7 null-wave Ricci tensor',ric-rr)
Aw=s.Matrix([x*x/2,0,0,0]);Fw=s.Matrix(4,4,lambda m,n:s.diff(Aw[n],coords[m])-s.diff(Aw[m],coords[n]));Fr=gi*Fw*gi
j=s.Matrix([sum(s.diff(Fr[m,n],coords[m]) for m in range(4)) for n in range(4)])
check('R7 null-wave Maxwell source',j-s.Matrix([0,-1,0,0]));check('R7 wave is null',-s.trace((gi*Fw)**2)/2)
Tem=Fw*gi*Fw.T;em=s.zeros(4);em[0,0]=x*x;check('R7 null-wave electromagnetic stress',Tem-em)
# R7 3.1 Dirac Hamiltonian basis, with beta=diag(I,-I).
# The component column in 9.3.1 must be read in this basis, not 3.3 chiral coordinates.
sigma=[s.eye(2),s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-s.I],[s.I,0]]),s.diag(1,-1)]
beta=s.diag(1,1,-1,-1)
alpha=[s.BlockMatrix([[s.zeros(2),sigma[a]],[sigma[a],s.zeros(2)]]).as_explicit() for a in range(1,4)]
gc=[s.I*beta]+[s.I*beta*t for t in alpha]
tet=s.Matrix([[(1-profile/2)/s.sqrt(2),1/s.sqrt(2),0,0],[0,0,1,0],[0,0,0,1],[(-1-profile/2)/s.sqrt(2),1/s.sqrt(2),0,0]])
ti=tet.inv();gu=[sum((ti[m,a]*gc[a] for a in range(4)),s.zeros(4)) for m in range(4)]
check('R7 witness tetrad reads its metric',tet.T*eta0*tet-gw)
spin=[]
for m in range(4):
 om=s.Matrix(4,4,lambda a,b:s.simplify(eta0[a,a]*sum(tet[a,n]*(s.diff(ti[n,b],coords[m])+sum(conn[n][m][r]*ti[r,b] for r in range(4))) for n in range(4))))
 spin.append(s.simplify(sum((om[a,b]*gc[a]*gc[b]/4 for a in range(4) for b in range(4)),s.zeros(4))))
psi=s.exp(-s.I*qq*u0)*s.Matrix([1,0,1,0])/s.sqrt(2*s.sqrt(2)*qq)
Ds=[s.diff(psi,c)+(spin[m]-s.I*qq*Aw[m]*s.eye(4))*psi for m,c in enumerate(coords)]
check('R7 coupled wave solves massless curved Dirac equation',sum((gu[m]*Ds[m] for m in range(4)),s.zeros(4,1)))
bar=psi.conjugate().T*beta
jc=s.Matrix([s.simplify((s.I*qq*bar*gu[m]*psi)[0]) for m in range(4)])
check('R7 charged spinor supplies exactly the Maxwell source',jc-j)
glo=[sum((gw[m,n]*gu[n] for n in range(4)),s.zeros(4)) for m in range(4)]
Ts=s.Matrix(4,4,lambda m,n:s.simplify(-(bar*glo[m]*Ds[n]+bar*glo[n]*Ds[m]-Ds[n].conjugate().T*beta*glo[m]*psi-Ds[m].conjugate().T*beta*glo[n]*psi)[0]/4))
expectedstress=s.zeros(4);expectedstress[0,0]=1+x*x/2
check('R7 spinor stress with the stated sign convention',Ts-expectedstress)
check('R7 witness solves the coupled Einstein equation',ric-kap*(Ts+Tem))
# Deliberate incorrect closures must be caught by the same equality predicate.
mutations=[('identify Pin frame lift with central spin sign',B-spinminus),('allow rank-four field in original image',pf(F).subs({a:1,b:1})),('force null field to fixed unit invariant',-s.trace((eta0*null)**2)/2-1),('erase the hypercharge family',q),('root-only brackets produce a complement seed',br(Z[0],Z[1])-Z[3]),('remove spinor stress from sourced witness',ric-kap*Tem)]
controls=[{'claim':name,'rejected':not zero(expr)} for name,expr in mutations]
assert all(r['rejected'] for r in controls)
source=ROOT/'papers/unified-field-theory/v5.1/Unified_Field_Theory_v5_1_Canonical_Edition_R7.tex'
receipt={'id':'SEAM-01','date':'2026-12-07','engine':'SymPy '+s.__version__,'checks':rows,'pass':all(r['pass'] for r in rows),'check_count':len(rows),'mutation_controls':controls,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'scope':'Exact symbolic algebra and direct replay of the R7 coupled witness. This receipt is separate from the Lean proof receipt; physical selection and general source-update law retain their stated obligations.'}
(HERE/'RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(f"SEAM-01: {len(rows)}/{len(rows)} exact checks; {len(controls)}/{len(controls)} altered closures rejected")
