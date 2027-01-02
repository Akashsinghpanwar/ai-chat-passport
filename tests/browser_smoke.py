from pathlib import Path
import os
from playwright.sync_api import sync_playwright, expect
import json
with sync_playwright() as p:
    for w in (1440,390,320):
        browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox','--single-process','--disable-dev-shm-usage'])
        page=browser.new_page(viewport={'width':w,'height':950},accept_downloads=True)
        errors=[];requests=[]
        page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url))
        page.goto(Path('docs/index.html').resolve().as_uri())
        # An exact source-model template echo is rejected, not exported.
        echo={'version':1,'project':'short project name','entries':[{'id':'g1','kind':'goal','state':'current','privacy':'project','origin':'user','text':'atomic current fact, decision, task or constraint','evidence':'brief exact supporting quote from the visible conversation'}]}
        page.locator('#input').fill(json.dumps(echo))
        page.locator('#load').click()
        assert page.locator('#review').is_hidden()
        assert 'copied the template' in page.locator('#import-status').inner_text()
        echo['project']='Fictional recipe video'
        page.locator('#input').fill(json.dumps(echo))
        page.locator('#load').click()
        assert page.locator('#cards input[data-id=g1]').is_disabled()
        assert 'copied extraction placeholder' in page.locator('#cards').inner_text()
        page.locator('#select').click()
        assert page.locator('#copy').is_disabled()
        assert 'Goal: Not supplied' in page.locator('#coverage').inner_text()
        page.locator('#add-details summary').click()
        page.get_by_role('combobox',name='Missing fact category').select_option('goal')
        page.locator('#add-text').fill('Make a 45-second recipe video')
        page.locator('#add-fact').click()
        assert 'Goal: Not selected (1 available)' in page.locator('#coverage').inner_text()
        page.locator('#cards input[data-id=u1]').check()
        assert 'Goal: 1 selected' in page.locator('#coverage').inner_text()
        assert 'atomic current fact' not in page.locator('#output').input_value()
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
        page.locator('#ack').fill('Summary.\nFinal line: ACK_IDS: g1,d2,c1,n1,a1,q1')
        page.locator('#check').click()
        assert 'All selected IDs acknowledged' in page.locator('#ack-status').inner_text()
        page.locator('#ack').fill('Wrong summary.\n**Final Line**: ACK_IDS: g1,d2,c1,n1,a1,q1')
        page.locator('#check').click()
        assert 'All selected IDs acknowledged' in page.locator('#ack-status').inner_text()
        page.locator('#ack').fill('ACK_IDS: g1,d2,c1,n1,a1,q1\nNot final')
        page.locator('#check').click()
        assert 'final non-empty line' in page.locator('#ack-status').inner_text()
        # Fix missing source information without exporting it automatically.
        page.locator('#add-details summary').click()
        page.locator('#add-text').fill('Captions only, no voiceover')
        page.locator('#add-fact').click()
        assert page.locator('#cards .card').count()==10 and page.locator('#count').inner_text()=='6 selected'
        assert 'Captions only, no voiceover' not in page.locator('#output').input_value()
        assert page.locator('#ack').input_value()==''
        page.locator('#cards input[data-id=u2]').check()
        assert 'Captions only, no voiceover' in page.locator('#output').input_value()
        page.locator('#cards input[data-id=u2]').uncheck()
        page.locator('#add-text').fill('person@example.invalid')
        page.locator('#add-fact').click()
        assert 'looks sensitive' in page.locator('#add-status').inner_text()
        page.locator('#sample').click()
        page.locator('#select').click()
        # Optional receipt: a plausible wrong model reply stays unverified.
        page.locator('#receipt-details summary').click()
        page.locator('#copy-receipt').click()
        assert 'g1, d2, c1, n1, a1, q1' in page.locator('#receipt-prompt').input_value()
        assert 'warm cream' not in page.locator('#receipt-prompt').input_value()
        receipt={'items':[{'id':'g1','understood':'Wrong goal <img src=x onerror=alert(1)>'},
                          {'id':'d2','understood':'Dark purple'},
                          {'id':'c1','understood':'First'},{'id':'c1','understood':'Second'},
                          {'id':'p1','understood':'Unshared information'}],
                 'assumptions':['New unsupported detail <script>alert(1)</script>']}
        page.locator('#receipt-input').fill(json.dumps(receipt))
        page.locator('#compare').click()
        assert page.locator('#receipt-rows .receipt-card').count()==6
        assert page.locator('#receipt-rows img').count()==0
        assert page.locator('#receipt-assumptions script').count()==0
        assert 'Unexpected IDs (not shared): p1' in page.locator('#receipt-assumptions').inner_text()
        assert page.get_by_role('combobox',name='Review c1').is_disabled()
        assert page.get_by_role('combobox',name='Review n1').is_disabled()
        page.get_by_role('combobox',name='Review d2').select_option('fix')
        page.get_by_role('combobox',name='Review g1').select_option('ok')
        assert '1 marked as matching by you' in page.locator('#receipt-count').inner_text()
        page.locator('#copy-correction').click()
        correction=page.locator('#correction-output').input_value()
        assert 'warm cream' in correction and 'Dark purple' not in correction and 'unsupported detail' not in correction
        assert 'p1' not in correction and 'g1' not in correction
        page.locator('#receipt-input').fill('ITEM g1: revised project goal\nITEM d2: dark purple\nITEM c1: first\nITEM c1: second\nITEM p1: unshared\nASSUMPTION: guessed deadline')
        page.locator('#compare').click()
        assert page.locator('#receipt-rows .receipt-card').count()==6
        assert page.get_by_role('combobox',name='Review c1').is_disabled()
        assert 'Unexpected IDs (not shared): p1' in page.locator('#receipt-assumptions').inner_text()
        assert 'guessed deadline' in page.locator('#receipt-assumptions').inner_text()
        assert '0 marked as matching by you' in page.locator('#receipt-count').inner_text()
        page.get_by_role('combobox',name='Review d2').select_option('fix')
        page.locator('#copy-correction').click()
        assert 'warm cream' in page.locator('#correction-output').input_value()
        assert 'guessed deadline' not in page.locator('#correction-output').input_value()
        page.locator('#receipt-input').fill('ITEM g1: goal\nITEM d2: decision')
        page.locator('#compare').click()
        assert page.locator('#receipt-rows .receipt-card').count()==6
        assert 'Partial receipt' in page.locator('#receipt-status').inner_text()
        assert 'Assumptions not reported' in page.locator('#receipt-assumptions').inner_text()
        assert '0 marked as matching by you' in page.locator('#receipt-count').inner_text()
        page.locator('#receipt-input').fill('{}')
        assert page.locator('#receipt-rows .receipt-card').count()==0
        assert page.locator('#copy-correction').is_disabled()
        page.locator('#compare').click()
        assert 'missing or unknown fields' in page.locator('#receipt-status').inner_text()
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        page.locator('#receipt-details summary').click()
        with page.expect_download() as info:
            page.locator('#download').click()
        assert Path(info.value.path()).read_text()==output
        with page.expect_download() as info:
            page.locator('#download-json').click()
        backup=Path(info.value.path())
        raw=backup.read_text()
        decoded=json.loads(raw)
        assert [e['id'] for e in decoded['entries']]==['g1','d2','c1','n1','a1','q1'] and 'example.invalid' not in raw and 'Lighthouse' not in raw
        assert all('original supporting quote not included' in e['evidence'] for e in decoded['entries'])
        page.locator('#file').set_input_files({'name':'reviewed.json','mimeType':'application/json','buffer':raw.encode()})
        expect(page.locator("#cards .card")).to_have_count(6)
        assert page.locator('#count').inner_text()=='0 selected'
        assert page.locator('#download-json').is_disabled()
        page.locator('#select').click()
        assert page.locator('#output').input_value()==output
        assert not page.locator('#download-json').is_disabled()
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        page.locator('#receipt-details summary').click()
        assert page.locator('#receipt-input').input_value()==''
        assert page.locator('#copy-correction').is_disabled()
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
        page.get_by_role('combobox',name='Corrected category for d2').select_option('constraint')
        page.get_by_role('button',name='Save my confirmed wording').click()
        assert page.locator('#count').inner_text()=='5 selected'
        assert 'captions and natural cooking sounds' not in page.locator('#output').input_value()
        page.locator('#cards input[data-id="d2"]').check()
        assert 'captions and natural cooking sounds' in page.locator('#output').input_value()
        assert 'd2 · constraint · current · user' in page.locator('#cards .card').nth(2).locator('.meta').text_content()
        assert 'User revised' not in page.locator('#output').input_value()
        assert page.locator('#cards input[data-id="p1"]').is_disabled()
        assert page.get_by_role('button',name='Correct wording for p1').count()==0
        page.locator('#file').set_input_files('examples/website-project.json')
        expect(page.locator("#project")).to_contain_text("personal portfolio")
        assert page.locator('#count').inner_text()=='0 selected'
        assert page.locator('#copy').is_disabled()
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        page.locator('#manual-details summary').click()
        for name,value in [('project','Cooking Short'),('goal','Make a 45-second vertical video'),
                           ('decisions','Captions only\nEmail test@example.com'),
                           ('constraints','No voiceover'),('next','Draft shot list')]:
            page.locator('#manual-'+name).fill(value)
        page.locator('#manual-create').click()
        assert page.locator('#cards .card').count()==5
        assert page.locator('#cards input:disabled').count()==1
        assert page.locator('#count').inner_text()=='0 selected'
        page.locator('#select').click()
        assert page.locator('#count').inner_text()=='4 selected'
        assert 'Draft shot list' in page.locator('#output').input_value()
        assert 'test@example.com' not in page.locator('#output').input_value()
        page.locator('#manual-next').fill('Shoot the recipe')
        assert page.locator('#review').is_hidden()
        page.locator('#manual-create').click()
        page.locator('#select').click()
        assert 'Shoot the recipe' in page.locator('#output').input_value()
        assert 'Draft shot list' not in page.locator('#output').input_value()
        page.locator('#reset').click()
        assert page.locator('#manual-goal').input_value()==''
        assert page.locator('#review').is_hidden()
        # A delayed file read cannot resurrect a cleared or replaced passport.
        page.evaluate("""() => { window.releaseRead = null; File.prototype.text = function(){
          return new Promise(resolve => { window.releaseRead = resolve; document.body.dataset.testFileRead = "ready"; });
        }; }""")
        page.locator('#file').set_input_files('examples/website-project.json')
        expect(page.locator("body")).to_have_attribute("data-test-file-read", "ready")
        page.locator('#sample-video').click()
        page.evaluate("(data) => window.releaseRead(data)",Path('examples/website-project.json').read_text())
        page.wait_for_timeout(100)
        assert 'cooking' in page.locator('#project').inner_text().lower()
        assert page.locator('#count').inner_text()=='0 selected'
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert not errors,errors
        print(f'{w}px: sample, selection, blocked rows, download, ACK checks, stale-state clearing, zero network pass',flush=True)
        browser.close()
