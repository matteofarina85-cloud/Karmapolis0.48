import json,math
pg.evaluate("()=>{ window.__nocut=true; }")
ev(pg,r"""{ if(window.__pulA) __pulA(); window.__A=[]; window.__T=0; window.__tec=null;
 window.__pul=()=>{ if(window.__fn){ scene.fog.near=__fn; scene.fog.far=__ff; } for(const o of scene.children) if(o.isSprite&&o.material&&o.material.depthTest===false&&!o.userData.mio) o.visible=false; if(GPIN.g) GPIN.g.visible=false; for(const q of GARWS) if(q.g) q.g.visible=false; for(const q of [ANTH,LEO,CARLO]) if(q.h&&q.h.g) q.h.g.visible=false; beam.visible=false; beamRing.visible=false; for(const x of XBEAMS) if(x&&x.isObject3D) x.visible=false; for(const L of [BOTS.list,RIV.list||[]]) for(const b of L) if(b&&b.h){ b.h.g.traverse(o=>{ if(o.isSprite) o.visible=false; }); if(!b.car&&window.__via) b.h.g.visible=false; } for(const d of (typeof BDOT!=='undefined'&&BDOT.sp)||[]) if(d) d.visible=false; if(window.__via) for(const p of PEDS) if(Math.hypot(p.x-__via[0],p.z-__via[1])<__via[2]){ p.g.visible=false; if(p.icon) p.icon.visible=false; } if(window.__hold===false) holder.visible=false; };
 window.__att=(cfg,x,z,yaw,o={})=>{ const h=makeHuman({av:{...cfg,_hd:1}},null); scene.add(h.g); const a={h,g:h.g,x,z,yaw,v:0,clip:null,ph:Math.random()*6,y:0.15,k:1,...o}; h.g.visible=true; __A.push(a); return __A.length-1; };
 window.__scn=dt=>{ __T+=dt; if(window.__tec) __tec(__T,dt); for(const a of __A){ if(a.via){ a.g.visible=false; if(a.icon) a.icon.visible=false; continue; } a.g.visible=true; a.x+=Math.sin(a.yaw)*a.v*dt; a.z+=Math.cos(a.yaw)*a.v*dt; a.h.actClip=a.clip; a.h.lod=1; if(a.nol!==1){ animHuman(a.h,a.v,dt*a.k,true); } a.g.position.set(a.x,a.y,a.z); a.g.rotation.set(0,a.yaw,0); if(a.posa) a.posa(a.h); if(a.ic!==undefined){ setIcon(a,a.ic); if(a.icon){ a.icon.userData.mio=1; a.icon.scale.multiplyScalar(1); } } } };
 window.__pulA=()=>{ for(const a of __A){ scene.remove(a.g); if(a.icon) scene.remove(a.icon); } __A.length=0; __tec=null; window.__via=null; }; } 0""")
