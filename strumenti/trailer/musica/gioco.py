# musiche del gioco, originali, con strumenti campionati (FluidR3 GM, licenza MIT). Giri che si ripetono senza stacco
import mido,random,subprocess,sys,wave,numpy as np
SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'; TPB=480
class Brano:
    def __init__(s,nome,bpm,batt,st,seme=3): s.nome,s.bpm,s.batt,s.st=nome,bpm,batt,st; s.EV=[]; s.r=random.Random(seme); s.ch={k:(i if i<9 else i+1) for i,k in enumerate(st)}; s.q=60/bpm; s.L=batt*4
    def n(s,st,nota,t,d,v,um=.012): # t,d in quarti
        c=9 if st=='bat' else s.ch[st]; t+=s.r.uniform(-um,um); v=int(max(1,min(127,v*127+s.r.uniform(-6,6)))); s.EV.append((t,t+d,c,nota,v))
    def fai(s,eco=.5,st='room'):
        m=mido.MidiFile(ticks_per_beat=TPB); tr=mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo',tempo=int(60e6/s.bpm))); E=[]
        for k,(p,pan,vol,rev) in s.st.items():
            for c,v in ((10,pan),(7,vol),(91,rev)): E.append((0,-1,mido.Message('control_change',channel=s.ch[k],control=c,value=v)))
            E.append((0,-2,mido.Message('program_change',channel=s.ch[k],program=p)))
        E.append((0,-1,mido.Message('control_change',channel=9,control=91,value=40)))
        for g in (0,1):
            for a,b,c,x,v in s.EV: a2=max(0,a+g*s.L); E.append((a2,1,mido.Message('note_on',channel=c,note=x,velocity=v))); E.append((b+g*s.L,0,mido.Message('note_off',channel=c,note=x,velocity=0)))
        u=0
        for a,_,e in sorted(E,key=lambda q:(q[0],q[1])): k=int(a*TPB); tr.append(e.copy(time=max(0,k-u))); u=max(u,k)
        m.save(s.nome+'.mid'); w=s.nome+'-2.wav'
        subprocess.run(['fluidsynth','-ni','-g','0.5','-r','44100','-o','synth.polyphony=512','-o','synth.reverb.active=1','-o','synth.reverb.room-size=%g'%eco,'-o','synth.reverb.width=0.9','-o','synth.reverb.level=0.5','-o','synth.reverb.damp=0.35','-o','synth.chorus.active=0','-F',w,SF,s.nome+'.mid'],check=True,stdout=subprocess.DEVNULL)
        D=s.L*s.q; subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',f'{D:.5f}','-t',f'{D:.5f}','-i',w,'-af','highpass=35,equalizer=f=300:t=q:w=1:g=-1.5,equalizer=f=3000:t=q:w=1:g=1.2,treble=g=1.5:f=9000,acompressor=threshold=-18dB:ratio=1.8:attack=30:release=250:makeup=1.6,volume=2dB,alimiter=limit=0.85:level=0',s.nome+'.wav'],check=True)
        print(s.nome,round(D,1),'s')
