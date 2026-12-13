import trimesh, numpy as np, json, sys
from matplotlib.path import Path
import fast_simplification as fs, os
LOD=os.environ.get('LOD')=='1'
s=trimesh.load('/tmp/punto/in.glb'); g0=list(s.geometry.values())[0]
T=s.graph[s.graph.nodes_geometry[0]][0]; g0=g0.copy(); g0.apply_transform(T)
xmin,xmax=2.0,52.5331; S=4.03/(xmax-xmin); xc=(xmin+xmax)/2; zc=-14.305; DZ=0.06
V=g0.vertices; G=np.c_[(V[:,2]-zc)*S, (V[:,1]-2.0)*S, -(V[:,0]-xc)*S+DZ]
g=trimesh.Trimesh(G,g0.faces,process=False)
comps=trimesh.graph.connected_component_labels(g.face_adjacency,node_count=len(g.faces)); cnt=np.bincount(comps); body=np.argmax(cnt)
fc=g.triangles_center; fn=g.face_normals
MATS=['paint','glass','trim','chrome','head','tail','grille']
lab=np.full(len(g.faces),2); keep=np.ones(len(g.faces),bool)
wz=[-(13.05-xc)*S+DZ,-(44.45-xc)*S+DZ]; wy=4.3*S
for c in range(len(cnt)):
    idx=np.where(comps==c)[0]
    if c==body: lab[idx]=0; continue
    P=g.vertices[np.unique(g.faces[idx])]; mn,mx=P.min(0),P.max(0); ctr=(mn+mx)/2; sz=mx-mn
    if any(abs(ctr[2]-zz)<0.45 and abs(ctr[1]-wy)<0.45 and abs(ctr[0])>0.4 and sz.max()<0.78 for zz in wz): keep[idx]=False; continue
    if abs(ctr[0])>0.82 and 0.85<ctr[1]<1.12 and 0.3<ctr[2]<0.8: lab[idx]=0; continue   # specchietti del modello: colore auto
    if sz[0]>1.2 and sz[1]<0.15 and ctr[1]<0.25: lab[idx]=2
lab[comps==body]=0
mesh=trimesh.Trimesh(g.vertices,g.faces[keep],process=False); lab=lab[keep]; BODY=comps[keep]==body
if LOD:  # versione telefono: si alleggerisce PRIMA di disegnare vetri, fari e linee, così i bordi restano netti
    VV=[];FF=[];LL=[];BB=[];base=0
    for isb in (True,False):
        for k in np.unique(lab[BODY==isb]):
            sel=(BODY==isb)&(lab==k); sub=trimesh.Trimesh(mesh.vertices,mesh.faces[sel],process=False); sub.remove_unreferenced_vertices(); sub.merge_vertices()
            if len(sub.faces)>300:
                v2,f2=fs.simplify(sub.vertices.astype(np.float32),sub.faces.astype(np.int32),target_reduction=0.72); sub=trimesh.Trimesh(v2,f2,process=False)
            VV.append(sub.vertices);FF.append(sub.faces+base);LL.append(np.full(len(sub.faces),k));BB.append(np.full(len(sub.faces),isb)); base+=len(sub.vertices)
    mesh=trimesh.Trimesh(np.vstack(VV),np.vstack(FF),process=False); lab=np.concatenate(LL); BODY=np.concatenate(BB)
def vnorm(V,F): return trimesh.Trimesh(V,F,process=False).vertex_normals
# taglio esatto dei triangoli lungo f=0: dove f>0 diventa newlab (solo facce della carrozzeria ancora vernice)
def cut(V,F,L,B,f,newlab,frm=0):
    fv=f(V,F); Vn=list(V); Fn=[];Ln=[];Bn=[]; cache={}
    def mid(i,j):
        k=(min(i,j),max(i,j))
        if k not in cache:
            t=fv[i]/(fv[i]-fv[j]); Vn.append(V[i]+(V[j]-V[i])*t); cache[k]=len(Vn)-1
        return cache[k]
    for tri,l,bb in zip(F,L,B):
        if not (bb and l==frm): Fn.append(list(tri));Ln.append(l);Bn.append(bb); continue
        p=[fv[v]>0 for v in tri]
        if all(p) or not any(p): Fn.append(list(tri));Ln.append(newlab if all(p) else l);Bn.append(bb); continue
        for r in range(3):
            q=[p[(r+k)%3] for k in range(3)]
            if q[0]!=q[1] and q[0]!=q[2]: break
        a0,a1,a2=[tri[(r+k)%3] for k in range(3)]; m1=mid(a0,a1); m2=mid(a0,a2)
        la=newlab if q[0] else l; lb=l if q[0] else newlab
        Fn+=[[a0,m1,m2],[m1,a1,a2],[m1,a2,m2]]; Ln+=[la,lb,lb]; Bn+=[bb,bb,bb]
    return np.array(Vn),np.array(Fn),np.array(Ln),np.array(Bn)
