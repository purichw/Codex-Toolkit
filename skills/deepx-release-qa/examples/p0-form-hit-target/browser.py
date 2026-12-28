"""Synthetic smoke test. Runs without calling an outside site. Requires Playwright + Pillow."""
from playwright.sync_api import sync_playwright,TimeoutError as PWTimeout
from PIL import Image,ImageChops
from pathlib import Path
from io import BytesIO
import os,json
base=Path(__file__).resolve().parent
form=(base/'form.html').read_text(encoding='utf8')
def check(build,w,h,code):
 ctx=browser.new_context(viewport={'width':w,'height':h},device_scale_factor=1)
 page=ctx.new_page();errors=[];requests=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.on('console',lambda msg:errors.append(msg.text) if msg.type=='error' else None)
 def mock(r):
  req=r.request
  if req.url=='https://tpna-uat.example/':r.fulfill(status=200,content_type='text/html; charset=utf-8',body=form)
  elif req.url=='https://tpna-uat.example/register' and req.method=='POST':
   requests.append(req.post_data);r.fulfill(status=200,body='{"ok":true}',content_type='application/json')
  else:r.abort()
 page.route('**/*',mock);page.goto('https://tpna-uat.example/')
 if build==184:page.evaluate('document.body.className="broken"')
 result='pass'
 def fill():
  page.fill('#person','Demo');page.fill('#email','qa@example.test')
 def api():
  fill();page.evaluate('save()')
 try:
  if code=='F01':assert page.locator('form').is_visible()
  if code=='F02':assert not page.evaluate("document.querySelector('form').checkValidity()") and not requests
  if code=='F03':
   fill()
   try:page.locator('#submit').click(timeout=900)
   except PWTimeout:
    assert page.evaluate("(()=>{const r=document.querySelector('#submit').getBoundingClientRect();return document.elementFromPoint(r.x+r.width/2,r.y+r.height/2).id==='help'})()")
    result='failed'
   else:
    page.wait_for_function('records.size===1',timeout=1500)
    assert len(requests)==1
  if code=='F04':
   page.evaluate("records.add('fixture-04')")
   assert page.evaluate("records.has('fixture-04')")
  if code.startswith('V'):
   loc=page.locator('header' if code=='V01' else 'footer')
   def snap():return Image.open(BytesIO(loc.screenshot())).convert('RGB')
   now=snap();page.evaluate('document.body.className=""');prior=snap()
   diff=ImageChops.difference(now,prior).convert('L')
   pct=(1-diff.histogram()[0]/(diff.width*diff.height))*100
   if pct>0.30:result='review'
   ratios[f'{build}/{w}/{code}']=round(pct,3)
  if code=='N01':api();assert len(requests)==1 and page.evaluate('records.size')==1
  if code=='N02':assert not errors
  if code=='P01':
   elapsed=page.evaluate("performance.getEntriesByType('navigation')[0].domContentLoadedEventEnd")
   assert 0<=elapsed<3000
  if code=='A01':
   for expected in ['person','email','submit','help']:
    page.keyboard.press('Tab');assert page.evaluate('document.activeElement.id')==expected
  if code=='A02':
   assert page.get_by_label('อีเมล').count()==page.get_by_label('ชื่อผู้สมัคร').count()==1
  if code=='B01':api();api();assert page.evaluate('records.size')==1 and len(requests)==2
  return result
 finally:ctx.close()
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('DX_CHROME') or None,args=['--no-sandbox'])
 result={};ratios={}
 for b in [184,185]:
  res={f'{w}/{code}':check(b,w,h,code) for w,h in [(1440,900),(768,1024),(390,844)] for code in 'F01 F02 F03 F04 V01 V02 N01 N02 P01 A01 A02 B01'.split()}
  assert {k:v for k,v in res.items() if v!='pass'}==({'390/F03':'failed','390/V02':'review'} if b==184 else {}),res
  result[b]=res
 print(json.dumps(dict(scope='Synthetic form, local DOM and mocked HTTP, not TPNA',browser=browser.version,measuredDiffPercent=ratios,results=result),indent=2))
