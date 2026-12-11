from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile,ZIP_DEFLATED
p=Path(__file__).resolve().parent
files=[
 'clear-onyx-cmmm-scalar-pupil-v0.6.8.html','clear_field_renderer.js','aperture_app.js',
 'cmmm_core_010w.js','aperture_core.js','pi_site_lattice.js','axial_projection.js','axial_renderer.js',
 'source_010v_receipt.json','template.html','build.py',
 'test_core.cjs','test_core_010y.cjs','test_core_010z.cjs','test_core_010aa.cjs',
 'test_core_010ab.cjs','test_core_010ac.cjs','test_core_010ad.cjs','test_core_010ae.cjs',
 'test_browser_010ae.py','generate_receipt_010ae.cjs','CMMM_010ae_example_receipt.json',
 'README.md','AUDIT.md','INTEGRATION.md','scalar_desktop_receipt.json',
 'scalar_mobile_receipt.json','scalar_initial_desktop.png','scalar_initial_mobile.png',
 'scalar_desktop.png','scalar_mobile.png', 'package_010ae.py','verify_packet_010ae.py'
]
assert all((p/f).is_file() for f in files),[f for f in files if not (p/f).exists()]
manifest=''.join(f'{sha256((p/f).read_bytes()).hexdigest()}  {f}\n' for f in files)
(p/'SHA256SUMS').write_text(manifest)
with ZipFile(p/'ClearOnyx_CMMM_Scalar_Pupil_010ae.zip','w',compression=ZIP_DEFLATED,compresslevel=8) as z:
 for f in files:z.write(p/f,arcname=f)
 z.write(p/'SHA256SUMS',arcname='SHA256SUMS')
print('PASS 010ae packet',len(files),'members + manifest; total archive bytes', (p/'ClearOnyx_CMMM_Scalar_Pupil_010ae.zip').stat().st_size)
