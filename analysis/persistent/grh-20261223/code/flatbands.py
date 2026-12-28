"""Here: python3 -I -B -S code/flatbands.py 3/2 5/4 7/4 11/8"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from flatsum import Flat,y,U,top,odd,root,corr,exp2,G,cube,N,S
from schurprice import one
cuts=(44,46,48,50,52,54)
tilts=(0,1,2,3,4,6,8,12)
periods=[(j,a) for j in range(39,768) for a in range(y(j))]
def combine(rows):
    return [sum(v for (j,c),v in zip(periods,rows,strict=True) if c==a)
            for a in range(27)]
def run(z):
    print('z',z,flush=True)
    kept={b:[None]*len(periods) for b in cuts}
    for t in tilts:
        P=Flat(z,t)
        count=[]
        for b,A in kept.items():
            n=0
            for i,(j,a) in enumerate(periods):
                v=P.one(j,a,b,80)
                if A[i] is None or v<A[i]:
                    A[i]=v;n+=1
            count.append(n)
            P.one.cache_clear()
        print('tilt',t,*count,flush=True)
        P.finish()
    for b,v in kept.items():
        print('band',b,*combine(v),flush=True)
def high():
    return combine([one(j,a,80,0) for j,a in periods])
def rate(rows,unbounded):
    n=0
    for a,(v,w) in enumerate(zip(rows,unbounded,strict=True)):
        h,m=odd(a)
        n+=root(top(h*m*(v+w),U*U))
    return F(n,U)
def load(path):
    rec=Path(path).read_text().splitlines()
    assert rec[0].split()[:2]==['length',str(len(periods))]
    q=list(map(int,rec[1].split()[1:]))
    assert len(q)==27
    prices={b:{} for b in cuts}
    for line in rec[2:]:
        s=line.split()
        if s[0]=='z':z=F(s[1])
        elif s[0]=='band':
            v=list(map(int,s[2:]))
            assert len(v)==27
            prices[int(s[1])][z]=v
    return prices,q
def pick(B,q):
    candidates=[min((row[i],z) for z,row in B.items()) for i in range(27)]
    rate0=rate([r for r,z in candidates],q)
    return rate0,[z for r,z in candidates]
if __name__=='__main__':
    print('length',len(periods),'cuts',*cuts,flush=True)
    print('high',*high(),flush=True)
    for k in sys.argv[1:]:run(F(k))
