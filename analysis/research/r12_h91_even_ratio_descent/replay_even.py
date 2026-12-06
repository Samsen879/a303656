from fractions import Fraction as Q
from math import isqrt
from itertools import product
from replay_tower import Rational,Quadratic,gates
import sys

def N(r,n):
    return (r+1)**4-Q(16,n)*r*(r-1)**2

rat=Rational()
def sq(x): return rat.sqrt(x) is not None

def scales(r,n):
    assert r
    k=Quadratic(rat,Q(1-n))
    h=(Q(1,2),Q(1,2)); c=k.con
    C=k.mul(k.add(k.mul(c(r+1),h),c(r-1)),c(1/r))
    T=k.sqrt(k.add(k.mul(C,C),k.mul(c(-4),h)))
    if T is None: return set()
    out=set()
    Ga={75:(1,-30,-74,555),15:(1,-6,-14,21)}[n]
    for t in (T,k.neg(T)):
        ell=k.mul(k.add(C,t),c(Q(1,2)))
        w=rat.sqrt(k.norm(ell))
        if w is None: continue
        for u in (w,-w):
            v=(ell[0]+u,-ell[1])
            if v==k.zero():continue
            l=k.mul(ell,k.mul(v,v))
            assert l[1]==0 and l[0]!=0
            lam=l[0]/r
            for g in Ga: out.add(-250*lam*g)
    return out

assert [r for r in range(-999,1000) if sq(N(r,15))]==[0,1]
for r in (-10000,-1000,-2,0,1,2,1000,10000):
    Q0=r*r+Q(22,15)*r+Q(673,225)
    assert Q0*Q0-N(r,15)==Q(19712,3375)*r+Q(402304,50625)
    assert (225*Q0)%15==13
    if r: assert r**4*N(Q(1,r),15)==N(r,15)
    if abs(r)>=1000:
        assert Q0>0 and abs(Q0*Q0-N(r,15))/Q0 < Q(2,225)
assert all(not sq(Q(250,g)) for g in (1,-30,-74,555,-6,-14,21))
assert not any(gates(a,250,0,1) for a in (10,50))
r=Q(-330,449)
assert sq(N(r,15)) and not sq(N(r,75))
assert any(sq(Q(-67350)/s) for s in scales(r,15)) and not scales(r,75)
assert gates(50,-67350,0,198) and not gates(10,-67350,0,198)
for u,v in product(range(-4,5),range(1,7)):
    if not u:continue
    r=Q(u,v)
    for n in (15,75):
        for A in scales(r,n):
            assert gates(750//n,A,0,A*r/250)
print('Integer exclusion, reciprocal identity, exact fixed-ratio criterion and single-field example PASS.')
if len(sys.argv)==2:
    r=Q(sys.argv[1])
    X,Y=scales(r,75),scales(r,15)
    print('L10 representatives:',sorted(X))
    print('L50 representatives:',sorted(Y))
    print('Common:', sorted({a for a in X if any(sq(a/b) for b in Y)}))
