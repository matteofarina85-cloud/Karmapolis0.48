# incidente originale: colpo sordo + lamiera (modi inarmonici) + vetri e detriti (Sonniss, gia' in licenza) + due rimbalzi
import numpy as np, subprocess, wave
r=48000; R=np.random.default_rng(7); G='/home/claude/karmapolis0.48/suoni/'
def carica(f):
    b=subprocess.run(['ffmpeg','-loglevel','error','-i',G+f+'.mp3','-ac','1','-ar',str(r),'-f','f32le','-'],capture_output=True).stdout; x=np.frombuffer(b,np.float32).astype(float); i=np.argmax(np.abs(x)>.02*np.abs(x).max()); x=x[i:]; return x/np.abs(x).max()
def fir(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/r); return np.fft.irfft(X/(1+(lo/np.maximum(f,1))**4)**.5/(1+(f/hi)**4)**.5,len(x))
def tonfo(d,f0,f1):
    t=np.arange(int(d*r))/r; f=f1+(f0-f1)*np.exp(-t*28); return np.sin(2*np.pi*np.cumsum(f)/r)*np.exp(-t*9)*np.minimum(1,t/.002)
def lamiera(d,base,n,k):
    t=np.arange(int(d*r))/r; y=np.zeros_like(t)
    for i in range(n):
        f=base*(1+i*.83+R.uniform(-.25,.25))**1.18; y+=R.uniform(.4,1)*np.sin(2*np.pi*f*t*(1-.02*np.exp(-t*9))+R.uniform(0,6.3))*np.exp(-t*(k+i*1.6))/(1+i*.22)
    g=fir(R.normal(size=len(t)),140,1400)*np.exp(-t*11); g*=1+.9*np.abs(fir(R.normal(size=len(t)),2,45))/.05; return y/np.abs(y).max()+1.1*g/np.abs(g).max()
def botta(nome,sc,durata=3.0):
    o=np.zeros(int(durata*r)); 
    def m(x,t,v): i=int(t*r); n=min(len(x),len(o)-i); o[i:i+n]+=x[:n]*v
    forte,inc,vet,lie=map(carica,('urto_forte','incidente','vetri','urto_leggero'))
    m(tonfo(.5,sc['f']*1.9,70),0,.5); m(lamiera(1.9,sc['b'],11,3.6),.004,1.15); m(fir(forte,120,9000),0,.8); m(inc,.02,.55*sc['i']); m(vet,.07,sc['v'])
    m(lamiera(.9,sc['b']*1.25,8,8),.74,.30); m(tonfo(.35,80,45),.74,.35); m(lie,1.3,.32); m(lamiera(.7,sc['b']*1.6,7,10),1.48,.17)
    o=np.tanh(o*1.5)/np.tanh(1.5); o*=np.minimum(1,(len(o)-np.arange(len(o)))/(r*.5)); o=o/np.abs(o).max()*.93
    d=int(.011*r); S=np.stack([o,np.concatenate([np.zeros(d),o[:-d]])*.35+o*.7],1); w=wave.open(f'/home/claude/suoni/{nome}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(r); w.writeframes((np.clip(S,-1,1)*32767).astype(np.int16).tobytes()); w.close()
    e=[20*np.log10(np.sqrt((o[int(t*r):int((t+.2)*r)]**2).mean())+1e-6) for t in np.arange(0,2,.2)]; X=np.abs(np.fft.rfft(o[:r]))**2; f=np.fft.rfftfreq(r,1/r); print(nome,[round(q) for q in e],'150-900 Hz:',round(X[(f>150)&(f<900)].sum()/X.sum()*100),'%')
botta('1-botta-piena',dict(f=130,b=170,i=1,v=.28)); botta('2-frontale-con-vetri',dict(f=150,b=210,i=.8,v=.62)); botta('3-tamponamento',dict(f=105,b=140,i=.35,v=.08),2.2)
