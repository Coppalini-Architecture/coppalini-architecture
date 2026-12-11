from pathlib import Path
from playwright.sync_api import sync_playwright
import json,html
p=Path(__file__).resolve().parent
source=(p/'clear-onyx-cmmm-clear-field-v0.6.3.html').read_text()
with sync_playwright() as pw:
 browser=pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width,height,name in [(1450,960,'desktop'),(390,844,'mobile')]:
  page=browser.new_page(viewport={'width':width,'height':height},accept_downloads=True)
  errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content(source,wait_until='load');page.wait_for_timeout(170)
  print(name,'title',page.title(),'errors',errors)
  print(name,'audit',page.locator('#audit-state').inner_text(),'center',page.evaluate("(() => {const c=document.querySelector('#scope-canvas'),x=c.width/2|0,y=c.height*.52|0;return Array.from(c.getContext('2d').getImageData(x,y,1,1).data)})()"))
  page.screenshot(path=str(p/f'clear_{name}.png'),full_page=False)
  assert not errors,errors
  assert page.locator('#audit-state').inner_text().startswith('109/109')
  assert page.locator('#tuning-drawer').get_attribute('open') is None
  assert page.locator('#lagrange').inner_text()=='1.000000000'
  old=page.evaluate("(() => {const c=document.querySelector('#scope-canvas'),x=c.width/2|0,y=c.height*.52|0;return Array.from(c.getContext('2d').getImageData(x,y,1,1).data)})()")
  page.locator('#source-input').fill('Meaning is the memory of return 🌈');page.locator('#inject').click()
  new=page.evaluate("(() => {const c=document.querySelector('#scope-canvas'),x=c.width/2|0,y=c.height*.52|0;return Array.from(c.getContext('2d').getImageData(x,y,1,1).data)})()")
  print(name,'source center',old,new)
  assert old!=new
  page.locator('#tuning-drawer summary').click()
  assert page.locator('#tuning-drawer').get_attribute('open') is not None
  page.locator('#to28').click();assert page.locator('#contact-title').inner_text().endswith('Resolve')
  page.locator('#to34').click();assert page.locator('#contact-title').inner_text().endswith('Drift')
  page.locator('#outside').click();assert page.locator('#scope-f').inner_text().startswith('−0.50000')
  with page.expect_download() as d:page.locator('#export').click()
  z=d.value;assert z.suggested_filename=='CMMM_010z_clear_field_receipt.json';z.save_as(p/f'clear_{name}_receipt.json')
  receipt=json.loads((p/f'clear_{name}_receipt.json').read_text());assert len(receipt['visualProjection']['currentRead'])==28
  assert not errors,errors
  print('PASS',name, 'pixel intensity center',sum(new[:3])/3)
  page.close()
 parent=browser.new_page(viewport={'width':950,'height':780},accept_downloads=True)
 parent.set_content('<!doctype html><iframe id="frame" sandbox="allow-scripts allow-downloads" style="width:100%;height:700px" srcdoc="'+html.escape(source,quote=True)+'"></iframe>',wait_until='load')
 fr=parent.frame_locator('#frame');assert fr.locator('#audit-state').inner_text().startswith('109/109')
 fr.locator('#tuning-drawer summary').click()
 fr.locator('#to34').click();assert fr.locator('#contact-title').inner_text().endswith('Drift')
 with parent.expect_download() as d:fr.locator('#export').click()
 assert d.value.suggested_filename=='CMMM_010z_clear_field_receipt.json'
 print('PASS sandbox iframe');browser.close()
