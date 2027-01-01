# partitura originale del trailer, strumenti campionati (FluidR3 GM, MIT). 120/min, battuta = 2 s
import mido,random,subprocess,numpy as np,sys
random.seed(5); TPB=480; S=lambda t:int(t*2*TPB) # 120 bpm: 1 s = 2 quarti
ST=dict(vn=(48,38,105),vn2=(48,88,100),vc=(48,60,110),tr=(44,64,100),lento=(49,70,110),cb=(43,76,110),corni=(60,44,112),tromboni=(57,84,104),tromba=(56,52,96),coro=(52,64,118),timp=(47,70,120),taiko=(116,64,120),piano=(0,50,100),uke=(24,40,110),fischio=(78,70,90)) # programma, panorama, volume
CH={k:(i if i<9 else i+1) for i,k in enumerate(ST)}; EV=[]
def n(st,nota,t,d,v,um=.008):
    c=9 if st=='bat' else CH[st]; t=max(0,t+random.uniform(-um,um)); v=int(max(1,min(127,v*127+random.uniform(-4,4)))); EV.append((t,1,mido.Message('note_on',channel=c,note=nota,velocity=v))); EV.append((t+d,0,mido.Message('note_off',channel=c,note=nota,velocity=0)))
def cc(st,t,num,val): EV.append((t,-1,mido.Message('control_change',channel=CH[st],control=num,value=int(max(0,min(127,val))))))
def onda(st,t0,t1,a,b):
    k=int((t1-t0)/.05)
    for i in range(k+1): cc(st,t0+i*.05,11,(a+(b-a)*i/k)*127)
A={'Dm':(38,(50,57,62,65)),'Bb':(34,(50,53,58,65)),'F':(41,(48,53,57,65)),'C':(36,(48,55,60,64)),'Gm':(43,(50,55,58,62)),'A':(33,(49,52,57,64)),'D':(38,(50,57,62,66))}
# tema originale: sale di un gradino a ogni giro
TEMA=[[(62,0,.5),(69,.5,1),(67,1.5,.25),(65,1.75,.25)],[(70,0,1),(69,1,.5),(65,1.5,.5)],[(72,0,.5),(77,.5,1),(76,1.5,.25),(74,1.75,.25)],[(76,0,1.25),(74,1.25,.25),(72,1.5,.5)]]
TEM2=[[(74,0,.5),(77,.5,.5),(81,1,1)],[(82,0,.75),(81,.75,.25),(77,1,1)],[(84,0,.75),(81,.75,.25),(77,1,.5),(81,1.5,.5)],[(79,0,.5),(81,.5,.5),(79,1,.5),(76,1.5,.5)]]
GI=['Dm','Bb','F','C']
def ost(T,a,f,doppio=False):
    b,C=A[a]; fig=(0,0,2,0,3,0,2,1)
    for e in range(16):
        ac=e%8 in(0,3,6); x=C[fig[e%8]]; n('vc',x,T+e*.125,.11,(.95 if ac else .62)*f); n('vn',x+12,T+e*.125,.11,(.9 if ac else .55)*f)
        if doppio: n('vn2',C[(3,2,3,1)[e%4]]+12,T+e*.125,.11,(.85 if ac else .6)*f)
    for e in range(8): n('cb',b+(12 if b<36 else 0),T+e*.25,.22,(.95 if e in(0,3,6) else .6)*f)
def leg(T,a,f):
    b,C=A[a]
    for x in C[:3]: n('tromboni',x,T,1.9,.72*f)
    n('tromboni',b+12 if b<36 else b,T,1.9,.85*f); 
    for x in C[1:]: n('corni',x,T,1.9,.62*f)
def mel(T,M,f,st):
    for x,s,d in M:
        for q,o,v in st: n(q,x+o,T+s,d*.97,v*f)
def coro(T,a,f):
    for x in A[a][1]: n('coro',x+12,T,1.95,.85*f)
    n('coro',A[a][1][0],T,1.95,.7*f)
