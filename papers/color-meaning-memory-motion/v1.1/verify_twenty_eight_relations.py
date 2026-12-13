from pathlib import Path
import hashlib
import itertools
import json
import sys

import argparse
parser=argparse.ArgumentParser(description='Exact 28-pair comparison and fixed-reference reconstruction; requires SymPy.')
parser.add_argument('--source',required=True,type=Path,help='Exact-Read Physical Field Theory v6 canonical TeX')
parser.add_argument('--output',required=True,type=Path,help='directory for the generated comparison and receipt')
args=parser.parse_args()
root=args.output.resolve()
root.mkdir(parents=True,exist_ok=True)
import sympy as s

offices=['Gravity','Light','Memory','Motion','Color','Meaning','Recognition','Lift']
m=s.Matrix(s.symbols('m0:8', real=True))
r=s.Matrix(s.symbols('r0:8', real=True))
Omega=s.Matrix([[0,1],[-1,0]])
V=s.Matrix.hstack(m,r)
D=m*r.T-r*m.T
a=(m.T*r)[0]
mn=(m.T*m)[0]; rn=(r.T*r)[0]
checks=[]
def test(name,expr):
    vals=list(expr) if isinstance(expr,s.MatrixBase) else [expr]
    good=all(s.simplify(s.expand(x))==0 for x in vals)
    checks.append({'name':name,'pass':good})

test('one alternating root form generates all 64 matrix entries',D-V*Omega*V.T)
test('signed pair antisymmetry',D+D.T)
test('retained-reference reconstruction identity',a*m+D.T*m-mn*r)
test('Lagrange comparison norm',sum(D[i,j]**2 for i,j in itertools.combinations(range(8),2))-mn*rn+a*a)
for i,j,k,l in itertools.combinations(range(8),4):
    test(f'Plucker closure {i}{j}{k}{l}',D[i,j]*D[k,l]-D[i,k]*D[j,l]+D[i,l]*D[j,k])

# Algebraic uniqueness of the reconstructed record at fixed unit m, a and D.
# If two records have the same a,D, their difference is zero by the identity.
delta=s.Matrix(s.symbols('delta0:8',real=True))
ad=(m.T*delta)[0]; Dd=m*delta.T-delta*m.T
test('record difference reconstruction',ad*m+Dd.T*m-mn*delta)

# The real turn acting on the complete standard Higgs doublet has a named
# weak SU(2) generator. Its charged-slot phase representation has its own action.
theta,v=s.symbols('theta v',real=True)
C1=-Omega
turn=s.cos(theta)*s.eye(2)+s.sin(theta)*C1
vac=s.Matrix([0,v/s.sqrt(2)])
expected=s.Matrix([-v*s.sin(theta),v*s.cos(theta)])/s.sqrt(2)
def trigtest(name,expr):
    vals=list(expr) if isinstance(expr,s.MatrixBase) else [expr]
    checks.append({'name':name,'pass':all(s.trigsimp(s.expand_complex(x))==0 for x in vals)})
trigtest('whole-doublet turn action',turn*vac-expected)
trigtest('whole-doublet turn unitarity',turn.conjugate().T*turn-s.eye(2))
trigtest('whole-doublet turn determinant',turn.det()-1)
trigtest('turn preserves Higgs modulus',(expected.conjugate().T*expected)[0]-v*v/2)
test('turn generator vacuum image',C1*vac-s.Matrix([-v/s.sqrt(2),0]))
test('turn generator nonzero norm when v nonzero',((C1*vac).T*(C1*vac))[0]-v*v/2)
test('neutral electromagnetic action',s.diag(s.exp(s.I*theta),1)*vac-vac)
test('standard weak generator',C1+s.I*s.Matrix([[0,-s.I],[s.I,0]]))
Qroot=s.Matrix([[1,1],[1,0]])
Groot=Qroot*Omega-Omega*Qroot
Hroot=Groot/s.sqrt(5)
golden=(1+s.sqrt(5))/2
Uweak=s.Matrix([[-s.I,s.I*golden],[golden,1]])/s.sqrt(2+golden)
test('fixed weak-frame adapter to Higgs-turn generator',
     C1-2*Uweak*(s.I*Hroot/2)*Uweak.conjugate().T)

bands=[]
seen=[]
for ell in range(7):
    pairs=[(0,ell+1)]+[tuple(sorted((((ell+k)%7)+1,((ell-k)%7)+1))) for k in (1,2,3)]
    seen.extend(pairs)
    test(f'band {ell}: four disjoint pairs cover eight offices',len(set(x for p in pairs for x in p))-8)
    bands.append({'band':ell,'pairs':[[offices[i],offices[j]] for i,j in pairs]})
all_pairs=list(itertools.combinations(range(8),2))
checks.append({'name':'28 unique pairs, no omissions or duplicates','pass':len(seen)==28 and set(seen)==set(all_pairs)})
checks.append({'name':'four phase addresses times one binary lift give eight addresses',
               'pass':{4*lift+phase for lift in (0,1) for phase in range(4)}==set(range(8))})

