from pathlib import Path
import os
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    for w in (1440,390,320):
        browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox','--single-process','--disable-dev-shm-usage'])
        page=browser.new_page(viewport={'width':w,'height':950},accept_downloads=True)
        errors=[];requests=[]
        page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url))
        page.goto(Path('docs/index.html').resolve().as_uri())
        page.locator('#sample').click()
        assert page.locator('#cards .card').count()==9
        assert page.locator('#cards input:disabled').count()==2
        assert page.locator('#copy').is_disabled()
        page.locator('#select').click()
        assert page.locator('#count').inner_text()=='6 selected'
        output=page.locator('#output').input_value()
        assert 'warm cream' in output and 'personal contact' not in output and 'example.invalid' not in output and 'Lighthouse' not in output
        page.locator('#ack').fill('Goal and next step.\nACK_IDS: g1,d2,c1,n1,a1,q1')
        page.locator('#check').click()
        assert 'All selected IDs acknowledged' in page.locator('#ack-status').inner_text()
        page.locator('#ack').fill('ACK_IDS: g1')
        page.locator('#check').click()
        assert 'Missing: d2' in page.locator('#ack-status').inner_text()
        with page.expect_download() as info:
            page.locator('#download').click()
        assert Path(info.value.path()).read_text()==output
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        page.locator('#input').fill('{}')
        assert page.locator('#review').is_hidden()
        page.locator('#load').click()
        assert page.locator('#review').is_hidden()
        assert "missing or unknown" in page.locator('#import-status').inner_text()
        assert all(url.startswith('file:') for url in requests),requests
        page.locator('#sample-video').click()
        page.locator('#select').click()
        assert page.locator('#count').inner_text()=='6 selected'
        assert '45-second vertical video' in page.locator('#output').input_value()
        assert 'chef@example' not in page.locator('#output').input_value()
        page.get_by_role('button',name='Correct wording for d2').click()
        page.get_by_role('textbox',name='Corrected text for d2').fill('Use captions and natural cooking sounds. Make the captions large.')
        page.get_by_role('button',name='Save my confirmed wording').click()
        assert page.locator('#count').inner_text()=='5 selected'
        assert 'captions and natural cooking sounds' not in page.locator('#output').input_value()
        page.locator('#cards input[data-id="d2"]').check()
        assert 'captions and natural cooking sounds' in page.locator('#output').input_value()
        assert 'User revised' not in page.locator('#output').input_value()
        assert page.locator('#cards input[data-id="p1"]').is_disabled()
        assert page.get_by_role('button',name='Correct wording for p1').count()==0
        page.locator('#file').set_input_files('examples/website-project.json')
        page.wait_for_function("document.getElementById('project').innerText.includes('personal portfolio')")
        assert page.locator('#count').inner_text()=='0 selected'
        assert page.locator('#copy').is_disabled()
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert not errors,errors
        print(f'{w}px: sample, selection, blocked rows, download, ACK checks, stale-state clearing, zero network pass',flush=True)
        browser.close()
