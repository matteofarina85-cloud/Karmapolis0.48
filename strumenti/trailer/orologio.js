// orologio finto completo: fotogrammi, tempo, setTimeout/setInterval e animazioni CSS vanno tutti avanti insieme, un fotogramma alla volta
(()=>{ const P=performance.now.bind(performance), D=Date.now, rT=window.setTimeout.bind(window), rI=window.setInterval.bind(window), cT=window.clearTimeout.bind(window), cI=window.clearInterval.bind(window), R=window.requestAnimationFrame.bind(window);
 window.__vt=null; performance.now=()=>window.__vt==null?P():window.__vt; Date.now=()=>window.__vt==null?D():window.__vd0+window.__vt; window.__q=[]; const Tm=new Map(); let id=1e7;
 window.requestAnimationFrame=f=>{ if(window.__vt==null) return R(f); window.__q.push(f); return 1; };
 const add=(f,ms,a,rip)=>{ const k=++id; Tm.set(k,{f,a,t:(window.__vt??P())+Math.max(1,+ms||0),rip:rip?Math.max(16,+ms||16):0}); return k; };
 window.setTimeout=(f,ms,...a)=>{ if(window.__vt==null){ const k=++id; const r=rT(()=>{ if(!Tm.has(k)) return; Tm.delete(k); f(...a); },ms); Tm.set(k,{f,a,t:P()+(+ms||0),rip:0,r}); return k; } return add(f,ms,a,false); };
 window.setInterval=(f,ms,...a)=>{ const k=add(f,ms,a,true), o=Tm.get(k); if(window.__vt==null) o.r=rI(()=>{ if(window.__vt==null&&Tm.has(k)) f(...a); },ms); return k; };
 window.clearTimeout=window.clearInterval=k=>{ const o=Tm.get(k); if(o){ if(o.r){ cT(o.r); cI(o.r); } Tm.delete(k); } else { cT(k); cI(k); } };
 window.__gela=()=>{ if(window.__vt!=null) return; window.__vd0=D()-P(); window.__vt=P(); for(const o of Tm.values()){ if(o.r&&!o.rip){ cT(o.r); o.r=null; } if(o.rip) o.t=window.__vt+o.rip; } };
 window.__passo=ms=>{ const v=window.__vt+=ms; let g=0; for(;;){ let b=null,bk; for(const [k,o] of Tm) if(o.t<=v&&(!b||o.t<b.t)){ b=o; bk=k; } if(!b||++g>400) break; if(b.rip) b.t=Math.max(b.t+b.rip,v-b.rip); else Tm.delete(bk); try{ b.f(...b.a); }catch(e){ console.warn('timer',e); } }
  const q=window.__q; window.__q=[]; for(const f of q) try{ f(v); }catch(e){ console.warn(e); }
  for(const a of document.getAnimations()){ if(a.__t0===undefined){ a.__t0=v; try{ a.pause(); }catch(e){} } try{ const E=a.effect.getComputedTiming(), c=v-a.__t0; if(c>=E.endTime) a.finish(); else a.currentTime=c; }catch(e){ try{ a.currentTime=v-a.__t0; }catch(_){} } } }; })();
