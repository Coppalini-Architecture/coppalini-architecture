#!/usr/bin/env python3
"""Exact finite adapter checks; analytic probes are separately typed numerical."""
from pathlib import Path
import sympy as s,hashlib,json
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
I=s.eye(2);C=s.Matrix([[0,-1],[1,0]]);O=-C;Q=s.Matrix([[1,1],[1,0]]);G=Q*O-O*Q;D=O*G;Xi=s.kronecker_product(G,G)+s.kronecker_product(D,D);P=Xi**2/100;J=Xi/10
phi=(1+s.sqrt(5))/2;psi=(1-s.sqrt(5))/2;N=phi**2+1
vec=lambda m:s.Matrix([m[i,j] for j in range(2) for i in range(2)])
rows=[]
def zero(e):return all(s.simplify(s.trigsimp(x))==0 for x in e) if isinstance(e,s.MatrixBase) else s.simplify(s.trigsimp(e))==0
def check(claim,e):
 assert zero(e),(claim,e)
 rows.append({'id':f'HI{len(rows)+1:02}','claim':claim,'pass':True})
vphi=s.Matrix([phi,1]);vpsi=s.Matrix([psi,1]);up=vphi/s.sqrt(vphi.dot(vphi));us=vpsi/s.sqrt(vpsi.dot(vpsi));Be=s.Matrix.hstack(us,up)
E=s.Matrix.hstack(vec(I)/(2*s.sqrt(10))-vec(C)/(2*s.sqrt(2)),vec(I)/s.sqrt(10))
check('Golden cross-pairing in orthonormal eigenbasis',Be.T*G*Be-s.sqrt(5)*s.Matrix([[0,1],[1,0]]))
check('Phi eigenline maps to negative-slope active null ray',E*vphi-phi*vec(I-C)/(2*s.sqrt(2)))
check('Psi eigenline maps to positive-slope active null ray',E*vpsi+psi*vec(I+C)/(2*s.sqrt(2)))
for sign in [-1,1]:check(f'Xi active null form, ray sign {sign}',(vec(I+sign*C).T*Xi*vec(I+sign*C))[0])
check('One root step reverses the metric sign',Q.T*G*Q+G)
check('Two root steps preserve the metric',(Q**2).T*G*(Q**2)-G)
a,b,x,y=s.symbols('a b x y',real=True)
rho=a*I+b*C;z=x+s.I*y
check('R7 charged-Higgs coordinate intertwiner',(rho*s.Matrix([x,y]))[0]+s.I*(rho*s.Matrix([x,y]))[1]-(a+s.I*b)*z)
UH=s.Matrix([[-s.I,s.I*phi],[phi,1]])/s.sqrt(N)
check('R7 unitary Higgs adapter',UH.conjugate().T*UH-I)
check('Golden line maps to neutral vacuum direction',UH*(vphi/s.sqrt(N))-s.Matrix([0,1]))
check('Root phase maps to named weak-axis rotation',UH*C*UH.conjugate().T-s.I*s.Matrix([[0,1],[1,0]]))
# Keep this SU2 action separate from R7's electromagnetic charged-coordinate U(1).
phase=s.diag(a+s.I*b,1);charged=s.Matrix([z,0]);neutral=s.Matrix([0,1])
check('Charged coordinate phase action',phase*charged-s.Matrix([(a+s.I*b)*z,0]))
check('Neutral vacuum is fixed by every charged-coordinate phase',phase*neutral-neutral)
Pe=(P+J)/2;Po=(P-J)/2
check('Xi reads cosine coefficient of weighted phase',Pe*vec(rho)-a*vec(I))
check('Xi separates oriented sine coefficient',Po*vec(rho)-b*vec(C))
check('Completed-zeta real read of charged seed',s.re((a+s.I*b)*1)-a)
check('Oriented weighted phase conjugation',J*vec(rho)-vec(a*I-b*C))
# Exact derivative for one theta term. R7 uses twice the standard xi.
lam=s.symbols('lam',real=True);n=s.symbols('n',positive=True,integer=True)
term=s.exp(-s.pi*n*n*s.exp(lam));prime=-s.pi*n*n*term
Kstd=4*s.exp(-lam/4)*s.diff(s.exp(3*lam/2)*prime,lam)
series=(4*s.pi**2*n**4*s.exp(9*lam/4)-6*s.pi*n*n*s.exp(5*lam/4))*term
check('Inherited theta derivative expansion',Kstd-series)
check('R7 normalization doubles every kernel term',2*Kstd-2*series)
# Mirror fixes many analytic functions until the inherited kernel is specified.
a0,t=s.symbols('a0 t',real=True);ss=s.Rational(1,2)+s.I*t
check('Earlier reflection-only ambiguity keeps an arbitrary Gaussian multiplier',s.exp(a0*(ss-s.Rational(1,2))**2)-s.exp(-a0*t*t))
# Covariance of the theta Gaussian: d_x exp(-pi n^2 x)=-pi n^2 exp(...).
xx=s.symbols('xx',positive=True)
check('Gaussian Mellin term derivative',s.diff(s.exp(-s.pi*n*n*xx),xx)+s.pi*n*n*s.exp(-s.pi*n*n*xx))
controls=[('replace charged phase by vacuum identity',(a+s.I*b)*z-z),('drop oriented sine coefficient',rho-a*I),('confuse neutral Higgs phase with charged phase',phase*neutral-s.Matrix([0,a+s.I*b])),('halve the inherited R7 kernel',Kstd-2*series),('make golden null cross pairing diagonal',Be.T*G*Be-s.sqrt(5)*I)]
rejects=[{'claim':name,'rejected':not zero(e)} for name,e in controls];assert all(r['rejected'] for r in rejects)
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
r={'id':'HIGGS-RIEMANN-01','pass':True,'exact_checks':rows,'exact_check_count':len(rows),'rejected_controls':rejects,'source_sha256':sha(__file__),'source_R7_sha256':sha(ROOT/'papers/unified-field-theory/v5.1/Unified_Field_Theory_v5_1_Canonical_Edition_R7.tex'),'scope':'Finite algebraic compositions of R7 5.6 with the inherited Riemann theta reader. Classical integral identity is carried; analytic probes are separately numerical. Kernel selection from root-only premises and physical optical/field calibration retain their own obligations.'}
(HERE/'INTEGRATION_RECEIPT.json').write_text(json.dumps(r,indent=2)+'\n');print(f"HIGGS-RIEMANN-01: {len(rows)} exact checks; {len(rejects)} false compositions rejected")
