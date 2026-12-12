#!/usr/bin/env python3
"""Isolated Chromium regression for the modified PR, no local user Chrome."""
import asyncio,json,os
from pathlib import Path
from playwright.async_api import async_playwright

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'deliverables'/'qa';OUT.mkdir(parents=True,exist_ok=True)
BASE='http://127.0.0.1:8765/'

async def main():
 results=[]
 async with async_playwright() as p:
  options={'headless':True,'args':['--no-sandbox','--autoplay-policy=no-user-gesture-required']}
  if os.environ.get('KAVRIX_CHROMIUM'):options['executable_path']=os.environ['KAVRIX_CHROMIUM']
  browser=await p.chromium.launch(**options)
  for width in (320,360,390,768,1024,1440,1920):
   page=await browser.new_page(viewport={'width':width,'height':900},device_scale_factor=1)
   errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   response=await page.goto(BASE+'signature-work/index.html',wait_until='domcontentloaded')
   await page.wait_for_timeout(300)
   layout=await page.evaluate('''() => ({client:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth,film:!!document.querySelector('#signature-film'),poster:document.querySelector('#signature-film')?.poster,contact:[...document.querySelectorAll('a[href^="https://wa.me/"]')].length,brokenImages:[...document.images].filter(x=>!x.complete||!x.naturalWidth).map(x=>x.src)})''')
   if width in (390,1440):await page.screenshot(path=str(OUT/f'after-{width}.png'),full_page=True)
   results.append({'width':width,'status':response.status,'layout':layout,'errors':errors})
   if width==390:
    await page.get_by_role('button',name='Assistant',exact=True).click()
    assert await page.get_by_role('dialog').is_visible()
    await page.get_by_role('button',name='Watch showreel').click()
    assert await page.get_by_role('link',name='Watch film').count()==1
    await page.keyboard.press('Escape')
    assert not await page.get_by_role('dialog').is_visible()
    assert await page.evaluate('document.activeElement.textContent.trim()')=='Assistant'
    await page.get_by_role('button',name='Toggle navigation').click()
    assert await page.get_by_role('button',name='Toggle navigation').get_attribute('aria-expanded')=='true'
    await page.get_by_role('link',name='Motion',exact=True).click()
    assert await page.get_by_role('button',name='Toggle navigation').get_attribute('aria-expanded')=='false'
   if width==1440:
    await page.locator('#signature-film').evaluate('(v)=>{v.muted=true;return v.play()}')
    await page.wait_for_timeout(1200)
    results[-1]['playback']=await page.locator('#signature-film').evaluate('(v)=>({readyState:v.readyState,time:v.currentTime,duration:v.duration,error:v.error?.message||null})')
   await page.close()
  for width in (390,1440):
   page=await browser.new_page(viewport={'width':width,'height':900})
   await page.goto(BASE+'before/index.html',wait_until='domcontentloaded')
   await page.screenshot(path=str(OUT/f'before-{width}.png'),full_page=True)
   await page.close()
  page=await browser.new_page(viewport={'width':390,'height':844},reduced_motion='reduce')
  await page.goto(BASE+'signature-work/index.html',wait_until='domcontentloaded')
  reduced=await page.evaluate('''() => ({matches:matchMedia('(prefers-reduced-motion:reduce)').matches,screenTransition:getComputedStyle(document.querySelector('.signature-screen')).transitionDuration,canvas:document.querySelector('#space').width})''')
  await browser.close()
 data={'responsive':results,'reducedMotion':reduced}
 (OUT/'results.json').write_text(json.dumps(data,indent=2))
 print(json.dumps(data,indent=2))

asyncio.run(main())
