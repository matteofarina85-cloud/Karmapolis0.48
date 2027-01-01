# controllo fotogramma per fotogramma: tremolio (A-B-A-B) e scatti brevi (qualcosa cambia di colpo in una zona dell'immagine per pochi fotogrammi)
import subprocess,sys,numpy as np
for f in sys.argv[1:]:
    b=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-vf','scale=160:160,format=gray','-f','rawvideo','-'],capture_output=True).stdout; x=np.frombuffer(b,np.uint8).reshape(-1,160,160).astype(float)
    a=np.abs(x[1:]-x[:-1]).mean((1,2))[1:]; c=np.abs(x[2:]-x[:-2]).mean((1,2)); q=(a>1.15*c)&(a>1.5)
    z=np.abs(x[1:]-x[:-1]).reshape(-1,8,20,8,20).mean((2,4)).reshape(len(x)-1,-1) # 64 zone
    s=[]
    for i in range(len(z)):
        v=np.concatenate([z[max(0,i-9):max(0,i-1)],z[i+2:i+10]]); m=np.median(v,0) if len(v) else z[i]; w=np.sort((z[i]-3.2*m-12))[-5:]
        if (w>0).all(): s.append(round((i+1)/30,2))
    print(f"{f.split('/')[-1]:18} {'TREMA' if q.mean()>.1 else 'fermo':6} {q.mean()*100:3.0f}%  scatti a {s[:14]}")
