from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile,ZIP_DEFLATED
p=Path(__file__).resolve().parent
files=[
 'clear-onyx-cmmm-contact-locked-v0.6.4.html',
 'cmmm_core_010w.js','aperture_core.js','aperture_app.js','pi_site_lattice.js',
 'axial_projection.js','axial_renderer.js','clear_field_renderer.js',
 'template.html','build.py','source_010v_receipt.json',
 'test_core.cjs','test_core_010y.cjs','test_core_010z.cjs','test_core_010aa.cjs',
 'test_browser_010aa.py','generate_receipt.cjs','CMMM_010aa_example_receipt.json',
 'contact_locked_desktop_receipt.json','contact_locked_mobile_receipt.json',
 'contact_locked_desktop.png','contact_locked_mobile.png',
 'README.md','AUDIT.md','INTEGRATION.md','package.py','verify_packet.py'
]
(p/'SHA256SUMS').write_text(''.join(f'{sha256((p/n).read_bytes()).hexdigest()}  {n}\n' for n in files))
with ZipFile(p/'ClearOnyx_CMMM_Contact_Locked_010aa.zip','w',compression=ZIP_DEFLATED,compresslevel=8) as z:
    for n in files:z.write(p/n,arcname=n)
print('packaged',len(files),'files', (p/'ClearOnyx_CMMM_Contact_Locked_010aa.zip').stat().st_size,'bytes')