def tam(T,f,k=0):
    for s,v in ((0,1),(.75,.6),(1,.85),(1.5,.6),(1.75,.7)): n('taiko',45 if s in(0,1) else 50,T+s,.5,v*f)
    for s in (0,1): n('timp',38,T+s,.6,.9*f)
    for s in (.5,1.5): n('bat',38,T+s,.2,.55*f)
    if k:
        for e in range(16): n('bat',38,T+e*.125,.08,(.5 if e%4==0 else .26)*f); n('taiko',(48,52)[e%2],T+e*.125,.2,.42*f)
def colpo(T,f=1): n('bat',49,T,2.5,.9*f); n('bat',57,T,2.5,.75*f); n('taiko',38,T,1.5,f); n('taiko',45,T,1.5,f); n('timp',38,T,1.5,f); n('bat',35,T,.5,f)
def rullo(t0,t1,a,b,st='timp',x=38):
    k=int((t1-t0)/.0625)
    for i in range(k): n(st,x,t0+i*.0625,.07,a+(b-a)*i/k,.003)
# 0-10 grigio
for k,a in enumerate(('Dm','Bb','Gm','Dm','A')):
    T=k*2; b,C=A[a]; n('lento',b+12 if b<36 else b,T,2.1,.42+.04*k); n('lento',C[1],T,2.1,.36+.04*k); n('cb',b+(12 if b<36 else 0),T,2,.5)
    for s,x in ((0,C[3]+12),(.75,C[2]+12),(1.25,C[1]+12)): n('piano',x,T+s,1.6,.42)
    n('piano',b+12,T,2,.4)
    if k>=3:
        for x in C[1:]: n('tr',x+12,T,1.98,.35+.2*(k-3))
    n('taiko',40,T,1.5,.42+.07*k)
onda('tr',6,10,.35,1); rullo(8.5,9.95,.15,.75)
# 10-12 gag
for e,x in enumerate((62,66,69,74)): n('uke',x,10+e*.2,.3,.8,.002); n('uke',x-5,10+e*.2,.3,.5,.002)
n('fischio',81,10.35,.22,.7); n('fischio',86,10.6,.35,.75)
for x in (50,57,62,69): n('tr',x+12,11.05,.93,.9)
onda('tr',11.05,11.98,.25,1); rullo(11.05,11.98,.2,1); rullo(11.3,11.98,.1,.9,'bat',38)
# 12-68 crescendo in tre salite
colpo(12,.85)
def chit(T,a,f,piena):
    b=A[a][0]; b=b if b>=36 else b+12; P=(b,b+7)
    def ac(t,d,v,ap=False):
        for x in (P+(b+12,) if ap else P): GU.append((T+t,x,d,v*f))
    if piena: ac(0,1.95,.85,True); return
    ac(0,.22,.95)
    for t in (.25,.375,.5,.75,.875): ac(t,.07,.7)
    ac(1,.2,.9)
    for t in (1.25,1.375,1.5): ac(t,.07,.7)
    ac(1.75,.2,.85)
GU=[]
for k in range(28):
    T=12+k*2; a=GI[k%4]
    if k in (9,10): # mappa: respiro, pizzicato e ukulele
        b,C=A[a]
        for x in C: n('lento',x+12,T,1.95,.45)
        for e in range(8): n('uke',C[(0,2,3,1)[e%4]]+12,T+e*.25,.3,.72,.003); n('taiko',50,T+e*.25,.2,.22)
        n('cb',b if b>=36 else b+12,T,1.9,.55); continue
    if 17<=k<20: continue
    f=.56+.22*min(k,8)/8 if k<9 else .72+.28*(k-11)/16
    ost(T,a,f,k>=6)
    if k>=1: tam(T,f*.95,1 if k>=18 else 0)
    if k>=5: leg(T,a,f)
    if k>=6: coro(T,a,f*.95)
    if 1<=k<5: mel(T,TEMA[k%4],f,[('corni',-12,.95)])
    elif 5<=k<9: mel(T,TEM2[k%4],f,[('corni',-12,1),('vn2',0,.8),('lento',0,.7)])
    elif 11<=k<15: mel(T,TEMA[k%4],f,[('corni',0,1),('tromba',0,.8),('lento',12,.9)])
    elif 15<=k<17: mel(T,TEM2[k%4],f,[('corni',-12,1),('lento',12,1)])
    elif 17<=k<20: pass
    elif k>=20: mel(T,TEM2[k%4],f,[('tromba',0,1),('corni',-12,1),('lento',12,1),('coro',0,.9)])
    if k in (1,5,11,17,18,19,20,23,25): colpo(T,.6+.4*k/28)
    if k>=17: chit(T,a,f,17<=k<20)
    if k in (4,8,16,19,22,24,27): rullo(T+1.25,T+1.98,.25*f,.9*f); rullo(T+1.25,T+1.98,.15*f,.75*f,'bat',38)