B={'C':(36,(60,64,67,72)),'G':(43,(59,62,67,71)),'Am':(45,(57,60,64,69)),'F':(41,(57,60,65,69)),'Em':(40,(59,64,67,71)),'Dm':(38,(57,62,65,69)),'G7':(43,(59,62,65,67)),'Cmaj':(36,(59,64,67,71)),'Fmaj':(41,(60,64,65,69)),'Am7':(45,(60,64,67,69)),'Bb':(34,(58,62,65,70)),'E':(40,(56,59,64,68)),'D':(38,(57,62,66,69)),'Bm':(35,(59,62,66,71))}
def casa():
    # casa: chitarra arpeggiata, violoncello, flauto, archi morbidi. Calda, da divano
    s=Brano('casa',78,16,dict(ch=(24,50,104,60),pf=(0,74,84,70),vc=(42,40,100,70),fl=(73,80,92,80),ar=(49,64,80,90),cb=(32,60,96,40),gl=(11,92,60,80)))
    G=['Cmaj','Am7','Fmaj','G','Em','Am7','Dm','G7']*2
    M=[[(76,1,1),(74,2,.5),(72,2.5,1.5)],[(72,1,.5),(74,1.5,.5),(76,2,2)],[(77,.5,1),(76,1.5,.5),(74,2,.5),(72,2.5,1.5)],[(74,0,3)],[(79,1,1),(76,2,.5),(74,2.5,1.5)],[(76,.5,1),(74,1.5,.5),(72,2,2)],[(69,.5,.5),(72,1,.5),(74,1.5,1),(77,2.5,1.5)],[(74,0,1.5),(71,1.5,2)]]
    for b,a in enumerate(G):
        T=b*4; r,C=B[a]; f=(0,2,1,3,2,1,3,2)
        for e in range(8): s.n('ch',C[f[e]],T+e*.5,1.3,.62 if e%4==0 else .44)
        s.n('ch',r+12,T,2.8,.62); s.n('cb',r,T,1.8,.62); s.n('cb',r+7 if r<41 else r-5,T+2.5,1.2,.45)
        for x in C[:3]: s.n('ar',x,T,3.95,.38)
        if b%2==1: s.n('pf',C[3]+12,T+2,1.5,.34); s.n('pf',C[2]+12,T+2.5,1.5,.30)
        st='fl' if b<8 else 'vc'
        for x,t,d in M[b%8]: s.n(st,x if b<8 else x-12,T+t,d*.98,.60 if b<8 else .74)
        if b>=8 and b%4==0: 
            for k,x in enumerate(C): s.n('gl',x+12,T+k*.25,2,.34)
    s.fai(.62)
def borgo():
    # Borgo Karma: paesino al sole. Ukulele, pizzicati, clarinetto, fisarmonica, mani
    s=Brano('borgo-karma',108,16,dict(uk=(24,40,104,40),pz=(45,84,100,50),cl=(71,60,100,60),fi=(21,90,70,60),cb=(32,62,104,30),gl=(9,100,62,60),fl=(73,50,86,60)))
    G=['C','G','Am','F','C','G','F','G','Am','Em','F','C','Dm','G','C','G']
    M=[[(76,0,.5),(79,.5,.5),(84,1,1),(83,2,.5),(81,2.5,.5),(79,3,1)],[(79,0,.75),(74,.75,.25),(74,1,1),(79,2,1.5)],[(81,0,.5),(79,.5,.5),(76,1,1),(72,2,.5),(74,2.5,.5),(76,3,1)],[(77,0,1),(81,1,.5),(79,1.5,.5),(77,2,1.5)],[(76,0,.5),(79,.5,.5),(84,1,1),(86,2,.5),(84,2.5,.5),(83,3,1)],[(81,0,.5),(79,.5,.5),(74,1,1),(79,2,1.5)],[(77,0,.5),(76,.5,.5),(74,1,.5),(72,1.5,.5),(74,2,1),(77,3,1)],[(79,0,3)]]
    for b,a in enumerate(G):
        T=b*4; r,C=B[a]
        for e in range(8):
            if e in (0,2,3,5,6,7): 
                for j,x in enumerate(C if e%2==0 else C[::-1]): s.n('uk',x,T+e*.5+j*.03+(.06 if e%2 else 0),.4,.58 if e%4==0 else .42,.006)
        s.n('cb',r+12 if r<40 else r,T,.9,.72); s.n('cb',(r+12 if r<40 else r)+7-(12 if r>40 else 0),T+2,.9,.62)
        for t,x in ((1,0),(1.5,2),(3,1),(3.5,2)): s.n('pz',C[x]+12,T+t,.3,.52)
        for t in (1,3): s.n('bat',39,T+t,.1,.38); s.n('bat',37,T+t,.1,.26)
        for e in range(8): s.n('bat',70,T+e*.5+(.06 if e%2 else 0),.1,.30 if e%2 else .2)
        s.n('bat',36,T,.2,.5); s.n('bat',36,T+2,.2,.42)
        if b%8>=4: 
            for x in C[:3]: s.n('fi',x,T,3.8,.36)
        for x,t,d in M[b%8]: s.n('cl' if b<8 else 'fl',x-(12 if b<8 else 0),T+t,d*.9,.66)
        if b>=8:
            for x,t,d in M[b%8]: s.n('cl',x-12-(3 if x%12 in (4,9,11) else 4),T+t,d*.9,.42)
            for k in (0,2): s.n('gl',C[3]+12,T+k+.5,.6,.34)
    s.fai(.4)
