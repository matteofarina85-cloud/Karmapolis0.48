# gira un capitolo del tutorial col gioco vero: python3 tutorial.py capitolo(0-8) [prova]
import sys,os,json,subprocess,time
sys.path.insert(0,'/tmp/mil'); K=int(sys.argv[1]); PROVA=len(sys.argv)>2
os.environ['PAG']='vero.html?liv='+('2' if PROVA else '4'); os.environ['DPR']='1' if PROVA else '1.6875'; os.environ['INI']=open('/home/claude/trailer/orologio.js').read()
from base import *
U='/home/claude/trailer/tutorial'; os.makedirs(U,exist_ok=True)
with sync_playwright() as p:
    b,pg,e=start(p,854,480,touch=True); logs=[]; pg.on('console',lambda m:logs.append(m.text[:160]) if m.type in('warning','error') and 'GL Driver' not in m.text else None); pg.wait_for_timeout(2000)
    pg.add_style_tag(content="#fps,#trCard,#trRing,#trFin,#trBub,#trArrow,#msg{opacity:0!important;pointer-events:none!important}#dito{position:fixed;z-index:99999;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:rgba(255,255,255,.55);border:3px solid #fff;box-shadow:0 0 0 2px rgba(42,34,51,.5);pointer-events:none;display:none}")
    pg.evaluate("k=>__ev('trainStart('+k+')')",K)
    for i in range(200):
        if pg.evaluate("()=>__ev('TR.on&&!TR.prep&&!TCUR.on&&TR.step>=0')"): break
        pg.wait_for_timeout(1000)
    pg.wait_for_timeout(1500); pg.evaluate("""()=>{ const d=document.createElement('div'); d.id='dito'; document.body.appendChild(d); window.__T=0; window.__ditoT=-9; __gela(); window.__noR=false; __ev('{ const o=renderer.render; renderer.render=function(s,c){ if(window.__noR&&c===camera) return; return o.call(renderer,s,c); }; } 0');
      const p0=window.__passo; window.__passo=ms=>{ window.__T+=ms/1000; __ev('{ dayT=24; MFOG.k=0; MFOG.phase="off"; MFOG.next=1e9; W.next=1e9; W.rain=0; W.wet=0; } 0'); try{ window.__pil(window.__T,ms/1000); }catch(e){ console.warn('pilota',e.stack); } const q=window.__T-window.__ditoT; d.style.display=q>=0&&q<.5?'block':'none'; d.style.transform='scale('+(1.25-Math.min(1,q/.14)*.35+Math.max(0,q-.3)*1.6)+')'; d.style.opacity=q<.3?1:Math.max(0,1-(q-.3)/.2); p0(ms); const P=window.__PI.posa; if(P) __ev('{ const v=player.veh, P=window.__PI.posa; if(v){ v.x=P[0]; v.z=P[1]; v.yaw=P[2]; v.pitch=v.pv=0; } } 0'); }; }""")
    pg.evaluate("()=>__ev('TRD.arrow.style.opacity=0;if(!MIL.on&&TR.ph&&TR.ph.n.includes(\"automobile\"))trNoTraffic(true);0')")
    if not PROVA: pg.set_default_timeout(400000)
    js=open('/home/claude/trailer/pilota.js').read(); pg.evaluate("s=>{ __ev(s); }",js)
    out=f'{U}/t{K+1}'+('_prova' if PROVA else ''); q=None; fs=[]; n=0; fine=0; t0=time.time()
    if not PROVA: q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=1920:1080:flags=lanczos','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p',out+'.tmp.mp4'],stdin=subprocess.PIPE)
    while n<30*150:
        foto=not PROVA or n%45==0
        pg.evaluate("b=>{ window.__noR=!b; __passo(33.3333); window.__noR=false; }",foto); n+=1
        if foto:
            im=pg.screenshot(type='jpeg',quality=93 if not PROVA else 70)
            if q: q.stdin.write(im)
            else: open(f'/tmp/tp_{len(fs):03d}.jpg','wb').write(im); fs.append(f'/tmp/tp_{len(fs):03d}.jpg')
        if n%150==0: print('fotogrammi',n,round(time.time()-t0),'s',flush=True)
        if n%3==0 and pg.evaluate("()=>__ev('TR.phEnd||!TR.on')"):
            fine+=1
            if fine>=1: break
    L=pg.evaluate("()=>window.__PI.log"); json.dump(L,open(out+'.json','w'),ensure_ascii=False)
    if q: q.stdin.close(); q.wait(); os.rename(out+'.tmp.mp4',out+'.mp4')
    else: subprocess.run(f"ffmpeg -y -loglevel error -framerate 1 -i /tmp/tp_%03d.jpg -frames:v 1 -vf 'scale=380:-2,tile=5x{max(1,-(-len(fs)//5))}' -update 1 {out}.jpg; rm -f /tmp/tp_*.jpg",shell=True)
    print('capitolo',K+1,'secondi',round(n/30,1),'in',round(time.time()-t0),'s'); [print('  ',x) for x in L]; print(e[-2:],[l for l in logs if 'pilota' in l or 'dito' in l][:4]); b.close()
