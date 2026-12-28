"""Here: python3 -I -B -S code/counttap.py test
Generate a row: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -I -B code/counttap.py make 20 26 226 246
Verify a row: python3 -I -B -S code/counttap.py audit .work/tap_20_26_226_246.txt
"""
import sys
from collections import defaultdict
from functools import lru_cache
from math import comb
from pathlib import Path
from time import process_time
from resource import getrusage,RUSAGE_SELF
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bycount import (R,S,G,top,data,maxmean,counts,price_cap,limits,money)
from countcover import test,solve,encode,decode,Z,read,debit
from fineprice import params,table,new
from fineslack import rec
def real(j,L):
    return L*(G//4)+(j-256)*(G//40)
def stretch(pair,B,H1,u0,u):
    assert u>=u0
    ans=[]
    for c in pair:
        z={(a,b,t+u-u0 if t else 0):x for (a,b,t),x in c.items()}
        p,q,z=test(B,H1,u,z)
        ans.append(z)
    return ans
def scale(B,u,r,H,E,pair):
    q=table(B,u,r,H,E)
    x,y=total(B,u,pair,(q,(q[1],q[1])))
    return min(x,2*y),min(x,y)
def total(B,u,pair,q):
    # Charge the linear combination in a single pass.
    g=defaultdict(lambda:[defaultdict(int),defaultdict(int)])
    for i,d in enumerate(pair):
        for (a,b,t),w in d.items():
            assert 0<=t<=u+8
            if t==0:assert price_cap(B,a,b)<=(u+8)*G
            g[a,b][i][R*t]+=w
    x=y=0
    for (a,b),(v,w) in g.items():
        cap=min((u+8)*R,top(price_cap(B,a,b)*R,G))
        for c in range(2):
            k,m=data(B,a,b,c)
            if not m or k>cap:continue
            b0=v.get(0,0)*R
            p0=w.get(0,0)*R
            j0=k+int(a>0)+b
            qa=q[0][c];qb=q[1][c]
            # Split ranges at all hinge endpoints. Weights change linearly within a range.
            z=k
            for end in sorted({cap+1}|{t for t in v if k<t<=cap}|{t for t in w if k<t<=cap}):
                if z>=k+len(m):break
                L=b0+sum(h*(t-z) for t,h in v.items() if t>z)
                W=p0+sum(h*(t-z) for t,h in w.items() if t>z)
                if L==0 and W==0:break
                D=sum(h for t,h in v.items() if t>z)
                V=sum(h for t,h in w.items() if t>z)
                for i in range(z-k,min(len(m),end-k)):
                    e=m[i]
                    if e:
                        h=min(cap,j0+i+4*min(b,(i+k)//636))
                        x+=W*e*qb[h]
                        y+=L*e*qa[h]
                    W-=V;L-=D
                assert W>=0 and L>=0
                z=end
    den=Z*R*S
    return top(x,den),top(y,den)
def sample():
    for (j,l,B),_,pair in read(Path(__file__).parent/'receipts/countcover.txt'):
        # artificial j-dependent offsets for timing and stability checks only
        u0,r,H,E=params(j,l,B)
        costs=[]
        for s in (0,1,5,9):
            t=j+s
            h=l+s*3
            u,r,H,E=params(t,h,B)
            v=stretch(pair,B,t*G-h,u0,u)
            p,q=scale(B,u,r,H,E,v)
            if not s:
                w,z=debit(B,u,r,H,E,v,new)
                assert 0<=w-p<=1 and 0<=z-q<=1
            costs.append(top(q*10**6,S))
        print(B,'signed x1e6 after 0 1 5 9',*costs,flush=True)
        print('cpu',round(process_time(),2),'RSS',getrusage(RUSAGE_SELF).ru_maxrss,file=sys.stderr)
def group(L,B,j0,j1):
    assert 20<=L<56 and B in [18]+list(range(22,50,2))
    assert 226<=j0<j1<=288
    a=j0
    while a<j1:
        h=min(j1,a+10)
        yield L,B,a,h
        a=h
def make(L,B,j0,j1):
    for v,b,a,h in group(L,B,j0,j1):
        l=real(a,L)
        u,r,H,E=params(a,l,B)
        pair=solve(B,a*G-l,u,r,H,E,method=new)
        print('tap',v,b,a,h,u)
        for d in pair:print(encode(d))
        print('cpu',round(process_time(),2),'RSS',getrusage(RUSAGE_SELF).ru_maxrss,file=sys.stderr)
def parse(f):
    for line in f:
        assert line.startswith('tap ')
        L,B,a,h,t=map(int,line.split()[1:])
        assert list(group(L,B,a,h))==[(L,B,a,h)]
        l=real(a,L)
        assert t==params(a,l,B)[0]
        pair=[decode(next(f)),decode(next(f))]
        for d in pair:
            p,q,_=test(B,a*G-l,t,d,True)
            assert p>=q>0
        yield (L,B,a,h,t),pair
def costs(f):
    for (L,B,a,h,t),pair in parse(f):
        for j in range(a,h):
            l=real(j,L)
            u,r,H,E=params(j,l,B)
            v=stretch(pair,B,j*G-l,t,u)
            x,y=scale(B,u,r,H,E,v)
            assert 0<y<=x<=2*y
            yield (L,B,j),(x,y)
def audit(paths):
    seen=set()
    for p in paths:
        with Path(p).open() as f:
            for k,w in costs(f):
                assert k not in seen
                seen.add(k)
                print('row',*k,*w,flush=True)
        print('cpu',round(process_time(),2),'RSS',getrusage(RUSAGE_SELF).ru_maxrss,file=sys.stderr)
if __name__=='__main__':
    if sys.argv[1]=='test':sample()
    elif sys.argv[1]=='make':make(*map(int,sys.argv[2:]))
    elif sys.argv[1]=='audit':audit(sys.argv[2:])
    else:raise ValueError('mode')
