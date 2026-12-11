from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
p=Path(__file__).resolve().parent
manifest={}
for line in (p/'SHA256SUMS').read_text().splitlines():
    h,n=line.split('  ',1); manifest[n]=h
for name,h in manifest.items():
    data=(p/name).read_bytes()
    assert sha256(data).hexdigest()==h, name
z=p/'ClearOnyx_CMMM_Clear_Field_010z.zip'
with ZipFile(z) as a:
    assert set(a.namelist())==set(manifest)|{'SHA256SUMS'}
    assert a.read('SHA256SUMS')==(p/'SHA256SUMS').read_bytes()
    for n,h in manifest.items():assert sha256(a.read(n)).hexdigest()==h,n
print(f'PASS · {len(manifest)} exact SHA256 files and ZIP contents')