rullo(33.0,33.97,.1,.8); rullo(33.0,33.97,.1,.6,'bat',38)
# 68-72 stacco
colpo(68,1)
for k,a in enumerate(('Bb','C')):
    T=68.5+k*1.75; b,C=A[a]
    for x in C: n('lento',x+12,T,1.9,.5)
    for s,x in enumerate((C[3]+12,C[2]+12,C[1]+12)): n('piano',x,T+s*.5,1.2,.6)
    for x in C[1:]: n('coro',x+12,T,1.8,.42)
rullo(70.8,71.97,.15,1); rullo(70.8,71.97,.1,.9,'bat',38)
for x in (57,62,69,74): n('tr',x,70.8,1.18,.95)
onda('tr',70.8,71.98,.2,1)
# 72-80 finale, orchestra e chitarre
colpo(72)
for k,a in enumerate(GI):
    T=72+k*2; f=1; ost(T,a,f,True); tam(T,f,k>=2); leg(T,a,f); coro(T,a,f); chit(T,a,f,k%2==0); mel(T,TEMA[k],1,[('tromba',0,1),('corni',0,1),('lento',12,1),('vn2',12,.9),('coro',0,.9)])
rullo(79.25,79.98,.3,1); colpo(80)
for st,xs in (('tromboni',(38,45,50,57)),('corni',(62,66,69)),('tromba',(69,74)),('coro',(62,66,69,74)),('lento',(50,62,69,74,78,81)),('cb',(38,))):
    for x in xs: n(st,x,80,2.6,1)
for x in (38,45,50): GU.append((80,x,2.6,1))
rullo(80.05,82,.9,.35)
for x in (62,66,69,74): n('uke',x,83.6+(x-62)*.012,1.1,.75,.001)
# presentazioni (46-55): tre colpi da 3 secondi, poi tutto il resto slitta di 3 s
EV[:]=[(t+3 if t>=51.97 else t,a,b) for t,a,b in EV]; GU[:]=[(t+3 if t>=51.97 else t,x,d,v) for t,x,d,v in GU]
for q,a in enumerate(('Dm','F','Bb')):
    T=46+q*3; f=.86+.05*q; b,C=A[a]; colpo(T,.8+.08*q); lo=b if b>=36 else b+12
    for x in (lo,lo+7,lo+12): GU.append((T,x,2.5,f))
    for x in C[:3]: n('tromboni',x,T,1.3,.8*f)
    for x in C[1:]: n('corni',x,T,1.6,.75*f); n('coro',x+12,T,2.7,.7*f)
    for x in C: n('lento',x+12,T+.1,2.8,.6*f)
    for e in range(4,20): n('vc',C[(0,0,2,0,3,0,2,1)[e%8]],T+e*.125,.11,(.8 if e%4==0 else .5)*f)
    n('tromba',C[3]+(0 if q<2 else 5),T+.75,.45,.8*f); n('tromba',C[3]+(5 if q<2 else 7),T+1.25,1.2,.9*f)
    n('timp',38,T,1.5,f); rullo(T+2.2,T+2.97,.15,.8*f); rullo(T+2.45,T+2.97,.1,.7*f,'bat',38)