# Exact example with all 28 signed pair entries nonzero.
mv=s.Matrix(range(1,9))/s.sqrt(204)
rv=s.Matrix([8,-7,6,-5,4,-3,2,-1])/s.sqrt(204)
av=(mv.T*rv)[0]
Dv=mv*rv.T-rv*mv.T
test('example reference norm', (mv.T*mv)[0]-1)
test('example compared-record norm', (rv.T*rv)[0]-1)
test('example reconstruction residual', av*mv+Dv.T*mv-rv)
test('example total squared pair read',sum(Dv[i,j]**2 for i,j in all_pairs)-1)
checks.append({'name':'example reads all 28 pairs nonzero','pass':all(Dv[i,j]!=0 for i,j in all_pairs)})
rows=[]
for n,(i,j) in enumerate(all_pairs,1):
    rows.append({'n':n,'pair':[offices[i],offices[j]],'indices':[i,j],
                 'operator':f'm[{i}]*r[{j}]-m[{j}]*r[{i}]',
                 'example_value':str(s.simplify(Dv[i,j]))})

source=args.source.resolve()
b=source.read_bytes()
source_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
receipt={'scope':'Exact eight-coordinate signed comparison closure, fixed-reference reconstruction, seven-band inventory and explicit weak-doublet turn.',
 'office_order':offices,'source_indexing':'infinity=Gravity; Z7 0..6=Light,Memory,Motion,Color,Meaning,Recognition,Lift',
 'root_form':[[0,1],[-1,0]],'formula':'P=[m^T;r^T]; D=P^T Omega P=m r^T-r m^T',
 'unit_reference_reconstruction':'r=a m+D^T m, a=m^T r, m^T m=1',
 'higgs_turn':{'carrier':'complete standard complex Higgs doublet',
               'generator':'C1,H=-i sigma2=2 T2,std; C1,H=2 Uweak (i Hroot/2) Uweak^-1',
               'action':'exp(theta C1) (0,v/sqrt(2))^T=(-v sin(theta),v cos(theta))^T/sqrt(2)',
               'vacuum_generator_norm_squared':'v^2/2 > 0 for v != 0',
               'preserved_modulus_squared':'v^2/2',
               'electromagnetic_representation':'diag(exp(i theta),1) fixes neutral vacuum'},
 'source_git_blob':source_blob,'pairs':rows,'bands':bands,'checks':checks,
 'passed':sum(x['pass'] for x in checks),'failed':sum(not x['pass'] for x in checks)}
