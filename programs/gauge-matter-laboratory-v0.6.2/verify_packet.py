from pathlib import Path
import hashlib
base=Path(__file__).resolve().parent
manifest=(base/'SHA256SUMS').read_text().splitlines()
errors=[]
for row in manifest:
    if not row.strip(): continue
    digest, filename=row.split('  ',1)
    p=base/filename
    if not p.is_file():errors.append('missing '+filename);continue
    real=hashlib.sha256(p.read_bytes()).hexdigest()
    if real!=digest:errors.append('checksum '+filename)
if errors:
    print('FAIL:',errors)
    raise SystemExit(1)
print(f'PASS · SHA256: {len(manifest)} source and verification artifacts')