def fai(nome):
    m=mido.MidiFile(ticks_per_beat=TPB); t=mido.MidiTrack(); m.tracks.append(t); t.append(mido.MetaMessage('set_tempo',tempo=500000))
    E=[(0,-2,mido.Message('program_change',channel=CH[k],program=p)) for k,(p,_,_) in ST.items()]+[(0,-2,mido.Message('control_change',channel=CH[k],control=c,value=v)) for k,(p,pa,vo) in ST.items() for c,v in ((10,pa),(7,vo),(91,72),(11,127))]+[(0,-2,mido.Message('control_change',channel=9,control=91,value=70)),(0,-2,mido.Message('control_change',channel=9,control=7,value=96))]
    u=0
    for a,_,e in sorted(E+EV,key=lambda q:(q[0],q[1])): k=S(a); t.append(e.copy(time=k-u)); u=k
    m.save(nome+'.mid')
    subprocess.run(['fluidsynth','-ni','-g','0.35','-r','44100','-o','synth.polyphony=1024','-o','synth.reverb.active=1','-o','synth.reverb.room-size=0.86','-o','synth.reverb.width=0.9','-o','synth.reverb.level=0.55','-o','synth.reverb.damp=0.25','-o','synth.chorus.active=0','-F',nome+'-secca.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',nome+'.mid'],check=True,stdout=subprocess.DEVNULL)
    # un po' di peso e aria, colla leggera, livello da social (-14 LUFS)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',nome+'-secca.wav','-af','highpass=28,equalizer=f=70:t=q:w=1:g=2.5,equalizer=f=320:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1:g=1.5,treble=g=2.5:f=9000,acompressor=threshold=-16dB:ratio=2:attack=25:release=220:makeup=2,volume=2dB,alimiter=limit=0.89:level=0,atrim=0:89,afade=t=out:st=88:d=1',nome+'.wav'],check=True)
def chitarra(nome,prog,seme):
    r=random.Random(seme); m=mido.MidiFile(ticks_per_beat=TPB); t=mido.MidiTrack(); m.tracks.append(t); t.append(mido.MetaMessage('set_tempo',tempo=500000)); E=[(0,-2,mido.Message('program_change',program=prog)),(0,-2,mido.Message('control_change',control=7,value=120)),(0,-2,mido.Message('control_change',control=91,value=0))]
    for T,x,d,v in GU:
        q=T+r.uniform(0,.008); w=int(max(1,min(127,v*120+r.uniform(-5,5)))); E+=[(q,1,mido.Message('note_on',note=x,velocity=w)),(q+d,0,mido.Message('note_off',note=x,velocity=0))]
    u=0
    for a,_,e in sorted(E,key=lambda q:(q[0],q[1])): k=S(a); t.append(e.copy(time=k-u)); u=k
    m.save(nome+'.mid'); subprocess.run(['fluidsynth','-ni','-g','0.5','-r','44100','-o','synth.reverb.active=0','-o','synth.chorus.active=0','-F',nome+'.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',nome+'.mid'],check=True,stdout=subprocess.DEVNULL)
AMP="highpass=f=110,volume=15dB,asoftclip=type=tanh:oversample=4,highpass=f=95,equalizer=f=140:t=q:w=1:g=3,equalizer=f=450:t=q:w=1:g=-3,equalizer=f=2200:t=q:w=1:g=2,lowpass=f=3900,lowpass=f=4500,lowpass=f=5200"
if __name__=='__main__':
    fai('orch90'); chitarra('ch-sx',27,11); chitarra('ch-dx',29,23)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','orch90.wav','-i','ch-sx.wav','-i','ch-dx.wav','-filter_complex',f"[1]{AMP},volume=-20dB,pan=stereo|c0=0.95*c0+0.95*c1|c1=0.18*c0+0.18*c1,apad[a];[2]{AMP},volume=-20dB,adelay=11|11,pan=stereo|c0=0.18*c0+0.18*c1|c1=0.95*c0+0.95*c1,apad[b];[0][a][b]amix=inputs=3:normalize=0:duration=first,acompressor=threshold=-9dB:ratio=1.6:attack=15:release=160,alimiter=limit=0.89:level=0,afade=t=out:st=88:d=1",'orchestra90.wav'],check=True)
