from pathlib import Path
from playwright.sync_api import sync_playwright
import json,html
root=Path(__file__).resolve().parent
source=(root/'clear-onyx-cmmm-scalar-pupil-v0.6.8.html').read_text()
with sync_playwright() as pw:
    browser=pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
    for width,height,label in [(1440,940,'desktop'),(390,840,'mobile')]:
        page=browser.new_page(viewport={'width':width,'height':height},accept_downloads=True,reduced_motion='reduce')
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.set_content(source,wait_until='load',timeout=45000)
        assert not errors,errors
        assert page.locator('#audit-state').inner_text().startswith('109/109')
        assert page.locator('#source-input').evaluate('(el)=>el.tagName')=='SELECT'
        assert page.locator('#source-input option').count()==6
        assert '0 / 34' in page.locator('#contact-count').inner_text()
        assert page.locator('#receipt-list').inner_text().startswith('No contact')
        shot=lambda:page.locator('#scope-canvas').evaluate('c=>c.toDataURL("image/png")')
        first=shot();page.wait_for_timeout(250)
        assert shot()==first,'Held frame changes without receipt'
        stats=page.locator('#scope-canvas').evaluate('''c=>{const ctx=c.getContext('2d'),w=c.width,h=c.height;
          const p=(x,y)=>Array.from(ctx.getImageData(Math.floor(w*x),Math.floor(h*y),1,1).data).slice(0,3);
          return {center:p(.5,.51),corner:p(.05,.05),width:w,height:h};}''')
        assert max(stats['center'])<=14,stats  # source-derived dark pupil, no painted mask
        page.locator('#step').click(timeout=25000)
        assert '1 / 34' in page.locator('#contact-count').inner_text()
        assert shot()!=first,'Admitted contact failed to change pixels'
        fixed=shot();page.wait_for_timeout(300)
        assert fixed==shot(),'Still changing without contact'
        initial_g=page.locator('#scope-g').inner_text()
        page.locator('#source-input').select_option('Q=[[1,1],[1,0]]')
        assert page.locator('#source-status').inner_text().startswith('Received')
        assert page.locator('#scope-g').inner_text()!=initial_g
        q=shot()
        page.locator('#source-input').select_option('Phi^2 = Phi + 1')
        assert shot()!=q,'Named source changed, image retained old packet'
        metric=page.locator('#scope-g').inner_text();flux=page.locator('#scope-f').inner_text()
        page.locator('#outside').click()
        assert page.locator('#scope-g').inner_text()==metric
        assert page.locator('#scope-f').inner_text().startswith('−')
        page.locator('#tuning-drawer summary').click()
        page.locator('#to28').click(timeout=25000)
        assert page.locator('#contact-title').inner_text().endswith('Resolve')
        ret=shot()
        page.locator('#to34').click(timeout=25000)
        assert page.locator('#contact-title').inner_text().endswith('Drift')
        assert shot()!=ret,'Six Δ display selections not visible'
        assert page.locator('#scope-g').inner_text()==metric
        assert page.locator('#lagrange').inner_text()=='1.000000000'
        with page.expect_download(timeout=15000) as d:page.locator('#export').click()
        name=root/f'scalar_{label}_receipt.json';d.value.save_as(name)
        j=json.loads(name.read_text())
        assert j['schema']=='cmmm.clear-onyx.retinal-sphere.010ae.v1'
        assert j['visualProjection']['sourceSeed']['reader']=='declared UTF-8 source packet'
        assert j['visualProjection']['spherical']['vertexCount']==8
        assert j['visualProjection']['spherical']['edgeCount']==28
        assert j['visualProjection']['edgeFamilies']=={'infinityRails':7,'transverseChords':21}
        assert j['visualProjection']['scalarPupil']['scalarOverlapSquared']>=0
        assert .135<=j['visualProjection']['scalarPupil']['radius']<=.231
        assert j['visualProjection']['deltaAttention']['sourceBand']==6
        assert j['visualProjection']['iris']['skippedPixels']>0
        assert len(j['visualProjection']['currentRead'])==28
        assert j['history'][-1]['word']=='Drift' or any(x.get('word')=='Drift' for x in j['history'])
        page.screenshot(path=str(root/f'scalar_{label}.png'),full_page=False)
        assert not errors,errors
        print(f'PASS {label}: scalar pupil RGB {stats["center"]}, corner {stats["corner"]}; six source seeds; held frame/phase/mirror/34 receipts/export')
        page.close()
    host=browser.new_page(viewport={'width':1000,'height':820},accept_downloads=True)
    host.set_content('<!doctype html><iframe id="study" sandbox="allow-scripts allow-downloads" style="width:980px;height:770px" srcdoc="'+html.escape(source,quote=True)+'"></iframe>',wait_until='load')
    f=host.frame_locator('#study')
    assert f.locator('#audit-state').inner_text().startswith('109/109')
    f.locator('#source-input').select_option('Color Meaning Memory Motion')
    assert f.locator('#source-status').inner_text().startswith('Received')
    f.locator('#step').click()
    assert f.locator('#contact-title').inner_text().startswith('01')
    f.locator('#tuning-drawer summary').click()
    f.locator('#to34').click(timeout=30000)
    with host.expect_download(timeout=15000) as d: f.locator('#export').click()
    assert d.value.suggested_filename=='CMMM_010ae_scalar_pupil_receipt.json'
    print('PASS sandboxed Gauge & Matter study with scalar pupil/sphere/source selector and receipt')
    browser.close()
