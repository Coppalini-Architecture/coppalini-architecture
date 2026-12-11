from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
p=Path(__file__).resolve().parent
lines=(p/'SHA256SUMS').read_text().splitlines()
entries=[]
for line in lines:
 digest,name=line.split('  ',1)
 assert (p/name).is_file(),name
 assert sha256((p/name).read_bytes()).hexdigest()==digest,name
 entries.append((name,digest))
with ZipFile(p/'ClearOnyx_CMMM_Depth_Iris_010ac.zip') as z:
 assert set(z.namelist())=={name for name,_ in entries}
 for name,digest in entries:
  assert sha256(z.read(name)).hexdigest()==digest,name
print('PASS 010ac ZIP, manifest and',len(entries),'exact source/receipt/image files')
