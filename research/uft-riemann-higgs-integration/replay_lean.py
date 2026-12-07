#!/usr/bin/env python3
"""Compile and axiom-audit the additive seam lemmas against the pinned tranche."""
import argparse,hashlib,json,os,re,subprocess,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--lean-bin',required=True);p.add_argument('--mathlib-root',required=True);p.add_argument('--prior-build',default=str(ROOT/'build/uft-chain'));p.add_argument('--replay',action='store_true');a=p.parse_args()
lean=Path(a.lean_bin).resolve();mathlib=Path(a.mathlib_root).resolve();prior=Path(a.prior_build).resolve();out=ROOT/'build/uft-higgs-integration';out.mkdir(parents=True,exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
env=os.environ.copy();env['PATH']=str(lean.parent)+':'+env['PATH']
version=subprocess.check_output([str(lean),'--version'],text=True).strip();assert version.startswith('Lean (version 4.33.0,')
manifest=json.loads((ROOT/'lake-manifest.json').read_text());rev=next(x['rev'] for x in manifest['packages'] if x['name']=='mathlib');actual=subprocess.check_output(['git','rev-parse','HEAD'],cwd=mathlib,text=True).strip();assert rev==actual
context=ROOT if mathlib==(ROOT/'.lake/packages/mathlib').resolve() else mathlib
lp=subprocess.check_output([str(lean.parent/'lake'),'env','printenv','LEAN_PATH'],cwd=context,env=env,text=True).strip();env['LEAN_PATH']=str(out)+':'+str(prior)+':'+lp
if prior!=out:shutil.copytree(prior/'proofs',out/'proofs',dirs_exist_ok=True)
source=ROOT/'proofs/UFTChain/HiggsWinding.lean';names=re.findall(r'^theorem (\w+)',source.read_text(),re.M)
obj=out/'proofs/UFTChain/HiggsWinding.olean';obj.parent.mkdir(parents=True,exist_ok=True)
r=subprocess.run([str(lean),'--root='+str(ROOT),'-o',str(obj),str(source)],env=env,cwd=ROOT,text=True,capture_output=True,timeout=180);log=HERE/'LEAN_AUDIT.log';log.write_text(r.stdout+r.stderr)
assert r.returncode==0,r.stdout+r.stderr
reports=re.findall(r"'([^']+)' (?:does not depend on any axioms|depends on axioms:)",r.stdout);assert set(reports)=={'UFTChain.HiggsWinding.'+n for n in names}
for ax in re.findall(r'depends on axioms: \[([^\]]*)\]',r.stdout):assert set(x.strip() for x in ax.split(','))<= {'propext','Classical.choice','Quot.sound'}
assert 'sorryAx' not in r.stdout and 'Lean.ofReduceBool' not in r.stdout
receipt={'pass':True,'theorem_count':len(names),'theorems':names,'lean_version':version,'mathlib_commit':actual,'source_sha256':sha(source),'audit_log_sha256':sha(log),'olean_sha256':sha(obj),'scope':'Six finite realified charged-Higgs phase and weighted-read lemmas. The Riemann integral identity and physical calibration have separate scopes.'}
if a.replay:
 rr=subprocess.run([str(lean.parent/'leanchecker'),'--fresh','--verbose','proofs.UFTChain.HiggsWinding'],env=env,cwd=ROOT,text=True,capture_output=True,timeout=900);klog=HERE/'KERNEL_REPLAY.log';klog.write_text(rr.stdout+rr.stderr);receipt['kernel_replay']={'pass':rr.returncode==0,'log_sha256':sha(klog)};assert rr.returncode==0,rr.stdout+rr.stderr
(HERE/'LEAN_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n');print(f"HIGGS-PHASE-LEAN01: {len(names)} theorems compiled; all axiom reports accepted"+('; fresh replay PASS' if a.replay else ''))
