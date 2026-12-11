from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile,ZIP_DEFLATED
p=Path(__file__).resolve().parent
files=[
 'clear-onyx-cmmm-retinal-hemisphere-v0.6.7.html','clear_field_renderer.js','aperture_app.js',
 'cmmm_core_010w.js','aperture_core.js','pi_site_lattice.js','axial_projection.js','axial_renderer.js',
 'source_010v_receipt.json','template.html','build.py',
 'test_core.cjs','test_core_010y.cjs','test_core_010z.cjs','test_core_010aa.cjs',
 'test_core_010ab.cjs','test_core_010ac.cjs','test_core_010ad.cjs','test_browser_010ad.py',
 'generate_receipt_010ad.cjs','CMMM_010ad_example_receipt.json',
 'README.md','AUDIT.md','INTEGRATION.md',
 'retinal_desktop_receipt.json','retinal_mobile_receipt.json','initial_desktop.png','initial_mobile.png',
 'package_010ad.py','patch_interface.py'
]
assert all((p/x).is_file() for x in files)
manifest='\n'.join(f'{sha256((p/x).read_bytes()).hexdigest()}  {x}' for x in files)+'\n'
(p/'SHA256SUMS').write_text(manifest)
with ZipFile(p/'ClearOnyx_CMMM_Retinal_Hemisphere_010ad.zip','w',compression=ZIP_DEFLATED,compresslevel=8) as z:
 for x in files:z.write(p/x,arcname=x)
print('PASS 010ad',len(files),'source/receipt/image files; hashes and ZIP')
