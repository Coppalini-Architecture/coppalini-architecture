#!/usr/bin/env python3
from pathlib import Path
import hashlib,json,zipfile
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
sources=[p for p in HERE.iterdir() if p.is_file() and p.suffix in {'.py','.md','.json','.tex','.patch','.pdf'} and p.name!='PACKET_RECEIPT.json']+[ROOT/'proofs/UFTChain/Seams.lean']+[HERE/'LEAN_AUDIT.log',HERE/'KERNEL_REPLAY.log']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
manifest=HERE/'SHA256SUMS';manifest.write_text(''.join(sha(p)+'  '+p.relative_to(ROOT).as_posix()+'\n' for p in sorted(sources)))
zip_path=ROOT/'RELEASES/UFT_Structural_Seams_2026-12-07_WORKING.zip';zip_path.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for p in sorted(sources+[manifest]):
  info=zipfile.ZipInfo(p.relative_to(ROOT).as_posix(),date_time=(2026,12,7,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16;z.writestr(info,p.read_bytes())
receipt={'sha256':sha(zip_path),'bytes':zip_path.stat().st_size,'entries':len(sources)+1,'scope':'Working candidate PDF/source, exact patch, seven additive Lean theorems, two separate verification records and reproduction scripts; apply atop published continuation commit 2089c96d4c253975c60f92f537ab0ed48077ab38.'}
(HERE/'PACKET_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt))
