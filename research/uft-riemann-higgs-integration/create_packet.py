#!/usr/bin/env python3
from pathlib import Path
import hashlib,json,zipfile
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
old=ROOT/'research/uft-structural-seams'
files=[]
for folder in [old,HERE]:
 for p in folder.rglob('*'):
  if not p.is_file() or p.name=='PACKET_RECEIPT.json' and folder==HERE:continue
  if p.name.endswith('_WORKING.log') or p.name=='SHA256SUMS' and folder==HERE:continue
  if p.suffix in {'.py','.md','.json','.tex','.patch','.pdf','.log'} or p.name=='SHA256SUMS':files.append(p)
files += [ROOT/'proofs/UFTChain/Seams.lean',ROOT/'proofs/UFTChain/HiggsWinding.lean']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
manifest=HERE/'SHA256SUMS';manifest.write_text(''.join(sha(p)+'  '+p.relative_to(ROOT).as_posix()+'\n' for p in sorted(files)))
packet=ROOT/'RELEASES/UFT_v5_1_R8_Integrated_Working_Packet_2026-12-07.zip'
with zipfile.ZipFile(packet,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for p in sorted(files+[manifest]):
  info=zipfile.ZipInfo(p.relative_to(ROOT).as_posix(),date_time=(2026,12,7,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16;z.writestr(info,p.read_bytes())
receipt={'packet':packet.relative_to(ROOT).as_posix(),'sha256':sha(packet),'bytes':packet.stat().st_size,'entries':len(files)+1,'scope':'Integrated R8 working PDF, sources, exact patches, source ledger, inherited and new checkers, thirteen additive Lean statements across the seam and phase modules, and separately scoped receipts.'}
(HERE/'PACKET_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt))
