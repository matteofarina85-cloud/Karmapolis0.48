# scene di gioco vero: python3 storie.py mondo scena1,scena2 [prova]   (mondo: mil | casa | borgo)
import sys,os,json,subprocess,time
sys.path.insert(0,'/tmp/mil'); M=sys.argv[1]; NN=sys.argv[2].split(','); PROVA=len(sys.argv)>3
os.environ['PAG']='vero.html?liv='+('2' if PROVA else '4'); os.environ['DPR']='1' if PROVA else '1.6875'; os.environ['INI']=open('/home/claude/trailer/orologio.js').read()+"try{localStorage.setItem('karmapolis_prog',JSON.stringify({xp:0,lv:20,st:{bk:20,mil:0},gr:true}));localStorage.setItem('karmapolis_coach',JSON.stringify({casaFirst:1,vcFirst:1,taxiFirst:1}));localStorage.setItem('karmapolis_animali',JSON.stringify({cane:{m:'miele',n:'Argo'},gatto:{m:'rosso',n:'Micio'}}));localStorage.setItem('karmapolis_tutorial','1');}catch(e){}"
from base import *
U='/home/claude/trailer/storie'; os.makedirs(U,exist_ok=True)
with sync_playwright() as p:
    b,pg,e=start(p,854,480,touch=True); logs=[]; pg.on('console',lambda m:logs.append(m.text[:160]) if m.type in('warning','error') and 'GL Driver' not in m.text else None); pg.wait_for_timeout(2000)
    if os.environ.get('MODO'): pg.evaluate("m=>__ev('MODE.sel.mil=\"'+m+'\";0')",os.environ['MODO'])
    if M=='mil': milan(pg)
    if M=='casa': pg.evaluate("()=>{ __ev('FIRST.done=true;PNAME.v=PNAME.v||\"Teo\";0'); document.querySelectorAll('.menuov').forEach(e=>e.hidden=true); }"); pg.wait_for_timeout(6000)
    pg.add_style_tag(content="#fps,#trCard,#msg,#phoneToast,#coachTip,#coachRing,#coachArrow{opacity:0!important;pointer-events:none!important}#dito{position:fixed;z-index:99999;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:rgba(255,255,255,.55);border:3px solid #fff;box-shadow:0 0 0 2px rgba(42,34,51,.5);pointer-events:none;display:none}")
    exec(open('/home/claude/trailer/congela.py').read())
    for f in ('pilota.js','storie.js'): pg.evaluate("s=>{ __ev(s); }",open('/home/claude/trailer/'+f).read())
    pg.evaluate("()=>__ev('TVHINT.seen=true;PEZ.v=Object.keys(PEZZI);bancoVia();0')")
    for N in NN:
        pg.evaluate("n=>{ window.__T=0; window.__ditoT=-9; __via(n); }",N); out=f'{U}/{N}'; q=None; fs=[]; n=0; h=0; t0=time.time()
        if not PROVA: q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=1920:1080:flags=lanczos','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p',out+'.tmp.mp4'],stdin=subprocess.PIPE)
        pg.evaluate("()=>{ window.__noR=true; __passo(33.3333); window.__noR=false; window.__T=0; }")
        while n<30*150:
            if pg.evaluate("()=>{ if(!window.__nasc) return false; window.__noR=true; const t=window.__T; let i=0; while(window.__nasc&&window.__RS.S&&i++<600) __passo(33.3333); window.__noR=false; window.__T=t; return true; }"): h+=1
            if h>60: break
            foto=not PROVA or n%45==0
            fine=pg.evaluate("b=>{ window.__noR=!b; __passo(33.3333); window.__noR=false; return !window.__RS.S; }",foto); n+=1
            if fine: break
            if pg.evaluate("()=>window.__nasc"): continue
            if foto:
                im=pg.screenshot(type='jpeg',quality=93 if not PROVA else 70)
                if q: q.stdin.write(im)
                else: open(f'/tmp/sp_{len(fs):03d}.jpg','wb').write(im); fs.append(1)
            if n%150==0 and q: print(N,n,round(time.time()-t0),'s',flush=True)
        L=pg.evaluate("()=>window.__RS.log")
        json.dump(L,open(out+('_prova' if PROVA else '')+'.json','w'),ensure_ascii=False)
        if q: q.stdin.close(); q.wait(); os.rename(out+'.tmp.mp4',out+'.mp4')
        else: subprocess.run(f"ffmpeg -y -loglevel error -framerate 1 -i /tmp/sp_%03d.jpg -frames:v 1 -vf 'scale=330:-2,tile=6x{max(1,-(-len(fs)//6))}' -update 1 {out}_prova.jpg; rm -f /tmp/sp_*.jpg",shell=True)
        print('SCENA',N,'secondi',round(n/30,1),'in',round(time.time()-t0),'s',L,logs[-3:],flush=True); logs.clear()
    print(e[-2:]); b.close()
