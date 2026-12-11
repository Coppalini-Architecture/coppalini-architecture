from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
p=Path(__file__).resolve().parent
entries=[]
for s in (p/'SHA256SUMS').read_text().splitlines():
 if not s.strip():continue
 digest,n=s.split('  ',1)
 assert (p/n).is_file(),n
 assert sha256((p/n).read_bytes()).hexdigest()==digest,n
 entries.append((n,digest))
with ZipFile(p/'ClearOnyx_CMMM_Coherent_Screen_010ab.zip') as z:
 assert set(z.namelist())==set(n for n,_ in entries)
 for n,d in entries:assert sha256(z.read(n)).hexdigest()==d, n
print('PASS 010ab:',len(entries),'source/display/receipt files; ZIP and SHA256 manifest exact')
