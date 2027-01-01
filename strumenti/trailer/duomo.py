# scene in piazza del Duomo. Ogni scena: prepara + durata. F = fattore di campo per il formato orizzontale
SC={}
PERS="""const D={...AVC_DEF,um:1}, C=s=>avDecode(s), Ale=LOOKS[1].av, Ous=LOOKS[2].av, Giu=(BOTS.list[1]&&BOTS.list[1].cfg)||avRandom(7);"""
def s_cura():
    giocatore(1384,-275,0,False); cam(1378,1.5,-250,1384,1.3,-250); passi(100); scalda(3); passi(20)
    ev(pg,"{ "+PERS+""" window.__fuoco=[1380,-245]; __pulA(); window.__via=[1384,-250,40]; const io=__att(D,1384,-251.0,0,{clip:'Talking'}), lui=__att(avRandom(12),1384,-249.1,Math.PI,{clip:'Yelling',ic:'💢'}); window.__fatto=0;
     __tec=(t,dt)=>{ const a=__A[lui], b=__A[io]; if(t>0.8&&!window.__fatto){ window.__fatto=1; ptcCura(a.x,0.15,a.z,'nervo'); ptcCura(a.x,0.15,a.z,'nervo'); a.ic='💛'; a.clip='Clapping'; b.clip='Clapping'; } }; } 0""")
    camjs("const a=-0.3+T*0.14; c.fov=40*F; c.position.set(1384-Math.cos(a)*6.6,1.5,-250.05+Math.sin(a)*6.6); c.lookAt(1384,1.35,-250.05);")
    passi(40); pg.evaluate("()=>{window.__fatto=0; __A[1].ic='💢'; __A[1].clip='Yelling'; __A[0].clip='Talking';}"); T0(); passi(14); T0(); pg.evaluate("()=>{window.__fatto=0; __A[1].ic='💢';}")
SC['cura']=(s_cura,3.4)
def s_eroi():
    giocatore(1384,-262,0,False); cam(1375,1,-242,1390,3,-242); scalda(3)
    ev(pg,"{ "+PERS+""" window.__fuoco=[1380,-245]; __pulA(); window.__via=[1378,-242,26]; const L=[[D,-0.42],[LOOKS[1].av,-1.12],[LOOKS[2].av,0.38],[LOOKS[3].av,1.02]]; L.forEach(([c,z],i)=>__att(c,1384+(i%2)*1.1,-242+z,-Math.PI/2,{v:1.35})); } 0""")
    camjs("c.fov=40*F; c.position.set(1375.9-T*0.95,1.0,-242.2+T*0.05); c.lookAt(1390,1.75,-242);"); passi(30)
SC['eroi']=(s_eroi,4)
def s_squadra():
    giocatore(1384,-275,0,False); cam(1374,1.5,-243,1390,3,-243); passi(100); scalda(3); passi(20)
    ev(pg,"{ "+PERS+""" window.__fuoco=[1380,-245]; __pulA(); window.__via=[1384,-250,26]; [[D,0],[LOOKS[1].av,1.05],[LOOKS[2].av,2.05],[LOOKS[3].av,3.05]].forEach(([c,z],i)=>__att(c,1380+(i%2)*1.1,-262-z,0.0,{v:5.2})); const ic=['💢','💧','❗','💬'], kd=['nervo','soli','ansia','gossip'], cl=['Yelling','Sad Idle','Terrified','Talking']; window.__mal=[]; for(let i=0;i<4;i++) __mal.push(__att(avRandom(20+i*3),1381.9+(i%2)*1.5,-256.5+i*3.0,-Math.PI/2,{clip:cl[i],ic:ic[i],kd:kd[i]})); 
     __tec=(t,dt)=>{ for(const q of __mal){ const a=__A[q]; if(a.ic!=='💛'&&__A[0].z>a.z-0.6){ a.ic='💛'; a.clip='Clapping'; ptcCura(a.x,0.15,a.z,a.kd); ptcCura(a.x,0.15,a.z,a.kd); } } }; } 0""")
    camjs("const A=__ev('__A.slice(0,4).map(a=>a.z)'), z=(Math.max(...A)+Math.min(...A))/2; c.fov=56*F; c.position.set(1374.5,1.45,z+0.4); c.lookAt(1380.5,1.5,z+0.15);"); passi(8)
SC['squadra']=(s_squadra,2.8)
def s_leo():
    giocatore(1384,-275,0,False); cam(1374,1.5,-243,1390,3,-243); passi(100); scalda(3); passi(20)
    ev(pg,"{ "+PERS+""" window.__fuoco=[1380,-245]; __pulA(); window.__via=[1376,-246,16]; __att(C(LEO.code),1377,-246,-Math.PI/2,{clip:'Angry Gesture',ic:'😠'}); const V=[[1380.2,-248.6],[1381.2,-244.2],[1383.2,-246.9]]; V.forEach((p,i)=>__att(avRandom(31+i),p[0],p[1],-Math.PI/2+(i-1)*0.5,{clip:['Shake Fist','Yelling','Angry Gesture'][i],ic:'💢'})); } 0""")
    camjs("c.fov=(36-T*1.5)*F; c.position.set(1372.0+T*0.2,0.9,-246.9); c.lookAt(1377.6,1.5,-245.9);"); passi(30)
