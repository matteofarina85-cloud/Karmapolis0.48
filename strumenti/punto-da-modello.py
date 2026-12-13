import trimesh, numpy as np, json, sys
from matplotlib.path import Path
import fast_simplification as fs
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
def vnorm(V,F): return trimesh.Trimesh(V,F,process=False).vertex_normals
# taglio esatto dei triangoli lungo f=0: dove f>0 diventa newlab (solo facce della carrozzeria ancora vernice)
def cut(V,F,L,B,f,newlab):
    fv=f(V,F); Vn=list(V); Fn=[];Ln=[];Bn=[]; cache={}
    def mid(i,j):
        k=(min(i,j),max(i,j))
        if k not in cache:
            t=fv[i]/(fv[i]-fv[j]); Vn.append(V[i]+(V[j]-V[i])*t); cache[k]=len(Vn)-1
        return cache[k]
    for tri,l,bb in zip(F,L,B):
        if not (bb and l==0): Fn.append(list(tri));Ln.append(l);Bn.append(bb); continue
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
    n=vnorm(V,F); return np.minimum(np.minimum(V[:,1]-beltY(V[:,2]), 0.80-n[:,1]), 1.455-V[:,1])
def projf(poly_px,d,C,hw,mirror):
    d=np.array(d,float); d/=np.linalg.norm(d); up=np.array([0,1,0.]); xa=np.cross(up,d); xa/=np.linalg.norm(xa); ya=np.cross(d,xa); hh=hw*700/1200; C=np.array(C)
    Q=np.array([[(((1200-px) if mirror else px)/1200*2-1)*hw,(1-py/700*2)*hh] for px,py in poly_px]); pth=Path(Q)
    def f(V,F):
        R=V-C; uv=np.c_[R@xa,R@ya]; ins=pth.contains_points(uv); dmin=np.full(len(V),1e9)
        for i in range(len(Q)):
            A=Q[i];Bq=Q[(i+1)%len(Q)]; AB=Bq-A; t=np.clip(((uv-A)@AB)/(AB@AB),0,1); dmin=np.minimum(dmin,np.linalg.norm(uv-(A+t[:,None]*AB),axis=1))
        return np.minimum(np.where(ins,dmin,-dmin),(vnorm(V,F)@d)-0.15)
    return f
V,F,L,B=mesh.vertices.copy(),mesh.faces.copy(),lab.copy(),BODY.copy()
V,F,L,B=cut(V,F,L,B,fglass,1)
HEAD=[(250,130),(275,190),(310,270),(355,350),(380,400),(330,408),(270,402),(225,392),(208,340),(206,270),(222,190)]
TAIL=[(190,200),(260,210),(290,230),(292,330),(270,345),(200,330),(185,280)]
for poly,dd,C,l in ((HEAD,[0,0.574,0.819],[0,0.6,1.7+DZ],4),(TAIL,[0,0.17,-0.985],[0,0.75,-2.0+DZ],5)):
    for mir in (False,True): V,F,L,B=cut(V,F,L,B,projf(poly,dd,C,1.2,mir),l)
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
j=json.load(open('/home/claude/karmapolis0.48/auto/auto.json')); b=bytearray(open('/home/claude/karmapolis0.48/auto/auto.bin','rb').read())
for nm,lod in (('punto',False),('punto_lo',True)):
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
cols=np.array([[40,90,200],[18,26,38],[45,45,52],[200,204,210],[255,244,194],[216,48,42],[24,24,28]],np.uint8)
P,N,M,I=pack(False); u=trimesh.Trimesh(P[I.ravel()],np.arange(I.size).reshape(-1,3),process=False); u.visual.vertex_colors=np.c_[cols[M[I.ravel()]],np.full(I.size,255,np.uint8)]; u.export('/tmp/punto/prev2.glb')