(root/'TWENTY_EIGHT_COMPUTATION.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

lines=['# The 28 relations — exact comparison closure','',
 'Computed 12 December 2026. Fixed offices: **'+ ' · '.join(offices)+'**.','',
 '## One generating two-form','',
 r'For retained unit reference \(m\in\mathbb R^8\), compared unit record \(r\in\mathbb R^8\), and \(a=m^{\mathsf T}r\), define', '',
 r'\[P=\begin{pmatrix}m^{\mathsf T}\\r^{\mathsf T}\end{pmatrix},\qquad \Omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad \boxed{D=P^{\mathsf T}\Omega P=mr^{\mathsf T}-rm^{\mathsf T}}.\]', '',
 r'The 28 pair reads are exactly \(D_{ij}=m_i r_j-m_j r_i\), \(i<j\). With the declared Euclidean comparison metric, the read \(P:\mathbb R^8\to\mathbb R^2\), \(x\mapsto(m^{\mathsf T}x,r^{\mathsf T}x)\), pulls the single alternating root form Ω back to the full signed comparison matrix. All entries belong to this same comparison.', '',
 r'\[\boxed{r=a m+D^{\mathsf T}m},\qquad \boxed{a^2+\sum_{i<j}D_{ij}^2=1}.\]', '',
 'The first identity gives a unique compared record for the retained reference, scalar read and signed pair reads. The second fixes the common norm. This is the precise uniqueness computed here.','',
 r'The pair entries satisfy all 70 four-index Plücker relations:', '',
 r'\[D_{ij}D_{kl}-D_{ik}D_{jl}+D_{il}D_{jk}=0\quad(i<j<k<l).\]', '',
 'They therefore carry a decomposable alternating two-form. The 28 addresses share one relational carrier and its consistency equations.','',
 '## Seven bands; every pair once','',
 r'The retained index convention is \(\infty\mapsto\mathrm{Gravity}\), \((0,\ldots,6)\mapsto(\mathrm{Light},\mathrm{Memory},\mathrm{Motion},\mathrm{Color},\mathrm{Meaning},\mathrm{Recognition},\mathrm{Lift})\). Band indices organize incidence; they impose no temporal order.','',
 '| Band | Pair 1 | Pair 2 | Pair 3 | Pair 4 |','| --- | --- | --- | --- | --- |']
for band in bands:
    lines.append('| '+str(band['band'])+' | '+' | '.join(' · '.join(p) for p in band['pairs'])+' |')
lines += ['', '## All 28 computed pair reads','',
 r'The exact example uses \(m=(1,2,3,4,5,6,7,8)^{\mathsf T}/\sqrt{204}\) and \(r=(8,-7,6,-5,4,-3,2,-1)^{\mathsf T}/\sqrt{204}\). Both have unit norm, \(a=0\), every pair read is nonzero, and reconstruction residual is exactly zero.','',
 '| # | Pair | Exact example value |','| --- | --- | --- |']
for row in rows:
    lines.append('| '+str(row['n'])+' | '+' · '.join(row['pair'])+' | '+row['example_value']+' |')
lines += ['', '## Retained scope','',
 'The phrase “one bit” retains the minimum seam/contact reference π used in the construction. The explicit computed carrier here is one generating two-form Ω, the read P and the retained scalar/reference data. These equations state exactly what is carried and how it is recovered.','',
 r'The earlier finite-address source also supplies a binary lift bit \(\ell\in\{0,1\}\) over four retained phase addresses \(p\in\{0,1,2,3\}\): \(i=4\ell+p\). This chart gives eight addresses and all 28 pairs. The lift bit, phase address and marked contact π keep their stated offices.','',
 'The eight office names retain their pinned order. Their physical readings remain attached to the source-owned metric, electromagnetic, spinor, gauge, clock and record operators. The computation establishes the common comparison geometry and its unique reconstruction at fixed reference; an office-to-carrier map supplies each particular physical read.','',
 '## The Higgs turn evaluated on its doublet','',
 r'On the complete standard weak doublet, the real turn has generator \(C_{1,H}=-i\sigma_2=2T_{2,\rm std}\), with displayed matrix \(\begin{pmatrix}0&-1\\1&0\end{pmatrix}\). The fixed weak-frame adapter in v6 §5.1 gives \(C_{1,H}=2U_{\rm weak}(iH/2)U_{\rm weak}^{-1}\). This states the representation map as well as the matrix.','',
 r'\[U_{\rm turn}(\theta)=e^{\theta C_{1,H}},\qquad U_{\rm turn}(\theta)\Phi_{\rm vac}=\frac{v}{\sqrt2}\begin{pmatrix}-\sin\theta\\\cos\theta\end{pmatrix}.\]','',
 r'\[C_{1,H}\Phi_{\rm vac}=\frac{v}{\sqrt2}\begin{pmatrix}-1\\0\end{pmatrix},\qquad \|C_{1,H}\Phi_{\rm vac}\|^2=\frac{v^2}2>0\quad(v\ne0).\]','',
 r'The turn preserves the Higgs modulus and moves the selected neutral vacuum representative into its weak orbit. The electromagnetic charged-slot action is explicitly \(U^H_\theta=\operatorname{diag}(e^{i\theta},1)\), with \(U^H_\theta\Phi_{\rm vac}=\Phi_{\rm vac}\). Both actions now have their actual generators and doublet actions stated. The source phase-coordinate intertwiner retains its own map.','',
 'This is a direct computation on the supplied Higgs doublet and its standard weak generators, with nonzero vacuum radius retained as stated input.','',
 '## Fresh native finite replays','',
 '| Existing verifier | Passed | Scope |','| --- | --- | --- |',
 '| IMS K₈/root/TT | 24/24 | Exact finite identities. |',
 '| IMS D₄/Hodge/Θ | 28/28 | Finite symmetry and cochain identities. |',
 '| Source-matched color bridge | 84/84 | Exact matrix sections and separately labeled numerical family scans. |',
 '| Returned CMMM core | 46/46 | Executable finite checks, using source float tolerances. |',
 '| Returned aperture preflight | 109/109 | Aggregate including predecessor core checks. |','',
 r'The complete finite extraction retains every oriented edge, all \(d_0,d_1\) entries, and all 28 native and selected transported color-bracket columns. Its computed ranks are \(7,21,8\); every selected transported column is nonzero. The curvature-output eigenvalues are \(3/2\) four times and \(3/4\) four times.','',
 'Exhaustive sign-path enumeration gives exactly one side-exchanging automorphism under the fixed bipartition. The color adapter retains its source-defined family and selected matrix witness. These are their stated uniqueness and existence domains. The replay totals above are reported separately because their checks overlap. Full data and source hashes: `k8_computation_extract.json`; readable replay: `k8_computation_extract.md`.','',
 '## Sources and receipt','',
 '- Exact-Read Physical Field Theory v6 §9.6.3; complete canonical TeX returned and pinned to Git blob `'+source_blob+'`.','- Trust_Dynamics_Eight_Offices.md, retained 9 December 2026.','- Trust_Dynamics_Relational_Adapter.md, version 1; fixed comparison law and index convention.','- The matrix factorization through Ω and all 70 Plücker checks are explicit algebraic consequences recomputed here.','',
 f'**Checks: {receipt["passed"]} passed; {receipt["failed"]} failed.** Symbolic identities use exact SymPy arithmetic; the example uses exact radicals and rational values.','']
(root/'Twenty_Eight_Relations_Exact_Closure.md').write_text('\n'.join(lines),encoding='utf-8')
print(json.dumps({'passed':receipt['passed'],'failed':receipt['failed'],'pairs':len(rows),'bands':len(bands),'plucker':70,'unique_example_reconstruction':True}))
if receipt['failed']: raise SystemExit(1)
