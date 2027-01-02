"""Here: python3 -I -B -S code/clip.py test
Certify the price with python3 -I -B -S code/clip.py price
"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from random import Random
from pathlib import Path
from math import lcm,ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rational_fee import kappa,model,cells,tag
from rays import ds,invI,price,fk
from orderprice import simple
from cost39 import cap

def optimum(items,B,j,d):
    # items are (linear coefficient, saturated value), both nonnegative.
    # Each item responds by min(g*x,b), 0<=x<=5. The price is net of B*x.
    lines=Counter()
    for g,b in items:
        assert g>=0 and 0<=b<=5*g
        if g:lines[F(b,g)]+=g
    lines[5]+=0
    m=sum(lines.values())-B;c=F();lo=F()
    for hi,coef in sorted(lines.items()):
        if j*m<=hi*d:
            x=max(lo,j*m/d)
            assert 0<=x<=5
            return x,2*d*(m*x+c)-d*d*x*x/j
        c+=hi*coef;m-=coef;lo=hi
    return F(5),2*d*(m*5+c)-25*d*d/j

def reference(items,B,j,d):
    # Independent max over endpoints and all possible stationary points.
    def fun(x):
        return 2*d*(sum(min(g*x,b) for g,b in items)-B*x)-d*d*x*x/j
    pts=sorted(set([F(0),F(5)]+[F(b,g) for g,b in items if g]))
    best=max((fun(x),x) for x in pts)
    for lo,hi in zip(pts,pts[1:]):
        m=sum(g for g,b in items if g*(lo+hi)<2*b)-B
        u=j*m/d
        if lo<=u<=hi:best=max(best,(fun(u),u))
    return best[1],best[0]

def huber(x,j,d):
    return j*(max(x,0)**2-max(x-5*d/j,0)**2)
def test():
    rng=Random(248)
    d=F('.0462')
    assert 10*d*F(4,3)<1
    xzero=xmax=xknee=0
    for k in range(2500):
        n=rng.randrange(1,16);j=F(rng.randrange(1,1500),1024)
        items=[]
        for i in range(n):
            g=F(rng.randrange(0,20),128)
            b=g*F(rng.randrange(0,41),8)
            items.append((g,b))
        B=F(rng.randrange(0,12),16)
        x,h=optimum(items,B,j,d)
        assert (x,h)==reference(items,B,j,d)
        wall=[(g,5*g) for g,b in items]
        z=sum(g for g,b in items)-B
        assert 0<=h<=optimum(wall,B,j,d)[1]==huber(z,j,d)<=j*max(z,0)**2
        xzero+=not x;xmax+=x==5
        xknee+=0<x<5 and any(g and g*x==b for g,b in items)
        for B1 in (B/3,B+1):
            v=optimum(items,B1,j,d)[1]
            assert (v-h)*(B1-B)<=0 and abs(v-h)<=10*d*abs(B1-B)
    for t in (F(1,2),F(1),F(2)):
        g=5*d*t
        r=optimum([(g,5*g)],F(),F(1),d)
        assert r==(5*min(F(1),t),huber(g,F(1),d))
    print('scalar',k+1,'zero',xzero,'at cap',xmax,'interior kink',xknee,'plus 3 boundary tests')
    # Uniform test includes actual weights at active labels and arbitrary reductions in b.
    # No numerical GRH estimate is used on these examples.
    Dmax=8192
    V=cells({a:model(a,b=12) for a in range(3,Dmax,2)})
    active=defaultdict(list);data=[]
    for p in fk.inert_primes(2000,2*Dmax):
        h,g=fk.periods(p);u=lcm(h,g)
        c=F(cap(u,h,g));b=c*F(rng.randrange(0,17),16)
        q,r=tag(u);w=F(1,u)/invI(r)
        data.append((q,ds(r),w,b,c))
        for e in ds(r):active[q,e].append((c*w,5*b*w))
    vals={k:optimum(a,V[k],price(k[1]),d) for k,a in active.items()}
    Z=sum(kappa(q)*v for (q,e),(x,v) in vals.items())
    U=sum(kappa(q)*huber(sum(g for g,b in v)-V[q,e],price(e),d)
          for (q,e),v in active.items())
    assert 0<Z<U
    def check(t):
        def s(q,ee):return sum(t.get((q,e),F()) for e in ee)
        lhs=sum(kappa(q)*w*min(5*b,c*s(q,ee)) for q,ee,w,b,c in data)
        minus=sum(kappa(q)*x*V[q,e] for (q,e),x in t.items())
        J=sum(kappa(q)*x*x/price(e) for (q,e),x in t.items())
        assert 2*d*(lhs-minus)-d*d*J<=Z
    check({k:x for k,(x,y) in vals.items()})
    for _ in range(32):
        check({k:F(rng.randrange(161),32) for k in rng.sample(list(vals),64)})
    print('vector',len(data),len(active),len(V),'tests',33,'Z,U up x1e9',ceil(Z*10**9),ceil(U*10**9))
    assert d==F(462,10000) and d<F('.0478')<F(1,20)
    for z in (F('.0455'),F('.0462'),F('.0471'),F('.0478')):
        assert 2*z*(F(1024,189)-F('.000012'))-z*z*F('.00014')**2>F(49,100)
    assert F('.00014')*F('.08')<F('.000012')
    print('cap / countertable / truncation constants PASS')
def prices():
    for stage,d,A,R,y in ((17,46200000,22619941245245,24917478663242,199985065993),
                          (20,45500000,22840627945309,25138165363305,199982479947)):
        u=simple(stage,14,paid=F('.001642'))
        assert u[1:]==(d,A,R,y,(0,2,3,4,5,6,7,8,9))
        print(stage,*u)
if __name__=='__main__':
    if sys.argv[1]=='test':test()
    elif sys.argv[1]=='price':prices()
    else:raise ValueError
