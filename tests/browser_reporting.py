"""Optional actual Chromium verification; Playwright is a test-only dependency."""
from pathlib import Path
import argparse
import base64
import csv
import json
import shutil
import sys
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from report import write_report
from report_component_examples import examples

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('reports',type=Path)
    p.add_argument('artifacts',type=Path)
    args=p.parse_args()
    args.artifacts.mkdir(parents=True,exist_ok=True)
    write_report(list(examples())[0][1],args.artifacts/'rtl.html',title='בדיקת תצוגה מדעית',lang='he',synthetic=True)
    browser_path=shutil.which('google-chrome') or shutil.which('chromium') or shutil.which('chromium-browser')
    assert browser_path, 'Chromium or Chrome must be available for browser verification'
    external_requests=[]
    errors=[]
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=browser_path,headless=True,args=['--no-sandbox'])
        context=browser.new_context(viewport={'width':1280,'height':900},accept_downloads=True,offline=True)
        page=context.new_page()
        page.on('pageerror',lambda error: errors.append(str(error)))
        page.on('request',lambda request: external_requests.append(request.url) if request.url.startswith(('http:','https:')) else None)
        for name,_ in examples():
            page.goto((args.reports/(name+'.html')).resolve().as_uri())
            assert page.locator('.scientific-component').count()>0,name
            assert page.locator('h1').is_visible(),name
            assert 'SYNTHETIC DEMONSTRATION' in page.locator('.synthetic').inner_text(),name
            assert not errors,(name,errors)
            page.screenshot(path=str(args.artifacts/(name+'-desktop.png')),full_page=True)
        page.goto((args.reports/'fungicide-variants.html').resolve().as_uri())
        table=page.locator('.scientific-component').first.locator('.table-block')
        assert table.locator('.row-count').inner_text()=='2 / 2 records'
        table.locator('.filter input').fill('001')
        assert table.locator('.row-count').inner_text()=='1 / 2 records'
        table.locator('.column-filters summary').click()
        table.locator('.column-filters input').last.fill('2026')
        assert table.locator('.row-count').inner_text()=='0 / 2 records'
        page.locator('#reset').click()
        assert table.locator('.row-count').inner_text()=='2 / 2 records'
        table.locator('[data-sort]').last.click()
        table.locator('[data-sort]').last.click()
        assert table.locator('tbody tr').first.get_attribute('data-record-id')=='002'
        table.locator('tr[data-record-id="001"]').click()
        assert page.locator('.scientific-matrix tr.selected[data-record-id="001"]').count()==2
        assert page.locator('svg .selected[data-record-id="001"]').count()==1
        assert 'Selected 001' in page.locator('.selection-status').inner_text()
        assert page.locator('.selected[data-record-id="002"]').count()==0
        with page.expect_download() as download:
            table.locator('[data-csv-export]').click()
        csv_path=args.artifacts/'records.csv'
        download.value.save_as(csv_path)
        with csv_path.open(newline='',encoding='utf-8') as f:
            records=list(csv.DictReader(f))
        assert [r['id'] for r in records]==['001','002']
        with page.expect_download() as download:
            page.locator('#download').click()
        json_path=args.artifacts/'report-download.json'
        download.value.save_as(json_path)
        assert json.loads(json_path.read_text())==json.loads((args.reports/'fungicide-variants.json').read_text())
        page.locator('#reset').click()
        table.locator('.filter input').fill('001')
        page.emulate_media(media='print')
        assert table.locator('tr[data-record-id="002"]').evaluate("(row)=>getComputedStyle(row).display")=='table-row'
        page.pdf(path=str(args.artifacts/'fungicide-print.pdf'),prefer_css_page_size=True,print_background=True)
        page.emulate_media(media='screen')
        page.locator('#reset').click()
        page.goto((args.reports/'statistics.html').resolve().as_uri())
        figure=page.locator('.component-figure').first
        figure.locator('[data-zoom]').press('End')
        assert figure.locator('svg').evaluate("(svg)=>svg.style.width")=='400%'
        figure.locator('[data-zoom-reset]').click()
        assert figure.locator('svg').evaluate("(svg)=>svg.style.width")=='100%'
        with page.expect_download() as download:
            figure.locator('[data-svg-export]').click()
        svg_path=args.artifacts/'scientific-figure.svg'
        download.value.save_as(svg_path)
        assert '<svg' in svg_path.read_text() and '<circle' in svg_path.read_text()
        page.locator('.scientific-component').first.scroll_into_view_if_needed()
        page.screenshot(path=str(args.artifacts/'statistics-inspection.jpg'),type='jpeg',quality=60)
        page.goto((args.reports/'sanger-review.html').resolve().as_uri())
        assert page.locator('svg polyline').count()==4
        assert page.locator('.scientific-component').get_by_text('Original and proposed base calls',exact=True).is_visible()
        page.locator('.scientific-component').first.scroll_into_view_if_needed()
        page.screenshot(path=str(args.artifacts/'sanger-inspection.jpg'),type='jpeg',quality=60)
        page.set_viewport_size({'width':390,'height':844})
        page.goto((args.artifacts/'rtl.html').resolve().as_uri())
        assert page.locator('html').get_attribute('dir')=='rtl'
        assert page.locator('h1').inner_text()=='בדיקת תצוגה מדעית'
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
        page.screenshot(path=str(args.artifacts/'rtl-narrow.png'),full_page=True)
        assert not errors,errors
        assert not external_requests,external_requests
        browser.close()
    print('Browser checks PASS: eight reports, offline, no page errors/HTTP requests, filters/counts, sort, linked exact IDs, CSV/JSON/SVG downloads, zoom, print media and RTL narrow layout.')
    # Small inspection JPEGs are also exposed through the CI log for review.
    for name in ('statistics-inspection.jpg','sanger-inspection.jpg'):
        print('INSPECTION '+name+' '+base64.b64encode((args.artifacts/name).read_bytes()).decode('ascii'))

if __name__=='__main__':
    main()
