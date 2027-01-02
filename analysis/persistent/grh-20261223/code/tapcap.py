"""Here: python3 -I -B -S code/tapcap.py emit 288 2560 9 226 236 -- tap01
Verify: python3 -I -B -S code/tapcap.py audit tapfirst 226 236 -- tap01
"""
from fractions import Fraction as F
from functools import cache
from pathlib import Path
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from taprows import better
from autocap import go,outer
from autoaudit import verify
def parameters(n,r):
    assert n in range(1024,4097,512) and r>=4
    return [(256,10),(512,4)]+[(k,r) for k in range(1024,n+1,512)]
def price(end,n,r,js,files):
    @cache
    def fetch(j,end):
        Y,B,R,m,late=better(j,end,files)
        k=Y.index(20)
        assert k==(256-j)//10
        lo,_=outer(j,Y[k:],m)
        return Y[k:],B,R[k:],late,lo
    go(end,9,js,parameters(n,r),fetch)
@cache
def reference(J,end,files):
    # No positional indexing. Reconstruct by equality of physical interval
    # endpoints using the two affine progressions, then reconcile every cell.
    from stoprows import inputs,base
    Y,B,R,m,late=inputs(J,end)
    P=[r[:] for r in R]
    seen=set()
    lookup={(F(y,4)-F(J,m),F(z,4)-F(J,m)):r
            for y,z,r in zip(Y[:-1],Y[1:],P,strict=True)}
    assert len(lookup)==36
    for name in files:
        for line in (base/(name+'.txt')).read_text().splitlines():
            if not line.startswith('gain '):continue
            l,b,j,a,c,d=map(int,line.split()[1:])
            assert (j,l,b) not in seen and a-c==d>=0
            seen.add((j,l,b))
            if J<=j<end:
                pair=tuple(F(i,4)+F(j-256,40)-F(j,m) for i in (l,l+1))
                row=lookup[pair]
                n,=[k for k,v in enumerate(B) if v==b]
                row[n]=row[n]-a+c
                assert row[n]>=0
    result=Y,B,P,m,late
    assert result==better(J,end,files)
    return result
def validate(name,js,files):
    def source(j,end):return reference(j,end,files)
    verify(name,js,source)
if __name__=='__main__':
    t=sys.argv.index('--')
    files=tuple(sys.argv[t+1:])
    if sys.argv[1]=='emit':
        price(*map(int,sys.argv[2:5]),list(map(int,sys.argv[5:t])),files)
    elif sys.argv[1]=='audit':
        validate(sys.argv[2],list(map(int,sys.argv[3:t])),files)
    else:raise ValueError('mode')
