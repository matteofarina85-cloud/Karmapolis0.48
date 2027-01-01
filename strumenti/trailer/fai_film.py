# copia del gioco per il set: gancio __ev, luce calda da ovest, vetrate e portoni del Duomo, omini sempre col viso di casa per il giocatore
s=open('/home/claude/karmapolis0.48/index.html').read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
r("const PH={on:false,app:'home'","window.__ev=c=>eval(c); const PH={on:false,app:'home'")
r("const hdQui=()=>UM.ready&&VISOCASA&&(HOME.active||CASA_IN!=null);","const hdQui=()=>UM.ready&&VISOCASA;")
if len(__import__('sys').argv)>1: open('/home/claude/karmapolis0.48/vero.html','w').write(s); raise SystemExit
DUO="      if(lum>0.62){ /* ⛪ marmo di Candoglia"
VET="""      if(lum<0.16&&abs(nn.y)<0.5){ float px=abs(nn.x)>abs(nn.z)?vWP.z:vWP.x, y=vWP.y; vec3 c0=diffuseColor.rgb;
        if(c0.b>c0.r*1.9){ /* vetrate: tessere colorate col piombo */ vec2 q=vec2(px/0.26+0.35*sin(y*1.9),y/0.38+0.35*sin(px*2.3)), f=fract(q); float h=h21(floor(q)+3.0), h2=h21(floor(q)+19.0);
          vec3 k=h<0.34?vec3(0.03,0.10,0.42):h<0.55?vec3(0.42,0.035,0.05):h<0.74?vec3(0.62,0.33,0.04):h<0.88?vec3(0.03,0.26,0.16):vec3(0.26,0.06,0.36); float d=min(min(f.x,1.0-f.x),min(f.y,1.0-f.y)); float mont=abs(fract(px/1.02)-0.5); diffuseColor.rgb=mix(vec3(dot(k,vec3(0.33))),k,0.72)*(0.38+0.45*h2); diffuseColor.rgb*=smoothstep(0.03,0.09,d); diffuseColor.rgb=mix(vec3(0.42,0.38,0.33),diffuseColor.rgb,smoothstep(0.03,0.05,mont)); }
        else { /* portoni di bronzo a formelle */ vec2 f=fract(vec2(px/0.62,(y-0.2)/0.8)); float d=min(min(f.x,1.0-f.x)*0.62,min(f.y,1.0-f.y)*0.8); float rl=length((f-0.5)*vec2(0.62,0.8)); diffuseColor.rgb=mix(vec3(0.10,0.062,0.032),vec3(0.23,0.145,0.07),smoothstep(0.03,0.055,d)-0.55*smoothstep(0.07,0.10,d)+0.5*(1.0-smoothstep(0.10,0.17,rl))); } }
      else if(lum>0.62){ /* ⛪ marmo di Candoglia"""
r(DUO,VET)
import sys
if len(sys.argv)>1: open('/home/claude/karmapolis0.48/vero.html','w').write(s); sys.exit()
r("giorno:{bg:0xc9ecff,sun:[0.45,0.8,0.3],sc:0xfff0d0,si:2.35,hs:0xc6dff5,hg:0x5d7a48,hi:0.88","giorno:{bg:0xbfe3ff,sun:[-0.62,0.86,-0.30],sc:0xffe0b0,si:2.45,hs:0xdcd3d2,hg:0x7a6656,hi:0.74")
open('/home/claude/karmapolis0.48/film.html','w').write(s)
