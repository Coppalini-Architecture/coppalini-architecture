from pathlib import Path
from playwright.sync_api import sync_playwright
import json, html
p=Path(__file__).resolve().parent
page_html=(p/'clear-onyx-cmmm-axial-puncture-v0.6.2.html').read_text()
with sync_playwright() as pw:
  browser=pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox'])
  for width,height,name in [(1450,960,'desktop'),(390,844,'mobile')]:
    page=browser.new_page(viewport={'width':width,'height':height},accept_downloads=True)
    errors=[];page.on('pageerror',lambda err:errors.append(str(err)))
    page.set_content(page_html,wait_until='load')
    page.wait_for_timeout(280)
    assert page.locator('#audit-state').inner_text().startswith('109/109'),page.locator('#audit-state').inner_text()
    assert page.locator('#view-indicator').inner_text().startswith('⊥ AXIAL')
    assert page.locator('#axial-view').get_attribute('aria-pressed')=='true'
    assert page.locator('#lagrange').inner_text()=='1.000000000'
    assert page.locator('#scope-g').inner_text()=='0.50000'
    assert page.locator('#scope-f').inner_text().startswith('+0.50000')
    size=page.locator('#scope-canvas').bounding_box()
    assert size['height']>=440,(size,name)
    canvas=page.locator('#scope-canvas')
    assert page.evaluate("!!globalThis.CMMMPiLattice010y && !!globalThis.CMMMAxialProjection010y && !!globalThis.CMMMAxialRenderer010y")
    assert page.evaluate("globalThis.CMMMPiLattice010y.test().pass")
    assert page.evaluate("globalThis.CMMMAxialProjection010y.test().pass")
    page.screenshot(path=str(p/f'axial_{name}.png'),full_page=True)
    page.locator('#source-input').fill('Π π π / Möbius — 🌈')
    before=page.locator('.weight').all_inner_texts()
    page.locator('#inject').click()
    after=page.locator('.weight').all_inner_texts()
    assert before!=after
    beforePixels=page.evaluate("document.getElementById('scope-canvas').toDataURL('image/png')")
    page.locator('#flat-view').click()
    afterPixels=page.evaluate("document.getElementById('scope-canvas').toDataURL('image/png')")
    assert beforePixels!=afterPixels,'Flat and axial projections must visibly differ'
    assert page.locator('#flat-view').get_attribute('aria-pressed')=='true'
    assert page.locator('#view-indicator').inner_text().startswith('— FLAT')
    page.locator('#axial-view').click()
    assert page.locator('#view-indicator').inner_text().startswith('⊥ AXIAL')
    page.locator('#lens').fill('1.35')
    assert '1.35×'==page.locator('#lens-value').inner_text()
    assert page.locator('#scope-g').inner_text()=='0.50000'
    assert page.locator('#scope-f').inner_text().startswith('+0.50000')
    page.locator('#play').click();page.wait_for_timeout(680);page.locator('#play').click()
    assert 'HELD' in page.locator('#clock-state').inner_text()
    assert page.locator('#memory-value').inner_text()!='0 contacts'
    page.locator('#to28').click()
    assert page.locator('#contact-title').inner_text().endswith('Resolve')
    page.locator('#to34').click()
    assert page.locator('#contact-title').inner_text().endswith('Drift')
    page.locator('#outside').click()
    assert page.locator('#scope-f').inner_text().startswith('−0.50000')
    page.locator('#vev').fill('0')
    assert page.locator('#scope-g').inner_text()=='0'
    assert page.locator('#scope-f').inner_text()=='0'
    page.locator('#vev').fill('1')
    with page.expect_download() as expect:page.locator('#export').click()
    download=expect.value
    assert download.suggested_filename=='CMMM_010y_axial_puncture_receipt.json'
    dest=p/f'axial_receipt_{name}.json';download.save_as(str(dest))
    data=json.loads(dest.read_text())
    assert data['schema']=='cmmm.clear-onyx.axial-puncture.010y.v1',data['schema']
    assert len(data['visualProjection']['currentRead'])==28
    assert data['visualProjection']['mode']=='axial'
    assert data['visualProjection']['lensScale']==1.35
    assert len([x for x in data['history'] if x['kind']=='turn'])==34
    assert any(x['kind']=='display-camera' for x in data['history'])
    assert not errors,errors
    print(f'PASS {name}: 28 π-sites, canvas {size["width"]:.1f}x{size["height"]:.1f}, flat/axial, lens, source, mirror, Higgs, 28+6 receipt, export')
    page.close()
  # Real sandboxed child document in the unchanged Gauge & Matter mounting pattern
  parent=browser.new_page(viewport={'width':1150,'height':920},accept_downloads=True)
  frame_doc='<!doctype html><meta charset="utf-8"><iframe id="study-frame" sandbox="allow-scripts allow-downloads" title="CMMM axial" style="width:100%;height:850px" srcdoc="'+html.escape(page_html,quote=True)+'"></iframe>'
  parent.set_content(frame_doc,wait_until='load')
  frame=parent.frame_locator('#study-frame')
  assert frame.locator('#audit-state').inner_text().startswith('109/109')
  frame.locator('#step').click()
  assert frame.locator('#contact-title').inner_text().endswith('Seam')
  frame.locator('#to34').click()
  assert frame.locator('#contact-title').inner_text().endswith('Drift')
  with parent.expect_download() as exp:frame.locator('#export').click()
  assert exp.value.suggested_filename=='CMMM_010y_axial_puncture_receipt.json'
  print('PASS sandbox study: 34 contacts and JSON download')
  parent.close();browser.close()
