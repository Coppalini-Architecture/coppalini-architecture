from playwright.sync_api import sync_playwright
from pathlib import Path
import json
here=Path(__file__).resolve().parent
pagehtml=here/'clear-onyx-cmmm-signal-aperture-v0.6.1.html'
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True, executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width,height,label in [(1440,920,'desktop'),(390,844,'mobile')]:
  page=browser.new_page(viewport={'width':width,'height':height},accept_downloads=True)
  errors=[];page.on('pageerror',lambda error:errors.append(str(error)))
  page.set_content(pagehtml.read_text(),wait_until='load')
  page.wait_for_timeout(300)
  assert page.locator('#audit-state').inner_text().startswith('109/109'),page.locator('#audit-state').inner_text()
  assert page.locator('#source-hash').inner_text().startswith('UTF-8/2')
  assert page.locator('#scope-g').inner_text()=='0.50000'
  assert page.locator('#scope-f').inner_text().startswith('+0.50000')
  assert page.locator('#lagrange').inner_text()=='1.000000000'
  src_before=page.locator('#color-value').inner_text()
  levels1=page.locator('.band .weight').all_inner_texts()
  assert len(levels1)==7
  page.locator('#source-input').fill('Signal from Π and π')
  page.locator('#inject').click()
  assert 'UTF-8 bytes' in page.locator('#source-status').inner_text()
  levels2=page.locator('.band .weight').all_inner_texts()
  assert levels1!=levels2,(levels1,levels2)
  page.locator('#meaning').select_option('Memory');assert page.locator('#meaning-value').inner_text()=='Memory'
  page.locator('#step').click();assert page.locator('#contact-title').inner_text().endswith('Seam')
  page.locator('#to28').click();assert page.locator('#contact-title').inner_text().endswith('Resolve')
  assert page.locator('#motion-value').inner_text()=='2.000π'
  page.locator('#to34').click();assert page.locator('#contact-title').inner_text().endswith('Drift')
  assert page.locator('#contact-count').inner_text()=='34 / 34'
  page.locator('#outside').click()
  assert page.locator('#scope-f').inner_text().startswith('−0.50000')
  m_out=float(page.locator('#moment').inner_text().replace('−','-').replace('+',''))
  page.locator('#inside').click()
  m_in=float(page.locator('#moment').inner_text().replace('−','-').replace('+',''))
  assert abs(m_out+m_in)<1e-4,(m_out,m_in)
  page.locator('#vev').fill('0')
  assert page.locator('#scope-g').inner_text()=='0'
  assert page.locator('#scope-f').inner_text()=='0'
  assert 'v=0' in page.locator('#vev-state').inner_text()
  page.locator('#vev').fill('1')
  with page.expect_download() as d:page.locator('#export').click()
  down=d.value;assert down.suggested_filename=='CMMM_010x_signal_aperture_receipt.json'
  outfile=here/('receipt_'+label+'.json');down.save_as(str(outfile));report=json.loads(outfile.read_text())
  assert report['schema']=='cmmm.clear-onyx.signal-aperture.010x.v1'
  assert report['preflight']['pass'] and report['preflight']['total']==109
  assert len([r for r in report['history'] if r['kind']=='turn'])==34
  assert report['source']['utf8bytes']>2
  assert page.evaluate('Array.from(document.querySelectorAll(".band .bar")).every(e => e.style.getPropertyValue("--level").endsWith("%"))')
  assert not errors,errors
  page.screenshot(path=str(here/('scope_'+label+'.png')),full_page=True)
  print(label,'PASS · UTF-8 injection; 7 projector bars; mirror; 34 contacts; Higgs; receipt; no JS errors',width,height)
  page.close()
 browser.close()