def beltY(z): return 0.99+0.07*np.clip((0.4-z)/2.2,0,1)
def fglass(V,F):
    n=vnorm(V,F); ws=np.minimum(0.95-n[:,1], np.minimum(V[:,2]+0.2, 1.25-V[:,2])); return np.minimum(np.minimum(V[:,1]-beltY(V[:,2]), np.maximum(0.80-n[:,1], ws)), 1.455-V[:,1]) # 13/12: anche il parabrezza (molto inclinato) è vetro
def frame(d,C,hw):
    d=np.array(d,float); d/=np.linalg.norm(d); up=np.array([0,1,0.]); xa=np.cross(up,d); xa/=np.linalg.norm(xa); ya=np.cross(d,xa); return d,xa,ya,hw*700/1200,np.array(C)
def circf(px,py,rpx,d,C,hw,mirror):
    d,xa,ya,hh,C=frame(d,C,hw); px=(1200-px) if mirror else px; c=np.array([(px/1200*2-1)*hw,(1-py/700*2)*hh]); r=rpx/600*hw
    def f(V,F):
        R=V-C; uv=np.c_[R@xa,R@ya]; return np.minimum(r-np.linalg.norm(uv-c,axis=1),(vnorm(V,F)@d)-0.1)
    return f
def projf(poly_px,d,C,hw,mirror,inset=0.0):
    d=np.array(d,float); d/=np.linalg.norm(d); up=np.array([0,1,0.]); xa=np.cross(up,d); xa/=np.linalg.norm(xa); ya=np.cross(d,xa); hh=hw*700/1200; C=np.array(C)
    Q=np.array([[(((1200-px) if mirror else px)/1200*2-1)*hw,(1-py/700*2)*hh] for px,py in poly_px]); pth=Path(Q)
    def f(V,F):
        R=V-C; uv=np.c_[R@xa,R@ya]; ins=pth.contains_points(uv); dmin=np.full(len(V),1e9)
        for i in range(len(Q)):
            A=Q[i];Bq=Q[(i+1)%len(Q)]; AB=Bq-A; t=np.clip(((uv-A)@AB)/(AB@AB),0,1); dmin=np.minimum(dmin,np.linalg.norm(uv-(A+t[:,None]*AB),axis=1))
        return np.minimum(np.where(ins,dmin,-dmin)-inset,(vnorm(V,F)@d)-0.15)
    return f
