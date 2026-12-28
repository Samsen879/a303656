"""Here: python3 -I -B -S code/bandplan.py 3072 11 256 0 >.work/bandplan_3072_11_256_0.txt"""
from fractions import Fraction as F
from math import ceil
from pathlib import Path
from functools import cache
import sys, time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from matchcap import fees,prices
from chargeplan import outer,pre,A,first
from taprows import better
from tapcap import parameters
from flataudit import root,Z,schur,sqrtup
def hull(candidates):
    # Both coordinates are costs. The other entries merely identify a witness.
    L=[]
    for p in sorted(candidates):
        x,y=p[:2]
        if L and (x==L[-1][0] or y>=L[-1][1]):continue
        while len(L)>=2:
            a,b=L[-2][:2];u,v=L[-1][:2]
            if (u-a)*(y-v)>(x-u)*(v-b):break
            L.pop()
        L.append(p)
    return L
def names(c):
    r=0 if c==0 else 4
    return tuple(f'exact{l}_{i}_{r}' for l in (226,256) for i in range(5))
def prices18(j):
    r={}
    for row in (root/'missingtop.txt').read_text().splitlines()[1:]:
        z,b,*_,v=map(int,row.split())
        if j<=z<288:r[b]=r.get(b,0)+v*(Z//10**18)
    assert set(r)==set(range(19,49))
    for i in range(18,49,2):
        assert sum(x for b,x in r.items() if b>i)==Z*fees()[j,i]
    return r
def partial(j,c):
    Y,B,R,m,late=better(j,384,names(c))
    i=Y.index(20);Y=Y[i:];R=R[i:]
    assert Y==list(range(20,57-(256-j)//10)) and m==40
    assert B[0]==18 and B[B.index(48)+1:]==[50,52,54,56,58,60,62,64,0]
    lo,_=outer(j,Y,m)
    T=first(Y,B,R)
    # The fixed lower component is live before the first real dyadic band.
    H=len(Y)
    X=[[[(T[0][i]+ceil(Z*sqrtup(F(lo[i],Z))),0,0,t)] for i,t in enumerate(Y)]]
    X.insert(0,[[] for _ in Y])
    fee=prices18(j)
    occ=0
    for b in range(19,49):
        fresh=(b-1) in B
        M=B.index(b) if b in B else -1
        xnew=[[],[]];L=[[],[]]
        k=8*(b-19);last=k+8+int(b==48)
        for i,t in enumerate(Y):
            # t is unchanged on sub-bands inside the same group.
            for bit in (0,1):
                a=X[bit][i]
                L[bit]=hull(L[bit]+a) if fresh else a
            r,s=prices(j,t,c,True)
            q1=sum(r[k:last])
            q2=sum(s[k:last])
            assert 0<q2<=q1
            u=T[M][i] if M>=0 else 0
            for flag in (0,1):
                buf=[]
                for bit in (0,1):
                    z=q1 if not flag else q2+(r[k]-s[k] if not bit else 0)
                    assert q2<=z<=q1
                    for x,y,mask,P in L[bit]:
                        buf.append((x+u+flag*fee[b],y+z,(mask<<1)|flag,P*64+t if fresh else P))
                xnew[flag].append(hull(buf))
        X=xnew
        occ=max(occ,max(map(len,X[0]+X[1])))
        assert all(X[f][i] for f in (0,1) for i in range(H))
    L=hull(p for G in X for row in G for p in row)
    print('bounds',j,c,'grid',len(Y),len(B),'hull',len(L),'peak',occ,'late',late,flush=True)
    return Y,B,late,L
def choose(n,r,j,c):
    Y,B,late,L=partial(j,c)
    q=F(ceil(schur(48)*10**12),10**12)
    D=F(1,5)-F('.000369633')-A-F(late,Z)-F(1,10**15)-F(1,10**24)
    # Upward rounding to 1e-24 already paid for the small-q root.
    from shortcheck import budget
    target=budget(j)
    pts=[(F(x,Z),sqrtup(F(y,Z)+q*q),x,y,m,d) for x,y,m,d in L]
    for size,sig in parameters(n,r):
        for pos in {0:(0,2),1:(1,),2:(3,),4:(0,1,2,3)}[c]:
            P,H=pre(size,sig)[pos]
            w,f,h,x,y,mask,t=min((f+sqrtup(P+2*H*h+h*h),f,h,x,y,a,b) for f,h,x,y,a,b in pts)
            u=ceil((D-w)*10**8)-1-target
            plan=[]
            for _ in range(B.index(48)+1):
                plan.insert(0,t%64);t//=64
            assert t==0 and sorted(plan)==plan and plan[0]>=20 and plan[-1]<=Y[-1]
            print('win',size,sig,pos,u,x,y,format(mask,'030b'),*plan,flush=True)
if __name__=='__main__':
    t0=time.process_time()
    choose(*map(int,sys.argv[1:]))
    print('cpu',time.process_time()-t0,file=sys.stderr)
