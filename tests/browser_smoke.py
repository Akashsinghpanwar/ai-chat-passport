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
        assert not errors,errors
        print(f'{w}px: sample, selection, blocked rows, download, ACK checks, stale-state clearing, zero network pass',flush=True)
        browser.close()
