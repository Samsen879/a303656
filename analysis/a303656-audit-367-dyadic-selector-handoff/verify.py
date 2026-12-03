from collections import Counter
from math import lcm

n=3572340123439047102912
P=(7,19,31,11,71,43,127,211,631,883)
kap=(1,2,2,0,1,2,0,0)
assert n>0 and n%216==n%64==0 and all(n%p==0 for p in P)
def order(x,p):
    return next(i for i in range(1,p) if pow(x,i,p)==1)
def periods(P):
    a,b=([order(x,p) for p in P] for x in (9,5**18))
    assert all(x%2==1 for x in a+b)
    return lcm(*a),lcm(*b)
def grid(c,d,P):
    pu,pv=periods(P)
    aa=[[pow(3,c+2*i,p) for p in P] for i in range(pu)]
    bb=[[pow(5,d+18*j,p) for p in P] for j in range(pv)]
    return [(i,j) for i,A in enumerate(aa) for j,B in enumerate(bb)
            if all((n-a-b)%p for a,b,p in zip(A,B,P))]
def nu(m):
    a=Counter((x*x+y*y)%m for x in range(m) for y in range(m))
    return tuple(a[i] for i in range(m))
assert tuple(i//8 for i in nu(8))==kap
n64=nu(64)
assert all(sum(n64[r::8])==8*64*kap[r] for r in range(8))
assert periods(P[:5])==(315,5) and periods(P)==(315,35)
allowed={}
for c in (0,1):
    for d in range(18):
        low3=(n-pow(5,d,27))%27
        low2=(n-pow(3,c,8)-pow(5,d,8))%8
        if (low3%3 or low3 in (9,18)) and kap[low2]:
            allowed[c,d]=len(grid(c,d,P[:5]))
value=max(allowed.values())
ties=sorted(k for k,v in allowed.items() if v==value)
assert value==1330 and ties==[(1,3),(1,9),(1,15)]
c,d=ties[0]; live=grid(c,d,P)
assert len(live)==9226 and (0,15) in live
zero=0
for u,v in live:
    rr=[];kk=[]
    for j in range(8):
        au,dd=c+2*(u+315*(8+j)),d+18*v
        assert all((n-pow(3,au,p)-pow(5,dd,p))%p for p in P)
        x=(n-pow(3,au,64)-pow(5,dd,64))%64
        rr.append(x);kk.append(n64[x])
    assert set(rr)==set(range(0,64,8)) and sum(kk)==8*64
    zero+=kk[0]==0
    if (u,v)==(0,15):assert kk==[0,0,128,64,0,128,128,64]
assert zero==3463
print("first-max:",value,ties,"selected",ties[0])
print("full five-row live addresses:",len(live),"single-lift zeros:",zero)
print("adverse (0,15): [0, 0, 128, 64, 0, 128, 128, 64]; exact mean 1 in normalized kernel")