V,F,L,B=mesh.vertices.copy(),mesh.faces.copy(),lab.copy(),BODY.copy()
V,F,L,B=cut(V,F,L,B,fglass,1)
HEAD=[(258,160),(285,215),(318,285),(360,360),(375,392),(340,396),(300,385),(262,360),(240,320),(232,265),(240,205)]
TAIL=[(190,200),(260,210),(290,230),(292,330),(270,345),(200,330),(185,280)]
HD=([0,0.574,0.819],[0,0.6,1.7+DZ],1.2)
def subdiv(V,F,L,B,sel):
    Vn=list(V); cache={}; Fn=[];Ln=[];Bn=[]
    def m(i,j):
        k=(min(i,j),max(i,j))
        if k not in cache: Vn.append((V[i]+V[j])/2); cache[k]=len(Vn)-1
        return cache[k]
    for t,(tri,l,bb) in enumerate(zip(F,L,B)):
        if not sel[t]: Fn.append(list(tri));Ln.append(l);Bn.append(bb); continue
        a,b,c=tri; ab,bc,ca=m(a,b),m(b,c),m(c,a)
        Fn+=[[a,ab,ca],[ab,b,bc],[ca,bc,c],[ab,bc,ca]]; Ln+=[l]*4; Bn+=[bb]*4
    # chiude le crepe: i vicini con un lato spezzato vengono divisi in due/tre
    Fo=[];Lo=[];Bo=[]
    for tri,l,bb in zip(Fn,Ln,Bn):
        e=[cache.get((min(tri[i],tri[(i+1)%3]),max(tri[i],tri[(i+1)%3]))) for i in range(3)]
        if all(x is None for x in e): Fo.append(tri);Lo.append(l);Bo.append(bb); continue
        # ventaglio dal vertice: poligono con i punti medi inseriti
        poly=[]
        for i in range(3):
            poly.append(tri[i])
            if e[i] is not None: poly.append(e[i])
        for k in range(1,len(poly)-1): Fo.append([poly[0],poly[k],poly[k+1]]);Lo.append(l);Bo.append(bb)
    return np.array(Vn),np.array(Fo),np.array(Lo),np.array(Bo)
for mir in (False,True):
    for it in range(2):
        near=projf(HEAD,*HD,mir,inset=-0.008)(V,F)>0
        sel=B&(L==0)&near[F].any(1); V,F,L,B=subdiv(V,F,L,B,sel)
print('dopo suddivisione',len(F))
for mir in (False,True):
    V,F,L,B=cut(V,F,L,B,projf(HEAD,*HD,mir),3)             # cornice argento
    V,F,L,B=cut(V,F,L,B,projf(HEAD,*HD,mir,inset=0.010),2,frm=3)   # interno scuro (fumé)
    for (cx,cy,rr) in ((265,318,21),(307,348,18)):
        V,F,L,B=cut(V,F,L,B,circf(cx,cy,rr+5,*HD,mir),3,frm=2)   # anello cromato
        V,F,L,B=cut(V,F,L,B,circf(cx,cy,rr,*HD,mir),4,frm=3)     # lente accesa
    V,F,L,B=cut(V,F,L,B,circf(347,377,8,*HD,mir),6,frm=2)  # freccia arancione
    V,F,L,B=cut(V,F,L,B,projf(TAIL,[0,0.17,-0.985],[0,0.75,-2.0+DZ],1.2,mir),5)
# --- 5 porte (13/12): linee delle portiere uguali alle porte che si aprono nel gioco, montante centrale nero, maniglie
def arcpts():
    import math
    a0=math.atan2(0.42-0.31,-0.80+1.31); a1=math.atan2(0.828-0.31,-1.27+1.31); return [(-1.31+0.52*math.cos(a0+(a1-a0)*t/8),0.31+0.52*math.sin(a0+(a1-a0)*t/8)) for t in range(9)]
DOORS=[[(-0.37,0.42),(0.63,0.42),(0.63,0.99),(0.3275,1.40),(-0.37,1.40)],
       [(-0.45,0.42)]+arcpts()+[(-1.27,0.99),(-1.024,1.40),(-0.45,1.40)]]
def sdf(poly,sx,off):
    Q=np.array(poly); pth=Path(Q)
    def f(V,F):
        uv=V[:,[2,1]]; ins=pth.contains_points(uv); dmin=np.full(len(V),1e9)
        for i in range(len(Q)):
            A=Q[i];Bq=Q[(i+1)%len(Q)]; AB=Bq-A; t=np.clip(((uv-A)@AB)/(AB@AB),0,1); dmin=np.minimum(dmin,np.linalg.norm(uv-(A+t[:,None]*AB),axis=1))
        n=vnorm(V,F); return np.minimum(np.minimum(np.where(ins,dmin,-dmin)+off, V[:,0]*sx-0.5), n[:,0]*sx+0.2)
    return f
def boxf(z0,z1,y0,y1,sx):
    def f(V,F):
        n=vnorm(V,F); return np.minimum.reduce([V[:,2]-z0,z1-V[:,2],V[:,1]-y0,y1-V[:,1],V[:,0]*sx-0.5,n[:,0]*sx-0.25])
    return f
