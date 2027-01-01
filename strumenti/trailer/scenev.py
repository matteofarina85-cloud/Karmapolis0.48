VS={}
CAMMINA="""(opz)=>{ const n=opz.n; window.__st=0; window.D0=()=>__ev('Math.hypot(PEDS['+n+'].x-player.pos.x,PEDS['+n+'].z-player.pos.z)'); const K={nervo:'#c_joke',soli:'#c_listen',ansia:'#c_breathe',gossip:'#c_truth'};
 window.__az=(t,dt)=>{ const p=__ev('(()=>{ const p=PEDS['+n+']; return [p.x,p.z,p.kind||""]; })()'); if(window.__st===0){ const D=__verso(p[0],p[1],D0()>4?0.95:0.6); if(D<1.9){ __lascia(); window.__st=1; window.__ts=t; } } else if(window.__st===1&&t-window.__ts>(opz.a||.7)&&!document.getElementById('talkCard').hidden){ __tocca(K[p[2]]||'#c_truth'); window.__st=2; window.__ts=t; } else if(window.__st===2&&opz.candy&&t-window.__ts>1.5){ __tocca('#candy'); window.__st=3; } }; }"""
def vicino(d0,d1,tipo=None):
    return ev(pg,f"(()=>{{ let b=null,bd=1e9; PEDS.forEach((p,i)=>{{ if(!p.kind||p.gone||p.good>0||!p.g||!p.g.visible||{json_(tipo)}&&p.kind!=={json_(tipo)}) return; const d=Math.hypot(p.x-player.pos.x,p.z-player.pos.z); if(d>{d0}&&d<{d1}&&d<bd){{ bd=d; b=i; }} }}); return b; }})()")
import json as _j
def json_(x): return 'null' if x is None else _j.dumps(x)
def vai(x,z): ev(pg,f"{{ if(player.veh) try{{ player.veh.speed=0; exit(); }}catch(e){{}} player.pos.set({x},0.15,{z}); player.moveTo=null; holder.position.copy(player.pos); BOTS.list.forEach((b,i)=>{{ b.x={x}-2-i*1.3; b.z={z}+1.5+i; b.car=null; b.path=null; b.h.g.position.set(b.x,0.15,b.z); }}); }} 0")
def scalda(sec):
    pg.evaluate("()=>{ window.__vt=null; const q=window.__q; window.__q=[]; for(const f of q) requestAnimationFrame(f); }"); pg.wait_for_timeout(int(sec*1000)); pg.evaluate("()=>__gela()"); pg.wait_for_timeout(400)
def s_vcura():
    pg.evaluate("()=>{ window.__az=null; __lascia(); }"); vai(1372,-240); passi(50); scalda(4); passi(5); n=vicino(5,40); print('malato',n,ev(pg,f"[PEDS[{n}].kind,PEDS[{n}].x,PEDS[{n}].z,player.pos.x,player.pos.z]")); pg.evaluate(CAMMINA,dict(n=n,candy=True)); pg.evaluate("()=>{ window.__T=0; }")
VS['v_cura']=(s_vcura,7)
def s_vfoc():
    ev(pg,'{ loseCops(); WANT.level=0; WANT.aggro=false; HELI.on=false; for(const c of [...POLICE]) removeCop(c); alarmEl.hidden=true; SEG.k=null; } 0'); pg.evaluate("()=>{ window.__az=null; __ev('{ SEG.k=null; } 0'); __lascia(); try{ __ev('mapClose()'); }catch(e){} }")
    c=ev(pg,"(()=>{ const S=PEDS.map((p,i)=>[p,i]).filter(([p])=>p.kind&&!p.gone); let b=null,bm=-1; for(const [p,i] of S){ if(milHit(p.x-7,p.z,1.2)||milHit(p.x-3.5,p.z,1)) continue; const n=S.filter(([q])=>Math.hypot(q.x-p.x,q.z-p.z)<18).length; if(n>bm){ bm=n; b=i; } } return [PEDS[b].x,PEDS[b].z,b,bm]; })()"); print('foc',c)
    vai(c[0]-7,c[1]); passi(30); scalda(4); passi(3); n=vicino(4,60); pg.evaluate(CAMMINA,dict(n=n if n is not None else c[2],a=.3)); pg.evaluate("()=>{ window.__T=0; }")
