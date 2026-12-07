#!/usr/bin/env python3
"""Negative controls: each altered theorem must be rejected by Lean."""
import argparse, concurrent.futures, hashlib, json, os, subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
p=argparse.ArgumentParser();p.add_argument('--lean-bin',required=True);p.add_argument('--mathlib-root',required=True);a=p.parse_args()
lean=Path(a.lean_bin).resolve();env=os.environ.copy();env['PATH']=str(lean.parent)+os.pathsep+env.get('PATH','')
mathlib=Path(a.mathlib_root).resolve();lake_context=ROOT if mathlib==(ROOT/'.lake/packages/mathlib').resolve() else mathlib
base=subprocess.check_output([str(lean.parent/'lake'),'env','printenv','LEAN_PATH'],cwd=lake_context,env=env,text=True).strip();env['LEAN_PATH']=str(ROOT/'build/uft-chain')+os.pathsep+base
out=ROOT/'build/uft-chain/controls';out.mkdir(parents=True,exist_ok=True)
cases={
 'wrong_incidence':'example : UFTChain.Yukawa.incidence = UFTChain.ident := by decide +kernel',
 'wrong_metric_scale':'example : UFTChain.mul UFTChain.G UFTChain.G = UFTChain.scale 4 UFTChain.ident := by decide +kernel',
 'stronger_minimum':'example : UFTChain.size UFTChain.Q = 6 := by decide +kernel',
 'lost_trace_sign':'example : UFTChain.centeredOf (UFTChain.neg UFTChain.Q) = UFTChain.sub (UFTChain.scale 2 (UFTChain.neg UFTChain.Q)) UFTChain.ident := by decide +kernel',
 'wrong_xi_eigenvalue':'example : UFTChain.Xi.act UFTChain.Xi.xi (UFTChain.Xi.vec 1 0 0 1) 0 = 5 := by decide +kernel',
 'erased_occurrence':'example : UFTChain.Record.appendEvent ([] : List (Nat × Nat)) 3 = [] := by decide +kernel',
 'erased_coherence':'example : (UFTChain.Reader.projector 0 (3/5) (2/5)).lrImag = (UFTChain.Reader.projector 0 (3/5) (-2/5)).lrImag := by norm_num [UFTChain.Reader.projector]',
 'wrong_embedding':'example : UFTChain.XiEmbedding.embedding.transpose * UFTChain.XiEmbedding.tensor * UFTChain.XiEmbedding.embedding = 2 • UFTChain.XiEmbedding.rootMetric := by rw [UFTChain.XiEmbedding.embedding_gram]; norm_num [UFTChain.XiEmbedding.rootMetric]'
}
def check(item):
 name,claim=item;src=out/(name+'.lean');src.write_text('import proofs.UFTChain.Manifest\n'+claim+'\n')
 r=subprocess.run([str(lean),'--root='+str(ROOT),str(src)],cwd=ROOT,env=env,text=True,capture_output=True,timeout=180)
 log=r.stdout+r.stderr;(out/(name+'.log')).write_text(log)
 # A missing import or infrastructure error is not a successfully rejected mutation.
 rejected=r.returncode!=0 and ('error:' in log or 'error(' in log) and 'object file' not in log and 'unknown module' not in log
 return {'name':name,'rejected':rejected,'exit_code':r.returncode,'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'log_sha256':hashlib.sha256(log.encode()).hexdigest()}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:results=list(pool.map(check,cases.items()))
receipt={'pass':all(x['rejected'] for x in results),'attempted':len(results),'rejected':sum(x['rejected'] for x in results),'controls':results}
(ROOT/'build/uft-chain/MUTATION_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:v for k,v in receipt.items() if k!='controls'}));raise SystemExit(0 if receipt['pass'] else 1)
