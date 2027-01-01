# i due motivetti originali del gioco (MEL e RCK.lead di index.html), stesse note, suonati dall'orchestra
from gioco import *
_=None
MEL=[76,_,79,_,81,79,76,_,74,_,76,_,_,72,_,_,74,_,79,_,78,_,74,_,71,_,74,76,_,_,_,_,72,_,76,_,81,_,79,76,77,_,76,_,74,_,72,_,69,_,72,_,74,_,76,74,72,_,_,_,67,_,_,_]
LEAD=[68,_,_,71,73,_,71,68,66,_,68,_,64,_,_,_,69,_,68,66,64,_,66,_,63,_,_,64,66,_,_,_,68,_,71,_,73,_,76,_,75,_,73,71,73,_,_,_,69,_,71,73,71,_,69,68,68,_,_,_,_,_,_,_]
def note(M):
    P=[i for i,x in enumerate(M) if x is not None]; return [(M[i],i/4,min((P[k+1] if k+1<len(P) else 64)-i,8)/4) for k,i in enumerate(P)]
def borgo():
    s=Brano('borgo-karma',112,20,dict(uk=(24,40,104,40),pz=(45,86,104,50),cl=(40,56,104,64),fl=(73,74,96,70),fi=(49,92,84,70),cb=(32,62,106,30),gl=(9,100,66,60),vn=(48,44,96,70),ob=(41,76,92,64),fs=(78,66,84,60)),7)
    CH=[(60,64,67,72),(55,59,62,67),(57,60,64,69),(53,57,60,65)]; R=[48,43,45,41]; N=note(MEL)
    for b in range(20):
        T=b*4; k=b%4; C=CH[k]; r=R[k]; g=b//4 # giro 0: presentazione; 1 clarinetto+fischio; 2 flauto e oboe; 3 archi e fisarmonica; 4 tutti
        for e in range(8):
            if e in (1,2,3,5,6,7) or e==0:
                for j,x in enumerate(C if e%2==0 else C[::-1]): s.n('uk',x,T+e*.5+j*.028+(.05 if e%2 else 0),.38,(.60 if e%4==2 else .44 if e%2==0 else .34),.006)
        for t,x,v in ((0,r,.78),(1.5,r+7,.5),(2,r,.68),(3.5,r+7,.5)): s.n('cb',x,T+t,.8,v) # lo stesso basso di prima
        s.n('bat',36,T,.2,.46); s.n('bat',36,T+2,.2,.40)
        for t in (1,3): s.n('bat',39,T+t,.1,.34 if g else .2); s.n('bat',37,T+t,.1,.26)
        for e in range(8): s.n('bat',70,T+e*.5+(.05 if e%2 else 0),.1,.18 if e%2==0 else .28)
        if g in (1,2,4):
            for t,x in ((.5,0),(1.5,2),(2.5,1),(3.5,3)): s.n('pz',C[x]+12,T+t,.3,.5)
        if g>=3:
            for x in C[:3]: s.n('fi',x+(12 if x<57 else 0),T,3.7,.36)
        if g==0:
            for t,x in ((0,0),(1,1),(2,2),(3,3)): s.n('gl',C[x]+12,T+t,.9,.42)
    for g in range(5):
        for x,t,d in N:
            q=g*16+t; L=d*.93
            if g==0: s.n('pz',x,q,.35,.62)
            if g==1: s.n('cl',x,q,L,.66); s.n('fs',x+12,q,L,.34)
            if g==2: s.n('fl',x+12 if x<77 else x,q,L,.62); s.n('ob',x,q,L,.44)
            if g==3: s.n('vn',x,q,d*1.0,.66); s.n('vn',x-12,q,d*1.0,.5)
            if g==4: s.n('vn',x,q,d,.66); s.n('cl',x,q,L,.58); s.n('fl',x+12,q,L,.5); s.n('gl',x+12,q,.5,.34)
    for k in range(6): s.n('bat',39 if k%2 else 38,78+k/3,.1,.25+.05*k)
    s.fai(.42)
