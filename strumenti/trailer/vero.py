# set della visuale vera: telefono 360x640 (x3 = 1080x1920) con i comandi a schermo; stesso orologio finto
import sys,os,glob,time,io,traceback,contextlib
PAGV='vero.html?liv='+(sys.argv[2] if len(sys.argv)>2 else '4'); DP=sys.argv[3] if len(sys.argv)>3 else '3'; OR=len(sys.argv)>4
import regia; os.environ['PAG']=PAGV; os.environ['DPR']=DP
from regia import *
D='/tmp/ciak/vero'; os.makedirs(D,exist_ok=True)
with sync_playwright() as p:
    b,pg,e=start(p,854 if OR else 360,480 if OR else 640,touch=True); milan(pg); pg.evaluate('()=>__gela()'); pg.wait_for_timeout(300); print('pronto',flush=True); G={'pg':pg,'e':e}; exec('from regia import *',G)
    while True:
        for f in sorted(glob.glob(D+'/*.py'))[:1]:
            s=open(f).read(); os.rename(f,f+'.fatto'); o=io.StringIO(); t=time.time()
            with contextlib.redirect_stdout(o):
                try: exec(s,G)
                except Exception: traceback.print_exc(file=o)
            open(f[:-3]+'.out','w').write(o.getvalue()+f'\n[{time.time()-t:.1f}s] errori {e[-2:]}\n')
        pg.wait_for_timeout(250)
