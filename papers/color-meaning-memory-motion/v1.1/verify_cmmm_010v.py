#!/usr/bin/env python3
"""Independent small conformance read of CMMM SmoothCompletion 010v."""
import json, subprocess, tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parent
SRC=ROOT/'CMMM_SmoothCompletion_010v.cpp'
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'010v'
    cp=subprocess.run(['g++','-std=c++20','-O2','-Wall','-Wextra','-Wpedantic','-Werror',str(SRC),'-o',str(exe)],capture_output=True,text=True)
    assert cp.returncode==0,cp.stderr
    stat=subprocess.run([str(exe),'--self-test'],capture_output=True,text=True,check=True)
    assert '010v: PASS' in stat.stdout
    raw=subprocess.check_output([str(exe),'--json'],text=True)
    d=json.loads(raw)
assert d['module']=='CMMM.SmoothCompletion.010v'
assert d['closure']=='28+6Delta=Phi^2'
assert d['closedAt']==34
assert len(d['contacts'])==34
assert [v['n'] for v in d['contacts']]==list(range(1,35))
assert [d['contacts'][i-1]['word'] for i in (23,24,34)]==['Jump','Glue','Drift']
assert len(d['sevenBands'])==7
assert [b['score'] for b in d['sevenBands']]==[0,1,2,3,-3,-2,-1]
for b in d['sevenBands']:
    ell=b['ell']; assert d['sevenBands'][(-ell)%7]['score']==-b['score']
# Independent check of the seven disjoint K8 matchings.
edges=[]
for ell in range(7):
    this=[tuple(sorted([7,ell]))]+[tuple(sorted(((ell+j)%7,(ell-j)%7))) for j in (1,2,3)]
    assert len(this)==4 and len(set(v for e in this for v in e))==8
    edges.extend(this)
assert len(edges)==28 and len(set(edges))==28
assert set(edges)=={(a,b) for a in range(8) for b in range(a+1,8)}
assert d['wheel28Verified'] is True
assert d['classicalPremisesCarried']==7 and d['classicalBracketsCarried']==6
print('CMMM 010v: PASS — strict C++20 compile, 34 receipts, 28 edges, 7 bands, signed mirror, separate classical source contracts.')
