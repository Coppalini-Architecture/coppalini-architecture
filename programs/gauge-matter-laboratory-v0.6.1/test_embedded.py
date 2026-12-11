from playwright.sync_api import sync_playwright
from pathlib import Path
import html,json
p=Path(__file__).resolve().parent
src=(p/'clear-onyx-cmmm-signal-aperture-v0.6.1.html').read_text()
harness='''<!doctype html><meta charset="utf-8"><iframe id="study-frame" title="CMMM Scope" sandbox="allow-scripts allow-downloads" style="width:100%;height:900px" srcdoc="'''+html.escape(src,quote=True)+'''" ></iframe>'''
with sync_playwright() as pw:
 browser=pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content(harness,wait_until='load')
 frame=page.frame_locator('#study-frame')
 assert frame.locator('#audit-state').inner_text().startswith('109/109')
 frame.locator('#source-input').fill('π ⇄ Π')
 frame.locator('#inject').click()
 frame.locator('#step').click()
 assert frame.locator('#contact-title').inner_text().endswith('Seam')
 frame.locator('#to34').click()
 assert frame.locator('#contact-title').inner_text().endswith('Drift')
 with page.expect_download() as dl:frame.locator('#export').click()
 download=dl.value
 assert download.suggested_filename=='CMMM_010x_signal_aperture_receipt.json'
 assert not errors,errors
 page.close();browser.close()
print('PASS · sandboxed Gauge & Matter study (controls, 34-contact return, exported receipt)')