def milano():
    s=Brano('milanopolis',117,20,dict(vc=(48,82,108,50),vn=(48,38,100,60),ba=(33,62,108,16),gl=(30,26,74,26),gr=(30,100,74,26),co=(60,46,104,70),tr=(56,76,86,70),tb=(57,88,84,60),ar=(49,64,76,90),pf=(48,50,100,76),ch=(52,64,92,90),vl=(40,56,96,76),pz=(45,70,110,60),tm=(47,64,100,60)),9)
    R=[37,33,35,32]; C5=[(49,56),(45,52),(47,54),(44,51)]; TR=[(56,61,64,68),(57,61,64,69),(59,63,66,71),(56,60,63,68)]; N=note(LEAD)
    for b in range(20):
        T=b*4; k=b%4; r=R[k]; c=TR[k]; g=b//4 # 0 pianoforte e archi; 1 corno; 2 violini + chitarre; 3 respiro; 4 tutti
        if g!=3:
            for e in range(16): ac=e%8 in (0,3,6); s.n('vc',(c[0]-12,c[0]-12,c[1]-12,c[0]-12,c[2]-12,c[0]-12,c[1]-12,c[2]-12)[e%8],T+e*.25,.2,(.76 if ac else .48)*(.8 if g==0 else 1),.005)
        else:
            for x in c[:3]: s.n('ar',x,T,3.95,.5); s.n('ch',x,T,3.95,.46)
            for e in range(8): s.n('pz',(c[0],c[1],c[2],c[3],c[2],c[1],c[2],c[1])[e],T+e*.5,.4,.62)
        rr=r if r>=33 else r+12
        if g: 
            for e in range(8): s.n('ba',rr,T+e*.5,.44,.80 if e%4==0 else .62) if g!=3 else None
            if g==3: s.n('ba',rr,T,3.6,.7)
        if g in (1,2,4):
            for t in (0,2,2.5): s.n('bat',36,T+t,.2,.80)
            for t in (1,3): s.n('bat',38,T+t,.2,.74)
            for e in range(8): s.n('bat',42 if g<4 else 51,T+e*.5,.1,.42 if e%2==0 else .28)
        elif g==0:
            for t in (0,2): s.n('tm',r+12 if r<36 else r,T+t,.8,.5)
        else: s.n('tm',r+12 if r<36 else r,T,1,.5); [s.n('bat',42,T+e,.05,.25) for e in range(4)]
        if g in (2,4): # le chitarre della vecchia versione, ma dentro l'orchestra
            A=(r+12,r+19,r+24)
            if g==2:
                for x in A: s.n('gl',x,T,.8,.66); s.n('gr',x,T+.01,.8,.66)
                for e in range(2,8): [ (s.n('gl',x,T+e*.5,.12,.5),s.n('gr',x,T+e*.5+.008,.12,.5)) for x in A[:2]]
            else:
                for t in (0,2): [ (s.n('gl',x,T+t,1.85,.62),s.n('gr',x,T+t+.01,1.85,.62)) for x in A]
                for x in c[:3]: s.n('tb',x-12,T,1.8,.6); s.n('tb',x-12,T+2,1.8,.6); s.n('ch',x,T,3.9,.56)
        if b%4==0 and g in (1,2,4): s.n('bat',49,T,2,.6)
        if b in (7,15): [s.n('bat',(50,50,48,48,45,45,43,43)[q],T+2+q*.25,.2,.6+.03*q) for q in range(8)]
        if b==15: [s.n('bat',38,T+q*.25,.1,.2+.04*q) for q in range(8)]
    for g in range(5):
        for x,t,d in N:
            q=g*16+t; L=d*.95
            if g==0: s.n('pf',x-12,q,d*1.02,.62); s.n('vl',x,q,d*1.02,.6)
            if g==1: s.n('co',x-12,q,L,.84); s.n('pf',x,q,d,.4)
            if g==2: s.n('vn',x,q,L,.72); s.n('vn',x+12,q,L,.6); s.n('co',x-12,q,L,.6)
            if g==3: s.n('vl',x+12 if x<70 else x,q,L,.74)
            if g==4: s.n('tr',x,q,L,.74); s.n('co',x-12,q,L,.8); s.n('vn',x+12,q,L,.7); s.n('vn',x,q,L,.6)
    s.fai(.55)
if __name__=="__main__": borgo(); milano()
