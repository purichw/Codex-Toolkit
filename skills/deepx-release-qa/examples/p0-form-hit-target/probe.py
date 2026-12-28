from pathlib import Path
import os
base=Path(__file__).resolve().parent
from playwright.sync_api import sync_playwright
import json
a=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('DX_CHROME') or None)
 for build in (184,185):
  for w,h in [(1440,900),(768,1024),(390,844),(320,568)]:
   ctx=b.new_context(viewport={'width':w,'height':h},device_scale_factor=1)
   pg=ctx.new_page()
   req=[]
   def mock(r):
    if r.request.url=='https://tpna-uat.example/':
     r.fulfill(status=200,content_type='text/html; charset=utf-8',body=(base/'form.html').read_text())
    elif r.request.url=='https://tpna-uat.example/register' and r.request.method=='POST':
     req.append(1);r.fulfill(status=200,body='{"ok":true}',content_type='application/json')
    else:r.abort()
   pg.route('**/*',mock)
   hits=[]
   for frac in [.1,.5,.9]:
    pg.goto('https://tpna-uat.example/');req.clear()
    if build==184:pg.evaluate('document.body.className="broken"')
    pg.fill('#person','Demo');pg.fill('#email','qa@example.test')
    pg.evaluate('document.fonts.ready')
    data=pg.evaluate('''fraction=>{
    const box=document.querySelector('#submit').getBoundingClientRect(),help=document.querySelector('#help').getBoundingClientRect()
    const x=box.left+box.width*fraction,y=box.top+box.height*.5
    const area=Math.max(0,Math.min(box.right,help.right)-Math.max(box.left,help.left))*Math.max(0,Math.min(box.bottom,help.bottom)-Math.max(box.top,help.top))
    return [x,y,document.elementFromPoint(x,y)?.id,+(100*area/(box.width*box.height)).toFixed(1),[box.left,box.right,help.left,help.right]]}''',frac)
    x,y,target,area,edges=data
    pg.mouse.click(x,y);pg.wait_for_function("document.querySelector('output').textContent!==''",timeout=1000)
    out=pg.locator('output').text_content()
    hits.append([frac,x,y,target,out,len(req)])
   print(build,w,area,edges,[(o[3],o[-1]) for o in hits]);a.append(dict(build=build,width=w,height=h,overlap=area,edges=edges,hits=hits))
   ctx.close()
 print('Chromium',b.version)
 b.close()
print(json.dumps(a,indent=2))
