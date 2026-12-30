#!/usr/bin/env python3
"""Exact symbolic checks of the stated finite identities and source addresses.
Run: python verify_endurance.py (requires SymPy 1.14 or compatible).
This is a replay of algebra and custody, not a proof of the supplied physical
premises, Wigner/Bargmann/Stone, or independent validation of the literature.
"""
from pathlib import Path
import json,re,hashlib
import sympy as S
from sympy import Matrix, I, sqrt, Rational as R
P=Path(__file__).resolve().parent
checks=[]
def check(name,condition):
    if not bool(condition): raise AssertionError(name)
    checks.append(name)
def eq(name,x,y):
    d=x-y
    if isinstance(d,S.MatrixBase): check(name,all(S.simplify(z)==0 for z in d))
    else: check(name,S.simplify(d)==0)
def comm(a,b):return a*b-b*a
def norm(a):return S.trace(a.H*a)
Q=Matrix([[1,1],[1,0]]); J=S.eye(2); P0=S.diag(0,1)
O=comm(Q,P0); G=comm(Q,O); H=G/sqrt(5); K=(2*Q-J)/sqrt(5)
eq('E2 Q squared',Q**2,Q+J)
eq('E2 Q Hermitian',Q.H,Q)
eq('E2 Hückel symmetric block',Matrix([[1,1],[1,0]]),Q)
eq('E3 turn',O,Matrix([[0,1],[-1,0]]))
eq('E3 G',G,Matrix([[-2,1],[1,2]]))
eq('E3 turn squared',O**2,-J)
eq('E3 form squared',G**2,5*J)
eq('E3 determinant',G.det(),-5)
a,b,c,d=S.symbols('a b c d',integer=True)
A=Matrix([[a,b],[c,d]])
eq('E3 general determinant',-comm(A,O).det(),S.trace(A)**2+(b-c)**2-4*A.det())
eq('E3 zero trace det -1 means involution',A**2-S.trace(A)*A+A.det()*J,S.zeros(2))
eq('E3 bound attained',-comm(Q,O).det(),5)
eq('E3 mirror involution',H**2,J)
eq('E3 mirror generator',H*Q*H,J-Q)
eq('E3 inverse relation',J-Q,-Q.inv())
eq('E5 normalized prepared Dirac block',Matrix([[R(1,2),1],[1,-R(1,2)]]),Q-J/2)
eq('E6 first derivative',-I*comm(Q,P0),-I*O)
eq('E6 second derivative',-comm(Q,comm(Q,P0)),-G)
eq('E6 K squared',K**2,J)
t=S.symbols('theta',real=True)
V=S.cos(t)*J-I*S.sin(t)*K
eq('E6 unitary without scalar phase',V.H*V,J)
psi=V*Matrix([0,1])
eq('E6 state column',psi,Matrix([-2*I*S.sin(t)/sqrt(5),S.cos(t)+I*S.sin(t)/sqrt(5)]))
rho=psi*psi.H
eq('E7 trace',S.trace(rho),1)
eq('E7 idempotence',rho*rho,rho)
eq('E7 left probability',rho[0,0],R(4,5)*S.sin(t)**2)
eq('E7 right probability',rho[1,1],1-R(4,5)*S.sin(t)**2)
bar=Matrix([[2,-1],[-1,3]])/5
eq('E7 exact period average',rho.applyfunc(lambda x:S.integrate(S.expand(x),(t,0,S.pi))/S.pi),bar)
D=rho-bar
eq('E7 orthogonal split',S.trace(bar*D),0)
eq('E7 central weight',norm(bar),R(3,5))
eq('E7 moving weight',norm(D),R(2,5))
eq('E7 unit weight',norm(rho),1)
eq('E7 speed squared',norm(rho.diff(t)*sqrt(5)/2),2)
eq('E7 recurrence',rho.subs(t,t+S.pi),rho)
alpha=S.symbols('alpha',real=True)
p=(1+S.cos(alpha)**2)/2; c=S.sin(alpha)**2/2
eq('E7 general weight split',p+c,1)
eq('E7 opposite gradients',S.diff(p,alpha),-S.diff(c,alpha))
eq('E8 mirrored reduced evolution',H*V*H,V.H)
eq('E8 direct recovery',V.H*rho*V,P0)
psi=Matrix([1,I])/sqrt(2)
def ev(A):return (psi.H*A*psi)[0]
def var(A):return ev(A*A)-ev(A)**2
eq('E9 Q variance',var(Q),R(5,4))
eq('E9 mark variance',var(P0),R(1,4))
eq('E9 covariance',ev((Q*P0+P0*Q)/2)-ev(Q)*ev(P0),-R(1,4))
eq('E9 commutator',ev(O),I)
eq('E9 equality',var(Q)*var(P0),R(5,16))
x=S.symbols('x0:4')
A=[S.Function(f'A{i}')(*x) for i in range(4)]
F=lambda m,n:S.diff(A[n],x[m])-S.diff(A[m],x[n])
from itertools import combinations
for l,m,n in combinations(range(4),3):
    eq(f'E10 exterior derivative {l}{m}{n}',S.diff(F(m,n),x[l])+S.diff(F(n,l),x[m])+S.diff(F(l,m),x[n]),0)
