from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
p=Path(__file__).resolve().parent
items=[line.split('  ',1) for line in (p/'SHA256SUMS').read_text().splitlines()]
with ZipFile(p/'ClearOnyx_CMMM_Retinal_Hemisphere_010ad.zip') as z:
 assert set(z.namelist())=={n for h,n in items}
 for h,n in items:
  expected=(p/n).read_bytes()
  assert sha256(expected).hexdigest()==h,n
  assert z.read(n)==expected,n
print('PASS 010ad',len(items),'file hashes and matching ZIP members')
