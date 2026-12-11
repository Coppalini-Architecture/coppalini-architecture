from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile,ZIP_DEFLATED
p=Path(__file__).resolve().parent
names=[
 'README.md','AUDIT.md','INTEGRATION.md','clear-onyx-cmmm-clear-field-v0.6.3.html',
 'template.html','build.py','aperture_app.js','aperture_core.js','cmmm_core_010w.js',
 'pi_site_lattice.js','axial_projection.js','axial_renderer.js','clear_field_renderer.js',
 'source_010v_receipt.json','test_core.cjs','test_core_010y.cjs','test_core_010z.cjs',
 'test_browser_010z.py','verify_packet.py','package.py','clear_desktop.png','clear_mobile.png',
 'clear_desktop_receipt.json','clear_mobile_receipt.json'
]
for n in names: assert (p/n).is_file(),n
manifest=''.join(sha256((p/n).read_bytes()).hexdigest()+'  '+n+'\n' for n in names)
(p/'SHA256SUMS').write_text(manifest)
with ZipFile(p/'ClearOnyx_CMMM_Clear_Field_010z.zip','w',ZIP_DEFLATED,compresslevel=8) as z:
    for n in names+['SHA256SUMS']: z.write(p/n,arcname=n)
print('Packed',len(names),'files')
