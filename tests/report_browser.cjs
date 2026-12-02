// Optional actual-browser checks. Usage: node tests/report_browser.cjs PLAYWRIGHT_MODULE RUN_DIRECTORY
const {chromium}=require(process.argv[2]);
const path=require('node:path');
const fs=require('node:fs');
const {pathToFileURL}=require('node:url');
const assert=require('node:assert/strict');
(async()=>{
  const root=path.resolve(process.argv[3]);
  const output=path.join(root,'provenance','browser'); fs.mkdirSync(output,{recursive:true});
  const browser=await chromium.launch({headless:true});
  const context=await browser.newContext({viewport:{width:1440,height:1000},offline:true});
  const page=await context.newPage();
  const errors=[],requests=[];
  page.on('pageerror',e=>errors.push(String(e)));
  page.on('request',r=>{if(/^https?:/.test(r.url()))requests.push(r.url());});
  const result={browser:browser.version(),offline:true,checks:[]};
  try{
    for(const name of ['sequence_findings','literature_evidence','integrated_research','rtl_example']){
      await page.goto(pathToFileURL(path.join(root,'reports',name+'.html')).href);
      const embedded=JSON.parse(await page.locator('#report-data').textContent());
      const companion=JSON.parse(fs.readFileSync(path.join(root,'reports',name+'.json'),'utf8'));
      assert.deepEqual(embedded,companion);
      assert.equal(await page.locator('h1').innerText(),companion.title);
      const block=page.locator('.table-block').first(),input=block.locator('input');
      await input.fill('no-such-record-marker');
      assert.equal(await block.locator('tbody tr:visible').count(),0);
      await page.locator('#reset').click();
      assert.ok(await block.locator('tbody tr:visible').count()>0);
      await block.locator('[data-sort="0"]').click();
      assert.equal(await block.locator('th').first().getAttribute('aria-sort'),'ascending');
      await block.locator('[data-sort="0"]').click();
      assert.equal(await block.locator('th').first().getAttribute('aria-sort'),'descending');
      const downloadPromise=page.waitForEvent('download');
      await page.locator('#download').click();
      const download=await downloadPromise;
      const downloadPath=path.join(output,name+'-download.json');await download.saveAs(downloadPath);
      assert.deepEqual(JSON.parse(fs.readFileSync(downloadPath,'utf8')),companion);
      if(name==='rtl_example')assert.equal(await page.locator('html').getAttribute('dir'),'rtl');
      await page.screenshot({path:path.join(output,name+'-desktop.png'),fullPage:false});
      if(name==='sequence_findings'){
        await page.locator('#analysis-3').screenshot({path:path.join(output,'variant-section.png')});
        await page.locator('#analysis-4').screenshot({path:path.join(output,'alignment-section.png')});
      }
      if(name==='literature_evidence')await page.locator('#analysis-1').screenshot({path:path.join(output,'evidence-section.png')});
      await page.setViewportSize({width:390,height:844});
      await page.evaluate(()=>window.scrollTo(0,0));
      assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>window.innerWidth),false,'body overflows mobile viewport');
      assert.equal(await page.locator('.word').evaluateAll(words=>words.some(word=>{
        const range=document.createRange();range.selectNodeContents(word);
        return new Set([...range.getClientRects()].map(r=>Math.round(r.top))).size>1;
      })),false,'a word or scientific identifier wraps on mobile');
      if(name==='integrated_research'){
        const token=page.getByText('BLABLALBA_BLALBALBA_LONG_SCIENTIFIC_SAMPLE_IDENTIFIER_001',{exact:true});
        const cell=token.locator('..');
        assert.ok((await cell.boundingBox()).width >= (await token.boundingBox()).width,'cell did not expand for identifier');
        await token.locator('xpath=ancestor::div[contains(@class,"table-block")]').screenshot({path:path.join(output,'long-identifier-mobile.png')});
        await page.evaluate(()=>window.scrollTo(0,0));
      }
      await page.screenshot({path:path.join(output,name+'-mobile.png'),fullPage:false});
      await page.setViewportSize({width:1440,height:1000});
      // Print after hiding rows; CSS must restore them and beforeprint must open methods.
      await input.fill('no-such-record-marker');
      await page.emulateMedia({media:'print'});
      await page.setViewportSize({width:794,height:1123});
      await page.evaluate(()=>window.scrollTo(0,0));
      await page.evaluate(()=>window.dispatchEvent(new Event('beforeprint')));
      assert.equal(await page.locator('details:not([open])').count(),0);
      assert.ok(await block.locator('tbody tr:visible').count()>0);
      assert.equal(await page.locator('.word').evaluateAll(words=>words.some(word=>{
        const range=document.createRange();range.selectNodeContents(word);return new Set([...range.getClientRects()].map(r=>Math.round(r.top))).size>1;
      })),false,'a word or scientific identifier wraps in print');
      await page.screenshot({path:path.join(output,name+'-print.png'),fullPage:false});
      await page.pdf({path:path.join(output,name+'.pdf'),format:'A4',printBackground:true});
      await page.emulateMedia({media:'screen'});
      await page.setViewportSize({width:1440,height:1000});
      result.checks.push({report:name,status:'PASS',checks:['embedded JSON equality','offline load','filter/reset','sort state','JSON download equality','mobile overflow','whole words on mobile and print','print restores hidden rows and methods','screenshots and PDF']});
    }
    assert.deepEqual(errors,[]);assert.deepEqual(requests,[]);
    result.javascript_errors=errors;result.network_requests=requests;result.status='PASS';
  }catch(e){result.status='FAIL';result.error=String(e);throw e;}
  finally{fs.writeFileSync(path.join(output,'verification.json'),JSON.stringify(result,null,2));await browser.close();}
  console.log(JSON.stringify(result));
})().catch(e=>{console.error(e);process.exitCode=1;});
