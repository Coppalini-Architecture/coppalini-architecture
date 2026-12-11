from pathlib import Path
from playwright.sync_api import sync_playwright
import json, html
root=Path(__file__).resolve().parent
source=(root/'clear-onyx-cmmm-depth-iris-v0.6.6.html').read_text()
with sync_playwright() as pw:
 browser=pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width,height,label in [(1440,940,'desktop'),(390,840,'mobile')]:
  page=browser.new_page(viewport={'width':width,'height':height},accept_downloads=True,reduced_motion='reduce')
  errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content(source,wait_until='load')
  page.wait_for_timeout(100)
  assert not errors,errors
  assert page.locator('#audit-state').inner_text().startswith('109/109')
  assert '0 / 34' in page.locator('#contact-count').inner_text()
  initial_g=page.locator('#scope-g').inner_text()
  initial_f=page.locator('#scope-f').inner_text()
  assert abs(float(initial_g)-float(initial_f.strip('+'))) < 1e-4
  snapshot=lambda: page.locator('#scope-canvas').evaluate('(canvas)=>canvas.toDataURL("image/png")')
  first=snapshot();page.wait_for_timeout(1100)
  assert first==snapshot(),'Held n=0 still animates visually'
  assert '0 / 34' in page.locator('#contact-count').inner_text()
  assert page.locator('#receipt-list').inner_text().startswith('No contact')
  page.locator('#step').click()
  assert '1 / 34' in page.locator('#contact-count').inner_text()
  moved=snapshot();assert moved!=first,'One contact failed to update RGB pixels'
  page.wait_for_timeout(700);assert snapshot()==moved,'Held n=1 animated without receipt'
  page.locator('#play').click();page.wait_for_timeout(645)
  active_n=int(page.locator('#contact-count').inner_text().split(' / ')[0]);assert active_n>=2
  page.locator('#play').click();held=snapshot();page.wait_for_timeout(700)
  assert held==snapshot(),'Paused run still moves pixels'
  page.locator('#source-input').fill('Meaning is the memory of return 🌈');page.locator('#inject').click()
  new_g=page.locator('#scope-g').inner_text();assert new_g!=initial_g,('Source changed but metric did not',initial_g,new_g)
  assert snapshot()!=held,'Source change did not alter spectrum'
  g=page.locator('#scope-g').inner_text();f=page.locator('#scope-f').inner_text()
  assert abs(float(g)-float(f.strip('+'))) < 1e-4
  page.locator('#outside').click()
  outside_g=page.locator('#scope-g').inner_text();outside_f=page.locator('#scope-f').inner_text()
  assert outside_g==g
  assert outside_f.startswith('−') and abs(float(outside_f.replace('−','-'))+float(f.strip('+')))<1e-4
  page.locator('#tuning-drawer summary').click();page.locator('#to28').click()
  assert page.locator('#contact-title').inner_text().endswith('Resolve')
  page.wait_for_timeout(110) # allow resize observer/paint to settle; no state advances
  at28=snapshot(); page.locator('#to34').click()
  assert page.locator('#contact-title').inner_text().endswith('Drift')
  page.wait_for_timeout(110)
  assert snapshot()!=at28, 'Δ contact must produce a distinct selected-band DISPLAY read'
  # Source state and 4D coframe read keep their return while attention changes.
  assert page.locator('#scope-g').inner_text()==g
  assert page.locator('#scope-f').inner_text()==outside_f
  assert page.locator('#lagrange').inner_text()=='1.000000000'
  with page.expect_download() as d: page.locator('#export').click()
  receipt_path=root/f'depth_iris_{label}_receipt.json';d.value.save_as(receipt_path)
  j=json.loads(receipt_path.read_text())
  assert j['visualProjection']['heldPhaseHasNoUnreceiptedAnimation'] is True
  assert j['visualProjection']['deltaAttention']['sourceBand']==6
  assert j['visualProjection']['deltaAttention']['readBand']==1
  assert j['visualProjection']['iris']['skippedPixels']>0
  assert abs(j['visualProjection']['sourcePhase']['projectorNorm']-1)<1e-9
  assert abs(j['puncture']['intertwinerResidual'])<1e-10
  assert len(j['visualProjection']['currentRead'])==28
  assert j['history'][-1]['word']=='Drift' or any(x.get('word')=='Drift' for x in j['history'])
  page.screenshot(path=str(root/f'depth_iris_{label}.png'),full_page=False)
  assert not errors,errors
  print(f'PASS {label}: held zero & pause deterministic; phase tick changed RGB; source→coframe; mirror; 28 return + six Δ selections; export',initial_g,'→',new_g)
  page.close()
 host=browser.new_page(viewport={'width':1000,'height':820},accept_downloads=True)
 host.set_content('<!doctype html><iframe id="study" sandbox="allow-scripts allow-downloads" style="width:980px;height:770px" srcdoc="'+html.escape(source,quote=True)+'"></iframe>',wait_until='load')
 frame=host.frame_locator('#study')
 assert frame.locator('#audit-state').inner_text().startswith('109/109')
 frame.locator('#step').click();assert frame.locator('#contact-title').inner_text().startswith('01')
 frame.locator('#tuning-drawer summary').click();frame.locator('#to34').click()
 with host.expect_download() as d:frame.locator('#export').click()
 assert d.value.suggested_filename=='CMMM_010ac_depth_iris_receipt.json'
 print('PASS sandboxed Gauge & Matter study embedding · 010ac')
 host.close();browser.close()
