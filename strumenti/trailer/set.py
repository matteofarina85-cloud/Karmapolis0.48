# set sempre acceso: esegue i copioni che trova in /tmp/ciak/*.py (pg e ev già pronti)
import glob,traceback,io,contextlib
from regia import *
os.makedirs('/tmp/ciak',exist_ok=True); MIL=sys.argv[1]!='casa'; D=f'/tmp/ciak/{sys.argv[1]}'; os.makedirs(D,exist_ok=True)
with sync_playwright() as p:
    b,pg,e=apri(p,mil=MIL); pg.evaluate("()=>__gela()"); pg.wait_for_timeout(300); print('pronto',flush=True); G={'pg':pg,'e':e}; exec('from regia import *',G)
    while True:
        for f in sorted(glob.glob(D+'/*.py'))[:1]:
            s=open(f).read(); os.rename(f,f+'.fatto'); o=io.StringIO(); t=time.time()
            with contextlib.redirect_stdout(o):
                try: exec(s,G)
                except Exception: traceback.print_exc(file=o)
            open(f[:-3]+'.out','w').write(o.getvalue()+f'\n[{time.time()-t:.1f}s] errori {e[-2:]}\n')
        pg.wait_for_timeout(250)
