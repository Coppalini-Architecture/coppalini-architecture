from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import subprocess
p=Path(__file__).resolve().parent
manifest=p/'SHA256SUMS'
entries=[]
for line in manifest.read_text().splitlines():
    if not line.strip(): continue
    digest,name=line.split('  ',1)
    target=p/name
    assert target.is_file(),f'missing {name}'
    assert sha256(target.read_bytes()).hexdigest()==digest,f'hash mismatch {name}'
    entries.append((name,digest))
with ZipFile(p/'ClearOnyx_CMMM_Contact_Locked_010aa.zip') as z:
    assert set(z.namelist())=={n for n,_ in entries},'ZIP member mismatch'
    for name,digest in entries:
        assert sha256(z.read(name)).hexdigest()==digest, f'ZIP hash mismatch {name}'
print(f'PASS: {len(entries)} source/artifact files, file/ZIP SHA256 exact')
