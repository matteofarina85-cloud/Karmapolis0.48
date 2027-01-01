exec(open('/home/claude/trailer/attrezzi.py').read())
ev(pg,r"""{ __pulA(); window.__hold=true; const v=veh.find(q=>q.name==='auto'); HOME.carOut=true; HOME.fuel=100; window.__V=v; window.__P=null; window.__PC=null;
 window.__metti=(i,u)=>{ const e=MLIFE.edges[i], p=mEdgePos(e,u), v=window.__V; v.x=p.x; v.z=p.z; v.yaw=Math.atan2(p.hx,p.hz); v.speed=0; v.steer=0; v.group.position.set(v.x,0.15,v.z); v.group.rotation.y=v.yaw; v.group.visible=true; window.__E=e; window.__U=u; };
 /* pilota automatico: segue la corsia a velocità fissa */
 window.__guida=(vel)=>{ __tec=(t,dt)=>{ const v=window.__V, e=window.__E; window.__U+=vel*dt/e.L; const p=mEdgePos(e,window.__U), y=Math.atan2(p.hx,p.hz); const p2=mEdgePos(e,window.__U+4/e.L), y2=Math.atan2(p2.hx,p2.hz), d=Math.atan2(Math.sin(y2-y),Math.cos(y2-y)); v.steer=Math.max(-0.35,Math.min(0.35,d/4*(v.wb||2.5)*1.6)); v.x=p.x; v.z=p.z; v.yaw=y; v.speed=vel; window.__P=[p.x,p.z,y,v.steer]; }; };
 if(!player.veh){ __metti(56,0.2); enter(v); } } 0""")
passi(5); ev(pg,"{ __metti(56,0.25); __guida(15); } 0")
camjs("const v=__ev('window.__V'), s=Math.sin(v.yaw), k=Math.cos(v.yaw); c.fov=58; c.position.set(v.x-s*7.2+k*1.6,2.1,v.z-k*7.2-s*1.6); c.lookAt(v.x+s*5,1.3,v.z+k*5);")
passi(25); prova('auto',2,4)
print(ev(pg,"[player.veh&&player.veh.name,player.veh&&[player.veh.x,player.veh.z,player.veh.speed],HOME.active,window.__U]"))