for sx in (1,-1):
    for d in DOORS:
        V,F,L,B=cut(V,F,L,B,sdf(d,sx,0.006),9)          # dentro la porta + bordo
        V,F,L,B=cut(V,F,L,B,sdf(d,sx,-0.006),0,frm=9)   # dentro la porta torna vernice: resta solo la riga
        L[L==9]=2
    for it in range(2): near=boxf(-0.50,-0.32,0.9,1.5,sx)(V,F)>-0.01; V,F,L,B=subdiv(V,F,L,B,B&(L==1)&near[F].any(1))
    V,F,L,B=cut(V,F,L,B,boxf(-0.475,-0.345,0.9,1.5,sx),2,frm=1)   # montante centrale nero tra i finestrini
    for z0 in (-0.34,-0.62):   # maniglie più grandi (16 x 4,5 cm), cromate
        for it in range(2): near=boxf(z0-0.02,z0+0.18,0.90,0.99,sx)(V,F)>-0.005; V,F,L,B=subdiv(V,F,L,B,B&(L==0)&near[F].any(1))
        V,F,L,B=cut(V,F,L,B,boxf(z0,z0+0.16,0.92,0.965,sx),3)
print('5 porte',len(F))
mesh=trimesh.Trimesh(V,F,process=False); lab=L; dec=[]
print('labels',np.bincount(lab,minlength=7))
parts=[(mesh,lab)]+[(m,np.full(len(m.faces),l)) for m,l in dec]
def groups(lod):
    out=[]
    for m,lb in parts:
        for k in np.unique(lb):
            sub=trimesh.Trimesh(m.vertices,m.faces[lb==k],process=False); sub.remove_unreferenced_vertices(); sub.merge_vertices()
            if lod and len(sub.faces)>300:
                v2,f2=fs.simplify(sub.vertices.astype(np.float32),sub.faces.astype(np.int32),target_reduction=0.62); sub=trimesh.Trimesh(v2,f2,process=False)
            out.append((sub,k))
    return out
def pack(lod):
    P=[];N=[];M=[];I=[];base=0
    for sub,k in groups(lod):
        P.append(sub.vertices); N.append(sub.vertex_normals); M.append(np.full(len(sub.vertices),k)); I.append(sub.faces+base); base+=len(sub.vertices)
    P=np.vstack(P);N=np.vstack(N);M=np.concatenate(M);I=np.vstack(I)
    return P,N,M,I
SRC='/tmp/punto/' if LOD else '/home/claude/karmapolis0.48/auto/'
j=json.load(open(SRC+'auto.json')); b=bytearray(open(SRC+'auto.bin','rb').read())
for nm,lod in (('punto',False),('punto_lo',False)):   # 13/12: sul telefono la stessa (alleggerita si rompevano le linee delle portiere)
    P,N,M,I=pack(lod); n=len(P); i32=n>65535
    def add(arr):
        global b
        while len(b)%4: b.append(0)
        off=len(b); b+=arr.tobytes(); return off
    c={'n':n}
    c['pos']=[add(np.round(P*1000).astype(np.int16).ravel()),P.size]
    c['nor']=[add(np.clip(np.round(N*127),-127,127).astype(np.int8).ravel()),N.size]
    c['mat']=[add(M.astype(np.uint8)),n]
    c['ind']=[add(I.astype(np.uint32 if i32 else np.uint16).ravel()),I.size]; c['i32']=bool(i32); c['tris']=len(I)
    j['cars'][nm]=c; print(nm,n,len(I),np.bincount(M[I[:,0]],minlength=7), P.min(0).round(3),P.max(0).round(3))
open('/tmp/punto/auto.bin','wb').write(b); json.dump(j,open('/tmp/punto/auto.json','w'),separators=(',',':'))
# preview glb
cols=np.array([[40,90,200],[18,26,38],[45,45,52],[200,204,210],[255,244,194],[216,48,42],[255,165,58]],np.uint8)
P,N,M,I=pack(False); u=trimesh.Trimesh(P[I.ravel()],np.arange(I.size).reshape(-1,3),process=False); u.visual.vertex_colors=np.c_[cols[M[I.ravel()]],np.full(I.size,255,np.uint8)]; u.export('/tmp/punto/prev_lo.glb' if LOD else '/tmp/punto/prev2.glb')
