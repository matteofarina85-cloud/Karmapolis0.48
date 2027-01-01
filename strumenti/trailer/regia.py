# set del trailer: il gioco va avanti di 1/30 s a fotogramma, orologi finti, grafica Massima, 1080x1920
import sys,os,subprocess,time,io
sys.path.insert(0,'/tmp/mil'); os.environ['PAG']='film.html?liv=4'; os.environ['DPR']='1'
os.environ['INI']="""(()=>{ const P=performance.now.bind(performance), D=Date.now; window.__vt=null; performance.now=()=>window.__vt==null?P():window.__vt; Date.now=()=>window.__vt==null?D():window.__vd0+window.__vt; const R=window.requestAnimationFrame.bind(window); window.__q=[]; window.requestAnimationFrame=f=>{ if(window.__vt==null) return R(f); window.__q.push(f); return 1; };
window.__gela=()=>{ window.__vd0=D()-P(); window.__vt=P(); }; window.__passo=(ms)=>{ window.__vt+=ms; const q=window.__q; window.__q=[]; for(const f of q) try{ f(window.__vt); }catch(e){ console.warn(e); } }; })();"""
from base import *
def ev(pg,c): return pg.evaluate("c=>{ const r=__ev(c); return typeof r==='object'&&r?JSON.parse(JSON.stringify(r,(k,v)=>typeof v==='number'?+v.toFixed(3):v)):r; }",c)
def apri(p,W=1080,H=1920,mil=True):
    b,pg,e=start(p,W,H); 
    if mil: milan(pg)
    pg.evaluate("()=>{ const st=document.createElement('style'); st.textContent='body>*:not(canvas){visibility:hidden!important}body>* *{visibility:hidden!important}canvas#c{visibility:visible!important}'; document.head.append(st); }")
    ev(pg,"{ const o=renderer.render.bind(renderer); window.__cam=null; renderer.render=(s,c)=>{ if(c===camera&&window.__cam){ window.__cam(camera); camera.updateProjectionMatrix(); camera.updateMatrixWorld(); } return o(s,c); }; adaptRes=()=>{}; } 0") if False else ev(pg,"{ const o=renderer.render.bind(renderer); window.__cam=null; renderer.render=(s,c)=>{ if(c===camera&&window.__cam){ window.__cam(camera); camera.updateProjectionMatrix(); camera.updateMatrixWorld(); } return o(s,c); }; } 0")
    return b,pg,e
def foto(pg,f): pg.screenshot(path=f,type='jpeg',quality=92)
