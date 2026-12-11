from pathlib import Path
p=Path(__file__).resolve().parent
html=p/'template.html';s=html.read_text()
old='<div class="control source"><label for="source-input">Signal · source to pixels</label><input id="source-input" type="text" maxlength="160" value="π" autocomplete="off" spellcheck="false" aria-describedby="source-status"><small id="source-status">UTF-8 enters the eight-coordinate source reader.</small></div>'
new='''<div class="control source"><label for="source-input">Source · canonical phase-map seed</label>
  <select id="source-input" aria-describedby="source-status" aria-label="Canonical phase-map source seed">
   <option value="π" selected>π · Central Silence</option>
   <option value="Phi^2 = Phi + 1">Φ · Golden eigenline</option>
   <option value="Q=[[1,1],[1,0]]">Q · Fibonacci advance</option>
   <option value="Z/4 (+) Z/137 = Z/548">548 · Phase-iris wheel</option>
   <option value="su(2) -> su(3) color lift">SU(3) · Color-lift source cue</option>
   <option value="Color Meaning Memory Motion">m ∧ q · 28-edge wedge</option>
  </select><small id="source-status">Six declared UTF-8 seed packets · mathematical operators retain their separate source contracts.</small></div>'''
assert s.count(old)==1;s=s.replace(old,new)
s=s.replace('Clear Onyx · CMMM Depth Iris Aperture · 010ac','Clear Onyx · CMMM Retinal Hemisphere · 010ad')
s=s.replace('CLEAR ONYX · GAUGE &amp; MATTER LABORATORY · CMMM 010ac','CLEAR ONYX · GAUGE &amp; MATTER LABORATORY · CMMM 010ad')
s=s.replace('Contact-Locked <em>Signal Field</em>','Retinal <em>Signal Sphere</em>')
s=s.replace('<div class="instrumenthead"><h2>π ⇄ Π · Clear Field</h2>','<div class="instrumenthead"><h2>π ⇄ Π · S² Retinal Hemisphere</h2>')
s=s.replace('Color Meaning Memory Motion signal-frame aperture: exact 28-pair projector weights','Color Meaning Memory Motion retinal hemisphere signal-frame aperture: exact 28-pair projector weights')
s=s.replace('Source-coded RGB light changes on admitted contact ticks. U(θ) turns once across 28 positions; the six Δ contacts retain that phase. Π=I₄ carries a source-prepared, explicitly mapped transverse sample. Twenty-eight signed π-site differences remain recoverable.',
'''The 28 signed K₈ relations are projected between eight addressed vertices on a retinal S² hemisphere. The selected source and U(θ) contact clock set its RGB interference; Π=I₄ retains the independently verified metric and two-form reads. Six Δ contacts select the returned spectral bands.''')
s=s.replace('Twenty-eight pi-site projector weights produce the displayed colors through an unoccluded axial iris; metric and two-form retain separate fixed-coframe reads.',
'''Twenty-eight signed K8 edges connect eight addressed points on a spherical retinal hemisphere, with source-weighted RGB. The metric and two-form keep their separate coframe read.''')
s=s.replace('Camera depth and lens scale are display projections, separate from the Lorentzian metric.',
'''The spherical embedding and lens scale are a declared orthographic display chart, separate from the Lorentzian metric and from physical SU(3) field transport.''')
s=s.replace('Clear Onyx contact-locked signal field 010ac','Clear Onyx retinal hemisphere 010ad')
s += '' if '/* 010ad */' in s else ''
# Style selection consistently with prior input.
s=s.replace('.control input[type=text]{padding:9px 11px;min-height:37px;width:100%}',
'.control input[type=text],.control.source select{padding:9px 11px;min-height:37px;width:100%;color:var(--ink);background:#10232b}')
html.write_text(s)
app=p/'aperture_app.js';v=app.read_text()
assert v.count("$('source-input').addEventListener('keydown'")==1
v=v.replace("$('source-input').addEventListener('keydown',e=>{if(e.key==='Enter'){$('inject').click();}});",
"$('source-input').addEventListener('change',()=>{$('inject').click();});")
v=v.replace('⊥ CLEAR RGB IRIS / EYE AXIS','S² RETINAL HEMISPHERE / PUPIL READ')
v=v.replace("base.schema='cmmm.clear-onyx.depth-iris.010ac.v1';","base.schema='cmmm.clear-onyx.retinal-sphere.010ad.v1';")
v=v.replace("base.visualProjection={mode:projectionMode,lensScale,piSiteCarrier:'Z7×Z4 / K8 28 edges',",
"base.visualProjection={mode:projectionMode,lensScale,piSiteCarrier:'P1(F7) addresses / K8 28 edges',")
v=v.replace("camera:'first-person RGB field camera · 28 site interpolation',",
"camera:'S² upper hemisphere orthographic read · eight declared vertices and 28 geodesic edges',")
v=v.replace("iris:{mask:'r ≤ 1.04 (display chart)',activePixels:prevProjection?.activePixels??null,",
"iris:{mask:'u²+v² ≤ 1 (orthographic S² domain)',activePixels:prevProjection?.activePixels??null,")
v=v.replace("  deltaAttention:prevProjection?.selectedDelta??null,",
"  deltaAttention:prevProjection?.selectedDelta??null,\n  spherical:prevProjection?.spherical??null,\n  sourceSeed:{reader:'declared UTF-8 source packet',label:$('source-input').selectedOptions[0]?.textContent??null},")
v=v.replace("link.download='CMMM_010ac_depth_iris_receipt.json'", "link.download='CMMM_010ad_retinal_sphere_receipt.json'")
app.write_text(v)
b=p/'build.py';bs=b.read_text().replace('clear-onyx-cmmm-depth-iris-v0.6.6.html','clear-onyx-cmmm-retinal-hemisphere-v0.6.7.html');b.write_text(bs)
print('Patched interface; build now')