g0=S.diag(G,J); f0=S.diag(S.zeros(2),-O)
eq('E11 metric determinant',g0.det(),-5)
eq('E11 two-form antisymmetry',f0.T,-f0)
eq('E11 Pfaffian',f0[0,1]*f0[2,3]-f0[0,2]*f0[1,3]+f0[0,3]*f0[1,2],0)
eq('E11 contraction',S.trace(f0.T*g0.inv()*f0*g0.inv())/2,1)
C=Matrix([[1,2,0,0],[0,1,1,0],[1,0,1,1],[0,0,0,1]])
check('E11 test coframe invertible',C.det()!=0)
g=C.T*g0*C; f=C.T*f0*C
eq('E11 coframe contraction',S.trace(f.T*g.inv()*f*g.inv())/2,1)
eq('E11 coframe Pfaffian',f[0,1]*f[2,3]-f[0,2]*f[1,3]+f[0,3]*f[1,2],0)
s=(P/'Endurance_of_Motion_Open_Letter.tex').read_text()
deck=(P/'Reference_Deck.tex').read_text()
records=json.loads((P/'Lineage.json').read_text())['records']
ids=list(map(int,re.findall(r'\\hypertarget\{d(\d+)\}',deck)))
check('Deck complete 122 identifiers',ids==list(range(1,123)))
for fname,digest in [('Reference_Deck.tex','4a3c78f39d6f4228dbc294809d8e6bf5502c14a445361d06297624586562c65e'),('Reference_Deck.pdf','5892fd4d876e37c304d5a0f7fa2cab15a86e3461d1ee6944a5f255328301aa9b')]:
    check('Unchanged '+fname,hashlib.sha256((P/fname).read_bytes()).hexdigest()==digest)
entries=re.split(r'\\entry\{(E\d+)\}\{[^}]+\}',s.split(r'\section*{Definitions}')[1].split(r'\section*{Lineage}')[0])
uses={}
for name,body in [('Definitions',entries[0])]+list(zip(entries[1::2],entries[2::2])):
    for key in re.findall(r'\\cite\{([^}]+)\}',body):
        if name not in uses.setdefault(key,[]):uses[key].append(name)
check('Exactly 32 unique bibliography records',len(records)==len(uses)==len({r['deck_id'] for r in records})==32)
bib=re.findall(r'% deck \[(\d+)\]\s*\\bibitem\{([^}]+)\}\s*\\deckref\{(\d+)\}(.+?)(?=% deck \[|\\end\{thebibliography\})',s,re.S)
check('All bibliography records parsed',len(bib)==32)
for r,(n,key,link,body) in zip(records,bib):
    check('Lineage '+key,int(n)==int(link)==r['deck_id'] and key==r['key'] and int(n) in ids and uses[key]==r['used_in']==re.findall(r'\\hyperlink\{entry-([^}]+)\}',body))
print(json.dumps({'passed':len(checks),'failed':0,'checks':checks,'scope':'finite algebra, differential identity and source lineage; supplied hypotheses retained'},indent=2))
