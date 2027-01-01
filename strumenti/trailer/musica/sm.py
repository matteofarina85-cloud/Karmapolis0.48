# Milanopolis «sinfonia e metallo»: orchestra + due chitarre ritmiche distorte (sinistra e destra) + chitarra solista. Note: RCK di index.html
import temi, subprocess
from gioco import *
from temi import LEAD,note
src=open('temi.py').read(); i=src.index('def milano():'); j=src.index('\nif __name__'); m=src[i:j]
m=m.replace("Brano('milanopolis',","Brano('mi-orchestra',")
# via le chitarre campionate: si suonano a parte
a=m.index("        if g in (2,4): # le chitarre"); b=m.index("        if b%4==0 and g in (1,2,4)")
m=m[:a]+"        if g==4:\n            for x in c[:3]: s.n('tb',x-12,T,1.8,.62); s.n('tb',x-12,T+2,1.8,.62); s.n('ch',x,T,3.9,.6)\n"+m[b:]
# batteria più decisa: doppia cassa nell'ultimo giro
m=m.replace("for t in (0,2,2.5): s.n('bat',36,T+t,.2,.80)","[s.n('bat',36,T+t,.2,.92) for t in ((0,2,2.5) if g<4 else (0,.25,.5,1.5,2,2.25,2.5,3.5))]").replace("s.n('bat',38,T+t,.2,.74)","s.n('bat',38,T+t,.2,.9); s.n('bat',40,T+t,.2,.6)")
exec(m); milano()
R=[37,33,35,32]
def ritmica(nome,seme,prog):
    s=Brano(nome,117,20,dict(g=(prog,64,120,0)),seme)
    for b in range(20):
        T=b*4; r=R[b%4]; g=b//4; P=[r+12,r+19]
        def ac(t,d,v,mute=False):
            for x in (P if mute else P+[r+24]): s.n('g',x,T+t,d,v,.01)
        if g==1: 
            if b%4 in (0,2) or b==7: ac(0,3.9,.8)
        if g in (2,4): # cavalcata stoppata: terzine di sedicesimi sul primo e terzo quarto
            ac(0,.45,.95)
            for t in (.5,.75,1,1.5,1.75,2.5,2.75,3): ac(t,.13,.7,True)
            ac(2,.4,.9); ac(3.5,.4,.85)
        if g==3: ac(0,3.95,.78) if b%2==0 else (ac(0,1.95,.78),ac(2,1.95,.78))
    s.fai(.2); return nome
def solista():
    s=Brano('g-solo',117,20,dict(g=(27,64,120,0)),4)
    for g in (1,3,4):
        for x,t,d in note(LEAD):
            s.n('g',x+(12 if g==4 and x<70 else 0) if False else x,g*16+t,d*1.02,.85,.006)
            if g==4: s.n('g',x+12,g*16+t,d*1.02,.6,.006)
    s.fai(.2)
ritmica('g-sx',11,27); ritmica('g-dx',23,29); solista()
AMP="highpass=f=110,volume=15dB,asoftclip=type=tanh:oversample=4,highpass=f=95,equalizer=f=140:t=q:w=1:g=3,equalizer=f=450:t=q:w=1:g=-3,equalizer=f=2200:t=q:w=1:g=2,lowpass=f=3900,lowpass=f=4500,lowpass=f=5200"
LEADA="highpass=f=160,volume=14dB,asoftclip=type=atan:oversample=4,equalizer=f=1600:t=q:w=1:g=4,lowpass=f=3600,lowpass=f=4800,aecho=0.9:0.5:257|385:0.22|0.14"
f=f"[1]{AMP},volume=-19dB,pan=stereo|c0=0.95*c0+0.95*c1|c1=0.18*c0+0.18*c1[a];[2]{AMP},volume=-19dB,adelay=11|11,pan=stereo|c0=0.18*c0+0.18*c1|c1=0.95*c0+0.95*c1[b];[3]{LEADA},volume=-20dB[c];[0]volume=-1.5dB[o];[o][a][b][c]amix=inputs=4:normalize=0:duration=first,acompressor=threshold=-14dB:ratio=2:attack=15:release=160,equalizer=f=70:t=q:w=1:g=2,alimiter=limit=0.84:level=0"
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','mi-orchestra.wav','-i','g-sx.wav','-i','g-dx.wav','-i','g-solo.wav','-filter_complex',f,'milanopolis.wav'],check=True)
