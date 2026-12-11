from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile, ZIP_DEFLATED
p=Path(__file__).resolve().parent
files=[
 'clear-onyx-cmmm-depth-iris-v0.6.6.html',
 'clear_field_renderer.js','aperture_app.js','cmmm_core_010w.js',
 'aperture_core.js','pi_site_lattice.js','axial_projection.js','axial_renderer.js',
 'source_010v_receipt.json','template.html','build.py',
 'test_core.cjs','test_core_010y.cjs','test_core_010z.cjs',
 'test_core_010aa.cjs','test_core_010ab.cjs','test_core_010ac.cjs',
 'test_browser_010ac.py','generate_receipt_010ac.cjs','CMMM_010ac_example_receipt.json',
 'README.md','AUDIT.md','INTEGRATION.md',
 'depth_iris_desktop_receipt.json','depth_iris_mobile_receipt.json',
 'depth_iris_desktop.png','depth_iris_mobile.png'
]
for f in files:assert (p/f).is_file(),f
sha_lines=[f'{sha256((p/f).read_bytes()).hexdigest()}  {f}' for f in files]
(p/'SHA256SUMS').write_text('\n'.join(sha_lines)+'\n')
with ZipFile(p/'ClearOnyx_CMMM_Depth_Iris_010ac.zip','w',compression=ZIP_DEFLATED,compresslevel=8) as z:
 for f in files:z.write(p/f,arcname=f)
print('PASS generated',len(files),'SHA files + ZIP')
