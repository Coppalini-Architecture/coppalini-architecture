#!/usr/bin/env python3
"""Pinned, fail-closed compilation, complete theorem audit, optional fresh replay."""
import argparse, hashlib, json, os, re, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
p=argparse.ArgumentParser();p.add_argument('--lean-bin',required=True);p.add_argument('--mathlib-root',required=True);p.add_argument('--replay',action='store_true');a=p.parse_args()
lean=Path(a.lean_bin).resolve();mathlib=Path(a.mathlib_root).resolve();build=ROOT/'build/uft-chain';build.mkdir(parents=True,exist_ok=True)
receipt={'pass':False,'phase':'preflight'}
receipt_path=build/'COMPILATION_RECEIPT.json'
def save(): receipt_path.write_text(json.dumps(receipt,indent=2)+'\n')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def run(cmd,**kw):return subprocess.run(cmd,text=True,capture_output=True,timeout=900,**kw)
save()
try:
 version=subprocess.check_output([str(lean),'--version'],text=True).strip()
 if not version.startswith('Lean (version 4.33.0,'): raise ValueError('Wrong Lean version: '+version)
 manifest=json.loads((ROOT/'lake-manifest.json').read_text())
 expected=next(x['rev'] for x in manifest['packages'] if x['name']=='mathlib')
 actual=subprocess.check_output(['git','rev-parse','HEAD'],cwd=mathlib,text=True).strip()
 if actual!=expected: raise ValueError('Mathlib pin mismatch')
 env=os.environ.copy();env['PATH']=str(lean.parent)+os.pathsep+env.get('PATH','')
 lake_context=ROOT if mathlib==(ROOT/'.lake/packages/mathlib').resolve() else mathlib
 r=run([str(lean.parent/'lake'),'env','printenv','LEAN_PATH'],cwd=lake_context,env=env);r.check_returncode()
 env['LEAN_PATH']=str(build)+os.pathsep+r.stdout.strip()
 names=['Root','Yukawa','Minimum','Infinite','Xi','Record','Reader','Coframe','XiEmbedding','Manifest','Seams','HiggsWinding']
 mods=['proofs/ProjectiveReturn.lean','proofs/RootCarrier.lean']+[f'proofs/UFTChain/{n}.lean' for n in names]
 theorem_names=[]
 for name in mods[2:]:
  text=(ROOT/name).read_text();namespace=re.search(r'^namespace (\S+)',text,re.M).group(1)
  theorem_names += [namespace+'.'+n for n in re.findall(r'^theorem (\w+)',text,re.M)]
 audit=ROOT/'proofs/UFTChain/Audit.lean'
 audit.write_text('import proofs.UFTChain.Manifest\nimport proofs.UFTChain.Seams\nimport proofs.UFTChain.HiggsWinding\n\n-- Generated complete theorem-axiom inventory: 87 retained + 7 seam + 6 phase statements.\n'+''.join('#print axioms '+n+'\n' for n in theorem_names))
 if len(theorem_names)!=100 or len(set(theorem_names))!=100: raise ValueError('Expected 100 distinct named theorem statements')
 mods.append('proofs/UFTChain/Audit.lean')
 before={n:sha(ROOT/n) for n in mods}
 receipt.update(lean_version=version,mathlib_commit=actual,toolchain_sha256=sha(ROOT/'lean-toolchain'),manifest_sha256=sha(ROOT/'lake-manifest.json'),theorem_count=len(theorem_names),theorems=theorem_names,modules=[],phase='compilation',scope='100 named algebraic theorem statements: 87 retained, 7 seam and 6 phase. Full coframe converse, smooth/global completion, the classical analytic integral and physical instruments retain their separate proof scopes.')
 save()
 allowed={'propext','Classical.choice','Quot.sound'}
 for name in mods:
  src=ROOT/name;out=build/Path(name).with_suffix('.olean');out.parent.mkdir(parents=True,exist_ok=True)
  r=run([str(lean),'--root='+str(ROOT),'-o',str(out),str(src)],cwd=ROOT,env=env)
  log=r.stdout+r.stderr;logfile=build/(src.stem+'.log');logfile.write_text(log)
  bad=set()
  for ax in re.findall(r'depends on axioms: \[([^\]]*)\]',log): bad.update(set(x.strip() for x in ax.split(','))-allowed)
  ok=r.returncode==0 and not bad and 'sorryAx' not in log and 'Lean.ofReduceBool' not in log
  row={'source':name,'source_sha256':before[name],'exit_code':r.returncode,'pass':ok,'unexpected_axioms':sorted(bad),'log_sha256':sha(logfile)}
  if out.exists():row['olean_sha256']=sha(out)
  receipt['modules'].append(row);save();print(('PASS' if ok else 'FAIL')+': '+name,flush=True)
  if not ok: raise ValueError(log[:18000])
 auditlog=(build/'Audit.log').read_text()
 if len(re.findall(r"'[^']+' (?:does not depend on any axioms|depends on axioms:)",auditlog))!=len(theorem_names):raise ValueError('Incomplete theorem audit')
 receipt['phase']='replay' if a.replay else 'complete';save()
 if a.replay:
  cmd=[str(lean.parent/'leanchecker'),'--fresh','--verbose','proofs.UFTChain.Audit']
  r=run(cmd,cwd=ROOT,env=env);log=build/'KERNEL_REPLAY.log';log.write_text(r.stdout+r.stderr)
  receipt['kernel_replay']={'command':cmd,'exit_code':r.returncode,'log_sha256':sha(log),'checker_sha256':sha(lean.parent/'leanchecker'),'scope':'Fresh replay of the audit module and its transitive imported environment; unsafe/partial constants are skipped by the standard checker; axioms separately gated above.'}
  if r.returncode:raise ValueError((r.stdout+r.stderr)[:10000])
  print('PASS: fresh kernel replay',flush=True)
 for name in mods:
  if sha(ROOT/name)!=before[name]:raise ValueError('Source changed during check: '+name)
 receipt['pass']=True;receipt['phase']='complete';save()
 print(f"PASS: {len(theorem_names)} named theorem axiom reports",flush=True)
except Exception as e:
 receipt['error']=str(e);receipt['pass']=False;save();print(str(e),flush=True);sys.exit(1)
