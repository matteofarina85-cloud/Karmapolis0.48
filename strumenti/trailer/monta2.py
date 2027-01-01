# montaggio: python3 monta.py v|o [sec_inizio sec_fine]   v = 1080x1920, o = 1920x1080
import subprocess,sys,os,numpy as np
from PIL import Image
V=sys.argv[1]=='v'; W,H=(1080,1920) if V else (1920,1080); FPS=30; CL='clip' if V else 'clip_o'
# (inizio, fine, clip, da quale secondo del clip, [effetti])
S=[(0, 4.2, 'aerea', 0, 'grigio'), (4.2, 7, 'malati', 0, 'grigio'), (7, 10, 'malati', 2.9, 'grigio buio'), (10, 14, 'eroi', 0, ''), (14, 17, 'cura', 0.1, ''), (17, 22, 'v_cura', 0, 'vero'), (22, 24.5, 'libera', 0.35, 'onda'), (24.5, 27, 'squadra', 0.3, ''), (27, 30, 'v_foc', 0, 'vero'), (30, 34, 'v_mappa', 0, 'vero'), (34, 37.6, 'taxi', 0.1, ''), (37.6, 40.57, 'tram', 0, ''), (40.57, 42, 'amici', 0, ''), (42, 46, 'v_auto', 0, 'vero'), (46, 49, 'leo', 0.3, 'ferma'), (49, 52, 'carlo', 0.3, 'ferma'), (52, 55, 'antony', 0.3, 'ferma'), (55, 57.5, 'auto', 0, ''), (57.5, 61, 'auto', 2.52, ''), (61, 65, 'v_polizia', 0, 'vero'), (65, 71, 'polizia', 0.5, ''), (71, 75, 'malati', 0, 'grigio buio'), (75, 78.3, 'aerea', 1.2, ''), (78.3, 83, 'ballo', 0, ''), (83, 89, 'ballo', 0.2, 'finale')]
Y=.765 if V else .84; B=.80 if V else .86; G=.215 if V else .16; N=.72 if V else .78
TT=[(0.6,4,'a1',.5,'d'),(4.4,6.9,'a2',B,'d'),(7.2,9.8,'a3',B,'d'),(10.2,11.95,'a4',Y,'e'),(12,14,'logo',.25 if V else .28,'s'),(12.3,14,'v1',Y,'e'),
(14.2,16.9,'cura',Y,'e'),(17.3,21.9,'gcura',G,'e'),(22.2,24.4,'libera',Y,'e'),(24.7,26.9,'squadra',Y,'e'),(27.2,29.9,'gfoc',G,'e'),(30.3,33.9,'gmappa',G,'e'),(34.2,37.4,'taxi',Y,'e'),(37.7,40.3,'tram',Y,'e'),(40.65,41.95,'amici',Y,'e'),(42.3,45.9,'gauto',G,'e'),
(46.55,49,'leo',N,'s'),(49.95,52,'carlo',N,'s'),(52.55,55,'antony',N,'s'),(55.2,57.4,'auto',Y,'e'),(57.9,60.9,'auto2',.87 if V else .9,'e'),(61.6,64.9,'pol',G,'e'),(65.6,70,'pol2',Y,'e'),
(71.4,73.1,'f1',.5,'d'),(73.3,74.9,'f2',.5,'d'),(75.1,82.9,'v2',.10,'e'),(75.3,78.2,'f3',Y,'e'),(78.5,80.5,'f4',Y,'e'),(80.7,82.9,'f5',Y,'e'),(83,89,'logo',.27 if V else .24,'s'),(83.6,89,'cta' if V else 'ctay',.55 if V else .62,'e'),(85.6,89,'fine',.80 if V else .92,'d')]
def leggi(nome,da):
    f=f'{CL}/{nome}.mp4'
    if nome.startswith('v_'):
        f=f'vero/{nome}.mp4'
        if V: # il gioco si gioca in orizzontale: fascia nitida al centro, sfondo sfocato della stessa scena
            return subprocess.Popen(['ffmpeg','-loglevel','error','-ss',f'{da:.3f}','-i',f,'-filter_complex','[0]split[a][b];[a]scale=270:-2,crop=152:152,scale=270:480:flags=bilinear,gblur=sigma=14,eq=brightness=-.16:saturation=.9,scale=1080:1920:flags=bicubic[s];[b]scale=1080:608:flags=lanczos,pad=1080:624:0:8:color=0x2a2233[g];[s][g]overlay=0:648','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=W*H*3)
    return subprocess.Popen(['ffmpeg','-loglevel','error','-ss',f'{da:.3f}','-i',f,'-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-'],stdout=subprocess.PIPE,bufsize=W*H*3)
IMG={}
def scritta(k):
    if k not in IMG:
        i=Image.open(f'scritte2/{k}.png').convert('RGBA'); i=i.crop(i.getbbox()); m=(W*.90 if V else W*.52); m=min(m,i.width*(1.0 if V else .86)); 
        if k=='logo': m=W*.86 if V else W*.46
        IMG[k]=i.resize((int(m),int(i.height*m/i.width)),Image.LANCZOS)
    return IMG[k]
def posa(fr,im,cx,cy,a=1.0):
    x=int(cx-im.width/2); y=int(cy-im.height/2); x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+im.width),min(H,y+im.height)
    if x1<=x0 or y1<=y0 or a<=0: return
    q=np.asarray(im)[y0-y:y1-y,x0-x:x1-x].astype(np.float32); al=q[...,3:4]/255*a; fr[y0:y1,x0:x1]=fr[y0:y1,x0:x1]*(1-al)+q[...,:3]*al
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VIG=(1-.42*np.clip(np.hypot((xx-W/2)/(W*.75),(yy-H/2)/(H*.72))-.45,0,1))[...,None]
def grigia(f): l=(f@np.array([.3,.59,.11],np.float32))[...,None]; return np.clip((l*.86+f*.14-128)*1.12+112,0,255)*np.array([.97,.99,1.05],np.float32)
t0,t1=(float(sys.argv[2]),float(sys.argv[3])) if len(sys.argv)>3 else (0,89); out=sys.argv[4] if len(sys.argv)>4 else f'muto_{sys.argv[1]}.mp4'
enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',out],stdin=subprocess.PIPE)
cur=None; ult=None
for i in range(int(t0*FPS),int(t1*FPS)):
    t=i/FPS; s=next((q for q in S if q[0]-1e-6<=t<q[1]-1e-6),S[-1]); fx=s[4]; dt=t-s[0]
    if cur is None or cur[0] is not s:
        if cur: cur[1].kill()
        cur=(s,leggi(s[2],s[3]+dt)); ult=None
    fermo='ferma' in fx and dt>=(.9 if s[2]=='carlo' else .5)
    if not(fermo and ult is not None):
        n=2 if 'veloce' in fx and i%2==0 else 1
        for _ in range(n):
            b=cur[1].stdout.read(W*H*3)
            if len(b)==W*H*3: ult=np.frombuffer(b,np.uint8).reshape(H,W,3)
    if ult is None: ult=np.zeros((H,W,3),np.uint8)
    f=ult.astype(np.float32)
    if 'grigio' in fx: f=grigia(f)
    if 'buio' in fx: f*=.62
    if 'onda' in fx:
        r=max(0,dt-.45)*2600; d=np.hypot(xx-W/2,yy-H*.62); m=np.clip((r-d)/70,0,1)[...,None]; f=grigia(f)*(1-m)+np.clip(f*1.04,0,255)*m; an=np.exp(-((d-r)/26)**2)[...,None]*(1 if r>0 else 0); f=f*(1-an*.75)+np.array([255,232,150],np.float32)*an*.75
    if fermo:
        q=dt-(.9 if s[2]=='carlo' else .5); ZF=1+.045*q; cx,cy=W*.5,H*(.40 if V else .42); bw,bh=W/ZF,H/ZF; x0,y0=cx-bw*.5,cy-bh*(.40 if V else .42); f=np.asarray(Image.fromarray(ult).transform((W,H),Image.EXTENT,(x0,y0,x0+bw,y0+bh),Image.BICUBIC)).astype(np.float32); f=f*.80+np.array([255,216,77],np.float32)*.13
        if q<.14: f=f+(255-f)*(1-q/.14)*.85
    if 'finale' in fx: f*=max(.50,1-dt*.8)
    if 'vero' not in fx: f=f*VIG
    if s[0]>=12 and dt<.10 and not fermo: f=f+(255-f)*(1-dt/.10)*.35  # lampo sul colpo
    if t<.6: f*=t/.6
    if 70.93<=t<71.35: f*=max(0,min(1,(t-71.05)/.3))
    if t>88.2: f*=max(0,1-(t-88.2)/.7)
    for a,z,k,y,st in TT:
        if not(a<=t<z): continue
        u=t-a; im=scritta(k); al=1.0; dy=0; sc=1.0
        if st=='d': al=min(1,u/.35)*min(1,(z-t)/.25)
        elif st=='e': al=min(1,u/.22)*min(1,(z-t)/.18); dy=14*(1-min(1,u/.3))**2
        elif st=='p': e=min(1,u/.16); sc=1.28-.28*(1-(1-e)**3); al=min(1,u/.07)*min(1,(z-t)/.08); sc*=1+.012*u
        else: e=min(1,u/.13); sc=1.7-.7*(1-(1-e)**3); al=min(1,u/.06); 
        if z>=89: al=min(1,u/.1) if st!='d' else min(1,u/.35)
        if abs(sc-1)>.003: im=im.resize((max(1,int(im.width*sc)),max(1,int(im.height*sc))),Image.BILINEAR)
        posa(f,im,W/2,H*y+dy,al)
    enc.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); print('montato',out)
