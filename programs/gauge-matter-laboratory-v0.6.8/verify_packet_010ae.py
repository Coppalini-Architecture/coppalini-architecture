from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
p=Path(__file__).resolve().parent
manifest=(p/'SHA256SUMS').read_text().splitlines()
with ZipFile(p/'ClearOnyx_CMMM_Scalar_Pupil_010ae.zip') as z:
 assert set(z.namelist())=={line.split('  ',1)[1] for line in manifest}|{'SHA256SUMS'}
 assert z.read('SHA256SUMS')==(p/'SHA256SUMS').read_bytes()
 for line in manifest:
  digest,name=line.split('  ',1)
  assert sha256((p/name).read_bytes()).hexdigest()==digest,name
  assert sha256(z.read(name)).hexdigest()==digest,name
print('PASS 010ae SHA-256 manifest and exact ZIP member bytes:',len(manifest),'files')
