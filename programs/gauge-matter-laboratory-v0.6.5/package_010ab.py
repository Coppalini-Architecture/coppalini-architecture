from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile,ZIP_DEFLATED
p=Path(__file__).resolve().parent
names=[
 'clear-onyx-cmmm-coherent-screen-v0.6.5.html',
 'cmmm_core_010w.js','aperture_core.js','aperture_app.js','pi_site_lattice.js',
 'axial_projection.js','axial_renderer.js','clear_field_renderer.js',
 'template.html','build.py','source_010v_receipt.json',
 'test_core.cjs','test_core_010y.cjs','test_core_010z.cjs','test_core_010aa.cjs',
 'test_core_010ab.cjs','test_browser_010ab.py','generate_receipt_010ab.cjs',
 'CMMM_010ab_example_receipt.json',
 'coherent_screen_desktop_receipt.json','coherent_screen_mobile_receipt.json',
 'coherent_screen_desktop.png','coherent_screen_mobile.png',
 'README.md','AUDIT.md','INTEGRATION.md','package_010ab.py','verify_packet_010ab.py'
]
for name in names: assert (p/name).is_file(),name
(p/'SHA256SUMS').write_text(''.join(f'{sha256((p/n).read_bytes()).hexdigest()}  {n}\n' for n in names))
with ZipFile(p/'ClearOnyx_CMMM_Coherent_Screen_010ab.zip','w',ZIP_DEFLATED,compresslevel=8) as z:
 for n in names:z.write(p/n,arcname=n)
print('PACKED',len(names),'files; ZIP',(p/'ClearOnyx_CMMM_Coherent_Screen_010ab.zip').stat().st_size,'bytes')