def milano():
    # Milanopolis: città in movimento. Archi ritmici, batteria, basso elettrico, chitarra, corni col tema
    s=Brano('milanopolis',112,16,dict(vn=(48,40,100,60),vc=(48,80,104,50),ba=(33,62,108,20),eg=(28,96,84,40),co=(60,48,98,70),tr=(56,76,84,70),ar=(49,64,76,90),pf=(0,30,84,50)))
    G=['Am','F','C','G','Am','F','Dm','E']*2
    M=[[(69,0,1),(76,1,1.5),(74,2.5,.5),(72,3,1)],[(72,0,.5),(69,.5,2.5)],[(67,0,1),(72,1,1),(76,2,1),(79,3,1)],[(74,0,3)],[(69,0,1),(76,1,1.5),(77,2.5,.5),(76,3,1)],[(81,0,1),(79,1,.5),(77,1.5,.5),(76,2,1),(72,3,1)],[(74,0,1),(77,1,1),(76,2,.5),(74,2.5,1.5)],[(76,0,2),(80,2,1.5)]]
    for b,a in enumerate(G):
        T=b*4; r,C=B[a]; f=(0,2,1,2,3,2,1,2)
        for e in range(16):
            ac=e%8 in (0,3,6); s.n('vc',C[f[e%8]]-12,T+e*.25,.2,.72 if ac else .46,.006)
            if b>=4: s.n('vn',C[f[(e+2)%8]]+12,T+e*.25,.2,.62 if ac else .38,.006)
        for t in (0,.75,1.5,2.5,3.25): s.n('ba',r if r>=36 else r+12,T+t,.5,.76)
        for t in (0,1.75,2.5): s.n('bat',36,T+t,.2,.78)
        for t in (1,3): s.n('bat',38,T+t,.2,.70)
        for e in range(8): s.n('bat',42 if e!=7 else 46,T+e*.5,.1,.42 if e%2==0 else .28)
        for e in range(16): s.n('bat',70,T+e*.25,.05,.16)
        if b%2==0: 
            for t in (.5,1.25,2.75): 
                for x in C[1:]: s.n('eg',x,T+t,.18,.46)
        for x in C[:3]: s.n('ar',x,T,3.9,.34)
        for x,t,d in M[b%8]:
            s.n('co',x-12,T+t,d*.95,.72)
            if b>=8: s.n('tr',x,T+t,d*.95,.60); s.n('vn',x+12,T+t,d*.95,.5)
        if b%8==7: 
            for k in range(8): s.n('bat',(50,50,48,48,45,45,43,43)[k],T+2+k*.25,.2,.55+.03*k)
        if b%8==0: s.n('bat',49,T,2,.55)
    s.fai(.55)
