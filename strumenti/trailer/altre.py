def s_mappa():
    ev(pg,"{ __pulA(); window.__V=null; window.__E=null; if(player.veh) try{ exit(); }catch(e){} player.pos.set(1384,0.15,-262); mapOpen(); const s0=MAPV.s, x0=MAPV.cx, z0=MAPV.cz; __tec=(t,dt)=>{ const k=1.35+Math.min(1,t/2)**1.3*1.9; MAPV.s=s0*k; MAPV.cx=x0+(10-x0)*Math.min(1,t/1.5); MAPV.cz=z0+(60-z0)*Math.min(1,t/1.5); try{ mapDraw(); }catch(e){} }; 0 }")
    pg.evaluate("()=>{ const s=document.createElement('style'); s.id='mostraMappa'; s.textContent='#milMap,#milMap *{visibility:visible!important}#milMap .mmHint,#milMap button,#milMap .mmCard{visibility:hidden!important}'; document.head.append(s); }")
    passi(10); pg.wait_for_timeout(800); T0()
SC['mappa']=(s_mappa,4)
def s_libera():
    try: ev(pg,"mapClose(); 0")
    except Exception as e: print(e)
    pg.evaluate("()=>{ const s=document.getElementById('mostraMappa'); if(s) s.remove(); }")
    giocatore(1384,-275,0,False); cam(1370,5,-240,1386,2.6,-245); passi(100); scalda(3); passi(20)
    ev(pg,"{ "+PERS+""" window.__fuoco=[1380,-245]; __pulA(); window.__via=[1380,-245,14]; const ic=['💢','💧','❗','💬'], kd=['nervo','soli','ansia','gossip'], cl=['Yelling','Sad Idle','Terrified','Talking']; __att(D,1381,-244.5,-Math.PI/2,{clip:null}); window.__mal=[]; for(let i=0;i<9;i++){ const a=i/9*6.283+0.2, r=3.1+(i%3)*1.7; __mal.push(__att(avRandom(40+i*3),1381+Math.cos(a)*r,-244.5+Math.sin(a)*r,-Math.PI/2+(i%3-1)*0.5,{clip:cl[i%4],ic:ic[i%4],kd:kd[i%4],rr:r})); }
     window.__gr=v=>{ for(let f=0;f<4;f++) for(let c=0;c<GF[f].length;c++) GF[f][c]=f===0?v:0; }; __gr(0);
     __tec=(t,dt)=>{ const R=Math.max(0,(t-0.9))*9; if(t>0.85&&!window.__br){ window.__br=1; __A[0].clip='Waving'; } for(const q of __mal){ const a=__A[q]; if(a.ic!=='💛'&&R>a.rr){ a.ic='💛'; a.clip=['Clapping','Waving','Salsa Dancing'][q%3]; ptcCura(a.x,0.15,a.z,a.kd); ptcCura(a.x,0.15,a.z,a.kd); } } }; window.__br=0; } 0""")
    camjs("c.fov=(56-T*2)*F; c.position.set(1369.5-T*0.5,5.4+T*0.5,-240.5); c.lookAt(1386,2.6,-245.5);"); pg.evaluate("()=>{ window.__t0=window.__tec; window.__tec=null; }"); passi(25); pg.evaluate("()=>{ window.__tec=window.__t0; window.__br=0; }"); T0()
SC['libera']=(s_libera,3)
