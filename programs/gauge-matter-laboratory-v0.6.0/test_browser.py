from playwright.sync_api import sync_playwright
from pathlib import Path
import json
html=Path(__file__).resolve().parent/'clear-onyx-cmmm-smoothcompletion-v0.6.0.html'
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width,height,device in [(1440,1000,'desktop'),(390,844,'mobile')]:
  page=browser.new_page(viewport={'width':width,'height':height},accept_downloads=True)
  errors=[]; page.on('pageerror',lambda e: errors.append(str(e)))
  page.set_content(html.read_text(),wait_until='load')
  page.wait_for_timeout(400)
  assert page.locator('#check-state').inner_text().startswith('46/46'),page.locator('#check-state').inner_text()
  assert page.locator('#contact-count').inner_text()=='0 / 34'
  assert page.locator('#flux-read').inner_text().startswith('+χ')
  assert page.locator('#neutral').inner_text().startswith('0')
  page.locator('#step').click()
  assert page.locator('#contact-title').inner_text().endswith('Seam')
  page.locator('#to28').click()
  assert page.locator('#contact-title').inner_text().endswith('Resolve')
  assert 'I' in page.locator('#phase-read').inner_text()
  page.locator('#to34').click()
  assert page.locator('#contact-title').inner_text().endswith('Drift')
  assert page.locator('#cycles').inner_text()=='1'
  assert page.locator('#contact-count').inner_text()=='34 / 34'
  page.locator('#outside').click()
  assert page.locator('#flux-read').inner_text().startswith('−χ')
  assert 'PASS' in page.locator('#flux-res').inner_text()
  page.locator('#vev').fill('0')
  assert page.locator('#higgs-state').inner_text()=='symmetric reference'
  page.locator('#vev').fill('1')
  assert page.locator('#higgs-state').inner_text()=='U(1)em survives'
  with page.expect_download() as d:
    page.locator('#export').click()
  download=d.value
  assert download.suggested_filename=='CMMM_010w_occurrence_receipt.json'
  path=Path(__file__).resolve().parent/('receipt_'+device+'.json')
  download.save_as(str(path))
  j=json.loads(path.read_text()); turns=[x for x in j['history'] if x['kind']=='turn'];assert len(turns)==34,len(turns)
  assert [t['word'] for t in turns[-3:]]==['Quantize','Index','Drift']
  print(device,'DOM, clock, 34 contacts, mirror, Higgs, receipt passed; errors:',errors)
  assert not errors,errors
  page.screenshot(path=str(Path(__file__).resolve().parent/('screenshot_'+device+'.png')),full_page=True)
  page.close()
 browser.close()