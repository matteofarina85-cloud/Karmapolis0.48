import time,subprocess
pg.add_style_tag(content="#fps{display:none!important}#dito{position:fixed;z-index:9999;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:rgba(255,255,255,.55);border:3px solid #fff;box-shadow:0 0 0 2px rgba(42,34,51,.5);pointer-events:none;display:none}")
pg.evaluate("""()=>{ if(window.__vp) return; window.__vp=1; const d=document.createElement('div'); d.id='dito'; document.body.appendChild(d); window.__noR=false; window.__T=0; window.__az=null; window.__ditoT=-9;
 __ev('{ const o=renderer.render; renderer.render=function(s,c){ if(window.__noR&&c===camera) return; return o.call(renderer,s,c); }; } 0');
 const p0=window.__passo; window.__passo=ms=>{ window.__T+=ms/1000; __ev('{ dayT=24; MFOG.k=0; MFOG.phase="off"; MFOG.next=1e9; W.next=1e9; W.rain=0; W.wet=0; } 0'); if(window.__az) window.__az(window.__T,ms/1000); const q=(window.__T-window.__ditoT); d.style.display=q>=0&&q<.45?'block':'none'; d.style.transform='scale('+(1.25-Math.min(1,q/.14)*.35+Math.max(0,q-.25)*1.6)+')'; d.style.opacity=q<.25?1:Math.max(0,1-(q-.25)/.2); p0(ms); };
 window.__tocca=(sel,fn)=>{ const e=document.querySelector(sel), r=e.getBoundingClientRect(); d.style.left=(r.left+r.width/2)+'px'; d.style.top=(r.top+r.height/2)+'px'; window.__ditoT=window.__T; setTimeout(()=>{},0); if(fn) fn(e); else e.click(); };
 window.__leva=(x,y)=>__ev('{ const r=joy.getBoundingClientRect(), R=r.width/2-12; joyMove({clientX:r.left+r.width/2+('+x+')*R,clientY:r.top+r.height/2+('+y+')*R}); } 0'); window.__lascia=()=>__ev('{ input.x=input.y=0; knob.style.transform=""; } 0');
 window.__verso=(tx,tz,f=.8)=>{ const v=__ev('(()=>{ const d=new THREE.Vector3(); camera.getWorldDirection(d); const p=player.veh||player.pos; return [d.x,d.z,p.x,p.z]; })()'), l=Math.hypot(v[0],v[1]), fx=v[0]/l, fz=v[1]/l, dx=tx-v[2], dz=tz-v[3], D=Math.hypot(dx,dz)||1; __leva((dx*-fz+dz*fx)/D*f,-(dx*fx+dz*fz)/D*f); return D; }; }""")
def passi(n): pg.evaluate("n=>{ window.__noR=true; for(let i=0;i<n;i++) __passo(33.3333); window.__noR=false; }",n)
def prova(nome,dur,n=8,w=2000):
    pg.evaluate("()=>{ window.__T=0; window.__ditoT=-9; }"); fs=[]; tot=int(dur*30); ogni=max(1,(tot-1)//(n-1)); j=0
    for i in range(tot):
        b=i%ogni==0 and j<n; pg.evaluate("b=>{ window.__noR=!b; __passo(33.3333); window.__noR=false; }",b)
        if b: f=f'/tmp/vr{j}.jpg'; pg.screenshot(path=f,type='jpeg',quality=85); fs.append(f); j+=1
    subprocess.run("ffmpeg -y -loglevel error "+" ".join('-i '+f for f in fs)+f' -filter_complex "xstack=inputs={len(fs)}:grid=2x{len(fs)//2},scale={w}:-2" -frames:v 1 -update 1 /tmp/{nome}.jpg',shell=True)
def gira(nome,dur):
    import os; pg.evaluate("()=>{ window.__T=0; window.__ditoT=-9; }"); out=f'/home/claude/trailer/vero/{nome}.tmp.mp4'; os.makedirs('/home/claude/trailer/vero',exist_ok=True)
    q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for i in range(int(dur*30)): pg.evaluate("()=>__passo(33.3333)"); q.stdin.write(pg.screenshot(type='jpeg',quality=93))
    q.stdin.close(); q.wait(); os.rename(out,out.replace('.tmp','')); print(nome,'girata')