VS['v_foc']=(s_vfoc,4)
def s_vmappa():
    pg.evaluate("""()=>{ __lascia(); window.__m=0; window.__az=(t)=>{ if(t>.4&&window.__m===0){ window.__m=1; __tocca('.fpMap',()=>__ev('mapOpen()')); } if(t>2.3&&window.__m===1){ window.__m=2; const c=document.querySelector('#milMap canvas').getBoundingClientRect(), p=__ev('(()=>{ const L=mapFoci().filter(q=>Math.hypot(focX(q)-player.pos.x,focZ(q)-player.pos.z)>80); const q=L[0]||mapFoci()[0]; return mapW2S(focX(q),focZ(q)); })()'); const d=document.getElementById('dito'); d.style.left=(c.left+p[0])+'px'; d.style.top=(c.top+p[1])+'px'; window.__ditoT=t; __ev('{ MAPV.hits=[]; } 0'); __ev('mapTap('+p[0]+','+p[1]+')'); } }; window.__T=0; }""")
VS['v_mappa']=(s_vmappa,4.2)
AUTO=open('/home/claude/trailer/auto1.py').read().split('window.__metti=')[1].split(' } } 0"""')[0]
def auto_(i,u):
    try: ev(pg,"{ mapClose(); } 0")
    except Exception as x: print(x)
    a="{ const v=veh.find(q=>q.name==='auto'); HOME.carOut=true; HOME.fuel=100; window.__V=v; window.__tec=null; ammacca=()=>{}; incidente=()=>{}; trafficKnock=()=>{}; crash=()=>{}; transitHit=()=>false; window.__metti="+AUTO.replace('const e=MLIFE.edges[i]','let e=MLIFE.edges[i]').split('if(!player.veh)')[0].replace('__tec=(t,dt)','window.__tec=(t,dt)')+f" __metti({i},{u}); if(!player.veh) enter(v); __metti({i},{u}); try{{ repair(window.__V); }}catch(e){{}} window.__guida(0); }} 0"
    ev(pg,a)
    pg.evaluate("""()=>{ __lascia(); window.__az=(t,dt)=>{ __ev('{ if(window.__tec) window.__tec('+t+','+dt+'); const V=window.__V; for(const c of MLIFE.cars) if(c.m&&(Math.hypot(c.x-V.x,c.z-V.z)<8||(WANT.level>0||c.e===window.__E)&&Math.hypot(c.x-V.x,c.z-V.z)<60)) c.m.visible=false; V.damage=0; V.flat=false; for(const q of [V.deform].flat()) if(q&&q.reset) q.reset(); } 0'); const s=__ev('window.__V.steer'); const x=Math.max(-.6,Math.min(.6,-s*2.2)); __ev('{ const r=joy.getBoundingClientRect(), R=r.width/2-12; knob.style.transform="translate("+('+x+'*R)+"px,"+(-R*.8)+"px)"; } 0'); }; }"""); passi(30); scalda(5); passi(30)
def s_vauto():
    ev(pg,'{ loseCops(); WANT.level=0; WANT.aggro=false; HELI.on=false; for(const c of [...POLICE]) removeCop(c); alarmEl.hidden=true; SEG.k=null; } 0'); auto_(56,0.2); ev(pg,"{ SEG.k=null; window.__guida(15); { const v=window.__V, A=Math.atan2(v.z+250,v.x-1400)*180/Math.PI; TRANSIT.list.filter(t=>t.kind==='tram').forEach((t,i)=>{ t.a=A+130+i*32; t.dwell=0; }); } } 0"); passi(20); pg.evaluate("()=>{ window.__T=0; }")
VS['v_auto']=(s_vauto,4.6)
def s_vpol():
    auto_(70,0.2); ev(pg,"""{ for(const c of [...POLICE]) removeCop(c); window.__G=[]; for(const [d,l] of [[8.4,-0.5],[13,0.7],[-9.5,-0.7]]){ const v=window.__V; const c=spawnCop(v.x-Math.sin(v.yaw)*d,v.z-Math.cos(v.yaw)*d,v.yaw)||POLICE[POLICE.length-1]; c.state='chase'; __G.push([c,d,l]); } puff=()=>{}; WANT.level=4; SEG.k=null; HELI.visto=false; wantedUp('La polizia ti ha visto!');
      const gp=vel=>{ window.__guida(vel); const h=window.__tec; window.__tec=(t,dt)=>{ h(t,dt); const v=window.__V; for(const [c,d,l] of __G){ const e=window.__E, u=window.__U-d/e.L, p=mEdgePos(e,u), y=Math.atan2(p.hx,p.hz), w=Math.sin(t*2.6+d)*0.35; c.x=p.x+Math.cos(y)*(l*0.5+w); c.z=p.z-Math.sin(y)*(l*0.5+w); c.yaw=y; c.speed=vel; c.state='chase'; const g=c.g; if(g){ g.visible=true; g.position.x=c.x; g.position.z=c.z; g.rotation.y=c.yaw; } } }; }; gp(17); } 0"""); passi(25); pg.evaluate("()=>{ window.__T=0; }")
VS['v_polizia']=(s_vpol,6)
