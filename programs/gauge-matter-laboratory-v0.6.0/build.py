import json
from pathlib import Path
root=Path(__file__).resolve().parent
html=(root/'template.html').read_text()
core=(root/'cmmm_core.js').read_text()
app=(root/'cmmm_app.js').read_text()
source=json.dumps(json.loads((root/'source_010v_receipt.json').read_text()),ensure_ascii=False,separators=(',',':'))
for a,b in [('%%SOURCE_JSON%%',source.replace('<','\\u003c')),('%%CORE_JS%%',core),('%%APP_JS%%',app)]:
 assert html.count(a)==1,(a,html.count(a)); html=html.replace(a,b)
assert html.count('</script>')==3
out=root/'clear-onyx-cmmm-smoothcompletion-v0.6.0.html'
out.write_text(html)
print(out, 'bytes=',out.stat().st_size)