SC['leo']=(s_leo,2.8)
def s_carlo():
    giocatore(1384,-275,0,False); cam(1374,1.5,-243,1390,3,-243); passi(100); scalda(3); passi(20)
    ev(pg,"{ "+PERS+""" window.__fuoco=[1380,-245]; __pulA(); window.__via=[1380,-242,26]; const n=__att(C(CARLO.code),1388,-240.5,-Math.PI/2-0.12,{v:0.0}); carloMake(); const d=CARLO.deck.clone(true); d.visible=true; d.traverse(o=>o.visible=true); __A[n].g.add(d); d.position.y=0; __A[n].y=0.28; d.position.y=-0.13; __A[n].clip='Waving'; window.__cv=6.2; __tec=(t,dt)=>{ const a=__A[n]; const v=t<1.15?6.2:Math.max(0,6.2-(t-1.15)*9); a.x+=Math.sin(a.yaw)*v*dt; a.z+=Math.cos(a.yaw)*v*dt; }; } 0""")
    camjs("c.fov=38*F; c.position.set(1374.6,1.0,-243.6); const a=__ev('__A[0]'); c.lookAt(a.x,1.35,a.z);"); pg.evaluate("()=>{ window.__t0=window.__tec; window.__tec=null; }"); passi(20); pg.evaluate("()=>{ window.__tec=window.__t0; }"); T0()
SC['carlo']=(s_carlo,2.6)
def s_antony():
    giocatore(1384,-275,0,False); cam(1374,1.5,-243,1390,3,-243); passi(100); scalda(3); passi(20)
    ev(pg,"{ "+PERS+""" window.__fuoco=[1380,-245]; __pulA(); window.__via=[1376,-252,16]; __att({...C(ANTH.code),tat:6},1377.2,-252.2,-Math.PI/2,{clip:'Pointing'}); } 0""")
    camjs("c.fov=(33-T*1.5)*F; c.position.set(1372.9,1.0+T*0.08,-253.0+T*0.2); c.lookAt(1377.2,1.42,-252.2);"); passi(30)
SC['antony']=(s_antony,2.8)
def s_malati():
    giocatore(1384,-275,0,False); cam(1374,1.5,-243,1390,3,-243); passi(100); scalda(3); passi(20)
    ev(pg,"{ "+PERS+""" window.__fuoco=[1380,-245]; __pulA(); window.__via=[1380,-243,20]; const cl=['Sad Idle','Yelling','Terrified','Standing Arguing','Sad Idle','Nervously Look Around','Angry Gesture'], ic=['💧','💢','❗','💬','💧','❗','💢']; [[1378.6,-243.4],[1380.6,-241.0],[1380.2,-245.4],[1383.0,-242.6],[1384.6,-246.2],[1385.5,-239.8],[1387,-243.6]].forEach((p,i)=>__att(avRandom(60+i*7),p[0],p[1],-Math.PI/2+(i%3-1)*0.5,{clip:cl[i],ic:ic[i]})); } 0""")
    camjs("c.fov=(40-T*1.0)*F; c.position.set(1373.2+T*0.25,1.25,-243.0+T*0.12); c.lookAt(1382,1.55,-243.0);"); passi(40)
SC['malati']=(s_malati,6)
def s_ballo():
    giocatore(1384,-275,0,False); cam(1374,1.5,-243,1390,3,-243); passi(100); scalda(3); passi(20)
    ev(pg,"{ "+PERS+""" window.__fuoco=[1380,-245]; __pulA(); window.__via=[1380,-243,26]; const H=[[D,1379.2,-243.0],[LOOKS[1].av,1380.0,-244.35],[LOOKS[2].av,1380.1,-241.7],[LOOKS[3].av,1382.4,-245.6],[C(CARLO.code),1382.2,-240.6],[{...C(ANTH.code),tat:6},1382.0,-243.9],[C(LEO.code),1382.3,-242.2]]; H.forEach(([c,x,z],i)=>__att(c,x,z,-Math.PI/2+(i%2?0.12:-0.1),{clip:['Salsa Dancing','Clapping','Salsa Dancing','Laughing','Waving','Salsa Dancing','Clapping'][i],k:1+(i%3)*0.06})); for(let i=0;i<12;i++) __att(avRandom(80+i*5),1385+(i%4)*1.6,-250+((i*5)%12)*1.25,-Math.PI/2,{clip:['Clapping','Salsa Dancing','Waving'][i%3],ic:'💛'}); } 0""")
    camjs("c.fov=43*F; const a=-0.10+T*0.022; c.position.set(1380-Math.cos(a)*7.6,1.5+T*0.22,-243+Math.sin(a)*7.6); c.lookAt(1381,1.6+T*0.05,-243);"); passi(50)
SC['ballo']=(s_ballo,6.2)
