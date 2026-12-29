"""Here: python3 -I -B -S code/quantileprice.py 31 | cmp - code/receipts/quantileprice31.txt"""
from collections import defaultdict,Counter
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linechoice import U,run

def sortedbound(N,R,a):
    # (v,y,d,key) with d<=y. Thresholds are lower grid values.
    if not a:return N*N
    Y=defaultdict(int);D=defaultdict(int);L=defaultdict(int)
    for v,y,d,key in a:
        Y[(y<<40)//v]+=v
        D[(d<<40)//v]+=v
        L[key]+=v
    by=sorted(Y.items(),reverse=True);bd=sorted(D.items(),reverse=True)
    lengths=sorted(L.values())
    A=0;best=N*N;F=0;n=N*U;r=R*U
    while lengths:
        u=lengths.pop()
        m=u
        while m:
            assert bd[-1][0]<=by[-1][0]
            t=min(by[-1][1],bd[-1][1],m)
            m-=t;A+=t
            for s in [by,bd]:
                price,f=s.pop()
                if f>t:s.append((price,f-t))
                if s is by:n-=price*t
                else:r-=price*t
            assert n>=0 and r>=0
            val=((n*n+(2*r*A<<40)+(1<<80)-1)>>80)+F+(u-m)**2
            if val>best:best=val
        F+=u*u
    assert not by and not bd
    return best

def pay(rows,c,top,div,stats,limit=False):
    a=[];diff=defaultdict(int);N=R=0;Z=0;old=0
    gain=defaultdict(int)
    for name,(v,y,b,o,m,mask) in rows:
        key,delta=name if limit else (name,m)
        z=(c&mask).bit_count()==1
        old+=(o if z else b)+1
        d=min(y,m,delta)
        N+=y+1;R+=d+1
        if z:
            a.append((v+1,y+1,d+1,key))
            diff[key]+=max(0,v-d)
            Z+=max(0,v-y)
            gain[key]+=max(0,v-y)
    total=N+Z
    best=sortedbound(N,R,a)
    upper=0
    groups=defaultdict(int)
    base=T=R1=A=0
    pair=total*total-sum(g*(Z-g) for g in gain.values())
    for name,(v,y,b,o,m,mask) in rows:
        key,delta=name if limit else (name,m)
        z=(c&mask).bit_count()==1
        d=min(y,m,delta)
        # H=top/div. Accumulate upper ceilings by item.
        nz=min(((m+1)*top+div-1)//div,(y+1)*N+(d+1)*(Z-(max(0,v-y) if z else 0)))
        price=0
        if z:
            price=min(((v+1)*top+div-1)//div,(v+1)*(R+diff[key]-max(0,d-v)))
        upper+=max(price,nz)
        base+=min(m*top//div,y*(N-len(rows)))
        if z and v>y:
            groups[key]+=v
            A+=v
        else:T+=y;R1+=d
    low=0
    for name,(v,y,b,o,m,mask) in rows:
        key,delta=name if limit else (name,m)
        if (c&mask).bit_count()==1 and v>y:
            x=v*(groups[key]+R1);cap=v*top//div
        else:
            x=y*T+min(m,y,delta)*A;cap=m*top//div
        low+=min(x,cap)
        stats["cut"]+=cap<x
    below=max(base,low)
    assert below<=min(upper,best)<=upper<=pair<=total*total<=old*old
    stats['sorted']+=best<upper
    stats['same']+=best==upper
    stats['row']+=best>upper
    return old*old,total*total,pair,upper,min(upper,best),below

def check():
    import random
    rng=random.Random(20261223)
    cases=assign=clip=cells=0;seen=Counter()
    for nr in range(1,10):
        for _ in range(36):
            rows=[]
            for i in range(nr):
                v=rng.randrange(2,40)
                y=rng.randrange(1,v*2)
                m=rng.randrange(1,v*2)
                rows.append((rng.randrange(3),(v,y,y,max(y,v),m,rng.randrange(2))))
            top=rng.randrange(1,2000);div=rng.randrange(1,14)
            limits=pay(rows,1,top,div,seen)
            active=[j for j,(_,(_,_,_,_,_,k)) in enumerate(rows) if k]
            zmax=0
            # Downward rounding by row in the two supplied tests implies
            # that their lower result is <= exact maximum with denominator div.
            for choose in product([False,True],repeat=len(active)):
                Z=set(j for j,f in zip(active,choose) if f)
                h=defaultdict(int);A=N=R=0
                for j,(key,(v,y,_,_,m,_)) in enumerate(rows):
                    if j in Z:h[key]+=v;A+=v
                    else:N+=y;R+=min(y,m)
                val=0
                for j,(key,(v,y,_,_,m,_)) in enumerate(rows):
                    if j in Z:
                        x=v*(R+h[key])*div;limit=v*top
                    else:
                        x=(y*N+min(y,m)*A)*div;limit=m*top
                    val+=min(x,limit);clip+=limit<x
                assign+=1
                zmax=max(val,zmax)
                whole=[(v,y,min(y,m),k) for k,(v,y,_,_,m,z) in rows if z]
                E=sum(x[1][1] for x in rows)
                D=sum(min(x[1][1],x[1][4]) for x in rows)
                assert N*N+2*A*R+sum(t*t for t in h.values())<=sortedbound(E,D,whole)
            assert limits[-1]*div<=zmax<=limits[-2]*div
            cases+=1;cells+=len(rows)
    assert seen['row']>0 and seen['sorted']>0
    print('small cells, rows, choices, strict clips',cases,cells,assign,clip,*sorted(seen.items()),'PASS')
if __name__=='__main__':
    check()
    if int(sys.argv[1]):
        run(int(sys.argv[1]),pay,'old sum pair row upper lower')