pg.evaluate("()=>{ if(!window.__passo0){ window.__passo0=window.__passo; window.__passo=ms=>{ __ev('0'); window.__scn(ms/1000); window.__passo0(ms); }; } }")
def cam(px,py,pz,tx,ty,tz,fov=62): pg.evaluate("v=>{ window.__cam=c=>{ __pul(); c.near=0.1; c.far=900; c.fov=v[6]; c.up.set(0,1,0); c.position.set(v[0],v[1],v[2]); c.lookAt(v[3],v[4],v[5]); }; }",[px,py,pz,tx,ty,tz,fov])
def camjs(f): pg.evaluate("s=>{ window.__cam=new Function('c','T','__ev','F','__pul(); c.near=0.1; c.far=900; c.up.set(0,1,0);'+s).bind(null); const g=window.__cam; window.__cam=c=>g(c,window.__T,__ev,window.__F||1); }",f)
def passi(n,ms=33.333): pg.evaluate("([n,ms])=>{ window.__noR=true; for(let i=0;i<n;i++) __passo(ms); window.__noR=false; }",[n,ms])
def giocatore(x,z,yaw=0,vis=True): ev(pg,f"{{ window.__hold={str(vis).lower()}; player.pos.set({x},0.15,{z}); player.yaw={yaw}; player.moveTo=null; holder.position.copy(player.pos); holder.rotation.set(0,{yaw},0); holder.visible={str(vis).lower()}; controls.update(); }} 0")
def T0(): pg.evaluate("()=>{ window.__T=0; }")
def unisci(fs,nome,w=2000): subprocess.run("ffmpeg -y -loglevel error "+" ".join('-i '+f for f in fs)+(f" -filter_complex \"hstack=inputs={len(fs)},scale={w}:-1\"" if len(fs)>1 else f" -vf scale={w}:-1")+f" /tmp/{nome}.jpg",shell=True)
def prova(nome,dur,n=5):
    "fotografie sparse della scena, per controllarla prima di girarla"
    pg.evaluate("()=>{ for(let i=0;i<1;i++) __passo(33.3333); }"); pg.screenshot(type="jpeg",quality=10); pg.evaluate("()=>__passo(33.3333)"); pg.screenshot(type="jpeg",quality=10); T0(); fs=[]; tot=int(dur*30); ogni=max(1,(tot-1)//(n-1)); j=0
    for i in range(tot):
        buona=i%ogni==0 and j<n; pg.evaluate("b=>{ window.__noR=!b; __passo(33.3333); window.__noR=false; }",buona)
        if buona: f=f'/tmp/pr{j}.jpg'; foto(pg,f); fs.append(f); j+=1
    unisci(fs,nome)
def gira(nome,dur,ms=33.3333):
    for _ in range(4): pg.evaluate('()=>__passo(33.3333)'); pg.screenshot(type='jpeg',quality=10)
    T0(); out=f'/home/claude/trailer/{globals().get('CART','clip')}/{nome}.tmp.mp4'; os.makedirs('/home/claude/trailer/'+globals().get('CART','clip'),exist_ok=True)
    q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for i in range(int(dur*30)): pg.evaluate("ms=>__passo(ms)",ms); q.stdin.write(pg.screenshot(type='jpeg',quality=93))
    q.stdin.close(); q.wait(); os.rename(out,f'/home/claude/trailer/{globals().get('CART','clip')}/{nome}.mp4'); print(nome,'girata')

pg.evaluate("()=>{ if(!window.__avv){ window.__avv=1; __ev('{ const o=renderer.render; renderer.render=function(s,c){ if(window.__noR) return; return o(s,c); }; } 0'); } }")
def scalda(sec=8):
    "riaccende l'orologio vero per far caricare il quartiere, poi lo rigela"
    pg.evaluate("()=>{ window.__vt=null; const q=window.__q; window.__q=[]; for(const f of q) requestAnimationFrame(f);  }"); pg.wait_for_timeout(int(sec*1000)); pg.evaluate("()=>__gela()"); pg.wait_for_timeout(400)
# niente incidenti sul set: auto sana, traffico che non si infila nell'inquadratura
ev(pg,r"""{ ammacca=()=>{}; incidente=()=>{}; trafficKnock=()=>{}; crash=()=>{}; transitHit=()=>false; window.__nofix=true;
 window.__sgombra=(R=7,Rc=4.5)=>{ const v=window.__V; for(const c of MLIFE.cars){ if(!c.m) continue; const a=v?Math.hypot(c.x-v.x,c.z-v.z):99, b=Math.hypot(c.x-camera.position.x,c.z-camera.position.z); if(a<R||b<Rc||(window.__E&&c.e===window.__E&&a<45)) c.m.visible=false; } for(const t of TRANSIT.list) if(window.__notram){ for(const s of t.segs) s.visible=false; } if(v){ v.damage=0; v.flat=false; for(const q of [v.deform].flat()) if(q&&q.reset) q.reset(); } }; } 0""")
pg.evaluate("()=>{ const g=window.__pul; if(!window.__pul2){ window.__pul2=1; window.__pul=()=>{ g(); __sgombra(); }; } }")
pg.evaluate("()=>{ if(window.__pulI) return; window.__pulI=1; const g=window.__pul; window.__pul=()=>{ g(); __ev('{ for(const p of PEDS) if(p.icon&&p.icon.visible&&(!p.g.visible||Math.hypot(p.x-camera.position.x,p.z-camera.position.z)>34)) p.icon.visible=false; } 0'); }; }")
pg.evaluate("""()=>{ if(window.__cu) return; window.__cu=1; __ev(`{ const u=controls.update.bind(controls); controls.update=(...a)=>{ const r=u(...a); if(window.__cam){ window.__cam(camera); camera.updateProjectionMatrix(); camera.updateMatrixWorld(); } return r; }; } 0`); }""")
pg.evaluate("""()=>{ if(window.__sole) return; window.__sole=1; const s=window.__scn; window.__scn=dt=>{ s(dt); __ev('{ dayT=24; MFOG.k=0; MFOG.phase="off"; MFOG.next=1e9; W.next=1e9; W.rain=0; W.wet=0; } 0'); }; }""")

pg.evaluate("()=>{ if(window.__velo) return; window.__velo=1; const g=window.__pul; window.__pul=()=>{ g(); __ev('{ if(!window.__vl||(window.__vn=(window.__vn||0)+1)%60===0){ window.__vl=[]; scene.traverse(q=>{ if(q.isMesh&&q.material&&q.material.type===\\'MeshBasicMaterial\\'&&q.material.transparent&&q.geometry&&q.geometry.boundingSphere&&q.geometry.boundingSphere.radius*q.scale.x>40&&q.position.y<1.5&&q.renderOrder===0&&q.material.map) __vl.push(q); }); } for(const q of __vl) q.visible=false; } 0'); }; }")

# ombre intorno all'inquadratura, attori che fanno ombra, lastricato vero in piazza
ev(pg,r"""{ if(!window.__pav){ const c=document.createElement('canvas'); c.width=c.height=1024; const g=c.getContext('2d'); let sd=9; const R=()=>((sd=(sd*16807)%2147483647)/2147483647); g.fillStyle='#a9a096'; g.fillRect(0,0,1024,1024);
  for(let y=0;y<16;y++) for(let x=-1;x<8;x++){ const X=x*128+(y%2)*64, Y=y*64, v=150+R()*34; g.fillStyle=`rgb(${v+10|0},${v|0},${v-12|0})`; g.fillRect(X+1.5,Y+1.5,125,61); g.fillStyle='rgba(255,250,240,.16)'; g.fillRect(X+1.5,Y+1.5,125,2); for(let k=0;k<26;k++){ g.fillStyle=R()>.5?'rgba(60,50,45,.10)':'rgba(255,245,235,.12)'; g.fillRect(X+R()*122,Y+R()*58,2+R()*3,2+R()*2); } }
  g.strokeStyle='rgba(116,84,74,.9)'; g.lineWidth=30; g.strokeRect(0,0,1024,1024); g.lineWidth=18; g.beginPath(); g.moveTo(512,60); g.lineTo(964,512); g.lineTo(512,964); g.lineTo(60,512); g.closePath(); g.strokeStyle='rgba(128,98,86,.85)'; g.stroke();
  const t=new THREE.CanvasTexture(c); t.colorSpace=THREE.SRGBColorSpace; t.wrapS=t.wrapT=THREE.RepeatWrapping; t.repeat.set(66/7,46/7); t.anisotropy=16; const m=new THREE.Mesh(new THREE.PlaneGeometry(66,46),toon({map:t})); m.rotation.x=-Math.PI/2; m.position.set(MIL.X-27,0.163,MIL.Z); m.receiveShadow=true; m.material.polygonOffset=true; m.material.polygonOffsetFactor=-1; scene.add(m); window.__pav=m; } } 0""")
pg.evaluate("""()=>{ if(window.__omb) return; window.__omb=1; const g=window.__pul; window.__pul=()=>{ g(); __ev(`{ for(const a of __A) if(!a.om){ a.om=1; a.g.traverse(o=>{ if(o.isMesh){ o.castShadow=true; } }); } if(window.__fuoco){ const f=window.__fuoco; sun.target.position.set(f[0],0,f[1]); sun.target.updateMatrixWorld(); sun.position.copy(sun.target.position).addScaledVector(sunDir,80); sun.updateMatrixWorld(); renderer.shadowMap.needsUpdate=true; } } 0`); }; }""")
pg.evaluate("()=>{ if(window.__so) return; window.__so=1; const g=window.__pul; window.__pul=()=>{ g(); __ev('{ if(window.__fuoco){ SOLE.uW.value=0; } } 0'); }; }")
# zone colorate dei focolai: mai in scena
pg.evaluate("()=>{ if(window.__zf) return; window.__zf=1; const g=window.__pul; window.__pul=()=>{ g(); __ev(`{ window.__zn=(window.__zn||0)+1; if(!window.__zl||__zn%30===0){ window.__zl=[]; scene.traverse(q=>{ if(q.isMesh&&q.material&&q.material.type==='MeshBasicMaterial'&&q.material.transparent&&q.geometry.type==='PlaneGeometry'&&q.geometry.parameters.width*q.scale.x>=18) __zl.push(q); }); } for(const q of __zl) q.visible=false; } 0`); }; }")