def polizia():
    # inseguimento: archi a doppia velocità, tamburi, ottoni secchi
    s=Brano('inseguimento',148,16,dict(vn=(48,40,104,50),vc=(48,82,112,50),cb=(43,70,110,40),tb=(57,84,98,60),co=(60,46,100,70),tr=(56,60,88,60),tk=(116,64,118,60),tm=(47,64,110,60),el=(38,64,92,10)))
    G=['Dm','Dm','Bb','Bb','Gm','Gm','A','A']*2; B2=dict(B,Gm=(43,(58,62,67,70)),A=(45,(57,61,64,69)))
    R=[[(62,0,.5),(65,.5,.5),(69,1,1.5),(68,2.5,.5),(69,3,1)],[(74,0,3)],[(70,0,.5),(74,.5,.5),(77,1,1.5),(76,2.5,.5),(74,3,1)],[(70,0,3)],[(67,0,.5),(70,.5,.5),(74,1,1.5),(72,2.5,.5),(70,3,1)],[(74,0,2),(79,2,2)],[(76,0,1),(73,1,1),(69,2,1),(73,3,1)],[(76,0,3.5)]]
    for b,a in enumerate(G):
        T=b*4; r,C=B2[a]
        for e in range(16): 
            ac=e%16 in (0,3,6,10,12); s.n('vc',C[0]-12+(0 if not ac else 0)+(1 if e%16 in (7,15) else 0),T+e*.25,.18,.86 if ac else .5,.005); s.n('vn',C[(0,1,2,1)[e%4]]+12,T+e*.25,.18,.66 if ac else .4,.005)
        for t in (0,.75,1.5,2.5,3): s.n('cb',r if r>=36 else r+12,T+t,.4,.85); s.n('el',r if r>=36 else r+12,T+t,.35,.5)
        for t,v in ((0,1),(.75,.6),(1.5,.8),(2,.6),(2.5,.9),(3.25,.6),(3.5,.7)): s.n('tk',45 if v>.7 else 52,T+t,.5,v*.85)
        for t in (0,2): s.n('tm',38,T+t,.6,.75)
        for t in (1,3): s.n('bat',38,T+t,.2,.62)
        for e in range(16): s.n('bat',42,T+e*.25,.05,.34 if e%2==0 else .2)
        for t in (0,1.5): 
            for x in C[:3]: s.n('tb',x-12,T+t,.35,.72)
        if b>=8:
            for x,t,d in R[b%8]: s.n('co',x,T+t,d*.95,.8); s.n('tr',x+12,T+t,d*.95,.62)
        if b%8==0: s.n('bat',49,T,2,.7)
        if b%8==7: 
            for k in range(12): s.n('tk',50-k//3*3,T+1+k*.25,.3,.5+.04*k)
    s.fai(.6)
def vittoria():
    # fine partita vinta: fanfara breve, non si ripete
    s=Brano('vittoria',120,6,dict(tr=(56,60,104,80),co=(60,46,108,80),tb=(57,84,100,70),ar=(48,64,100,80),ch=(52,64,104,90),tm=(47,64,112,70),gl=(9,96,70,70),cb=(43,64,104,60)))
    for x,t,d in ((67,0,.5),(72,.5,.5),(76,1,.5),(79,1.5,1.5),(76,3,.5),(79,3.5,.5),(84,4,3.5),(81,8,1),(79,9,1),(81,10,1),(83,11,1),(84,12,5)): s.n('tr',x,t,d*.95,.9); s.n('co',x-12,t,d*.95,.85); s.n('ar',x+(0 if x<80 else 0),t,d,.8)
    for t,a in ((0,'C'),(4,'F'),(8,'F'),(10,'G'),(12,'C')):
        r,C=B[a]; d=4 if t in(0,4) else 2 if t<12 else 5
        for x in C: s.n('ar',x,t,d,.66); s.n('ch',x,t,d,.7)
        for x in C[:3]: s.n('tb',x-12,t,d,.66)
        s.n('cb',r if r>=36 else r+12,t,d,.8); s.n('tm',r+(0 if r>=36 else 12),t,1,.9)
    for k in range(16): s.n('tm',43,11+k*.0625*1,.1,.3+.035*k,.002)
    for k,x in enumerate((72,76,79,84,88,91,96)): s.n('gl',x,12+k*.125,2,.6)
    s.n('bat',49,0,3,.6); s.n('bat',49,12,4,.85); s.n('bat',57,12,4,.7)
    s.fai(.7)
if __name__=='__main__':
    for f in (casa,borgo,milano,polizia,vittoria): f()
