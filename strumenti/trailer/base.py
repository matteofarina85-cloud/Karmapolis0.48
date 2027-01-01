import sys,os
from playwright.sync_api import sync_playwright
D="window.__dbg"
def start(p,w=1000,h=640,touch=False,dev=False,br=None):
    b=br or p.chromium.launch(executable_path='/usr/bin/google-chrome',args=(['--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream'] if os.environ.get('MIC') else [])+['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    cx=b.new_context(viewport={"width":w,"height":h},has_touch=touch,is_mobile=touch,device_scale_factor=float(os.environ.get('DPR','1'))); pg=cx.new_page(); pg.set_default_timeout(400000); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)+' '+(e.stack or '')[:300]))
    pg.route('**/cdn.jsdelivr.net/npm/three@0.160.0/**',lambda r:r.fulfill(path='/home/claude/sim/node_modules/three/'+r.request.url.split('three@0.160.0/')[1],content_type='application/javascript')); pg.route('**/fonts.g*/**',lambda r:r.abort())
    pg.add_init_script("window.__noafk=!window.__afkTest; try{localStorage.setItem('karmapolis_lingua','"+os.environ.get('LING','it')+"'); localStorage.setItem('karmapolis_name','Teo'); localStorage.setItem('karmapolis_modo',JSON.stringify({bk:'coop',mil:'sfida',size:4}))}catch(e){}")
    if os.environ.get('INI'): pg.add_init_script(os.environ['INI'])
    pg.route('**/npm/peerjs@1.5.4/**',lambda r:r.fulfill(path='/tmp/pj/node_modules/peerjs/dist/peerjs.min.js',content_type='application/javascript'))
    pg.goto('http://localhost:8765/'+os.environ.get('PAG','index.html')); pg.wait_for_function('window.__ready===true',timeout=200000); pg.click('#newsGo'); pg.wait_for_timeout(500); return b,pg,errs
def milan(pg):
    pg.evaluate(D+".LV.best=15; "+D+".PG.gr=true;"); pg.evaluate(D+".askExit()"); pg.wait_for_timeout(500)
    pg.evaluate("(()=>{document.getElementById('exCityMil').click(); document.getElementById((window.__auto?'exAuto':'exFoot')).click(); const g=document.getElementById('exGo'); for(let i=0;i<3&&!/VIA|GO!/.test(g.textContent);i++) g.click(); g.click();})()"); pg.wait_for_function(D+".MIL.on===true",timeout=90000); pg.wait_for_timeout(30000)
    pg.evaluate("(()=>{const d=window.__dbg; clearInterval(d.OVW.t); d.OVW.on=false; d.DRONE.on=false; const oc=document.getElementById('ovwCount'); if(oc) oc.hidden=true; })()"); pg.wait_for_timeout(8000)
