from pathlib import Path
import json
p=Path(__file__).resolve().parent
html=(p/'template.html').read_text()
src=json.loads((p/'source_010v_receipt.json').read_text())
# JSON in <script type=application/json>: escape closing tag and `<` only.
source_json=json.dumps(src,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
for token,text in [
 ('%%SOURCE_JSON%%',source_json),
 ('%%BASE_CORE%%',(p/'cmmm_core_010w.js').read_text()),
 ('%%APERTURE_CORE%%',(p/'aperture_core.js').read_text()),
 ('%%PI_SITE_LATTICE%%',(p/'pi_site_lattice.js').read_text()),
 ('%%AXIAL_PROJECTION%%',(p/'axial_projection.js').read_text()),
 ('%%AXIAL_RENDERER%%',(p/'axial_renderer.js').read_text()),
 ('%%CLEAR_FIELD_RENDERER%%',(p/'clear_field_renderer.js').read_text()),
 ('%%APERTURE_APP%%',(p/'aperture_app.js').read_text())
]:
 assert html.count(token)==1,token
 html=html.replace(token,text)
assert '%%' not in html
out=p/'clear-onyx-cmmm-retinal-hemisphere-v0.6.7.html'
out.write_text(html)
print(out, len(html.encode('utf8')))
