"""Here: python3 -I -B -S code/powerdual.py | cmp - code/receipts/powerdual.txt"""
from fractions import Fraction as F
from math import ceil,lcm,prod
from pathlib import Path
from collections import defaultdict
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,logbounds

eta=F('.000061484')
eps=F('.000001845')
def multiplier(q,a):
    return 1+(F(q**(a-1),128*a*(a+1)) if a>1 else 0)

def constants():
    l,h=logbounds(2,24)
    factor=F(257,256)
    old=(6+6/(255*l))*factor*F(4,25)
    new=(6*h+F(6,255))*factor
    assert old<F('.97') and new<F('4.2')
    margin=(eta*eta-F('.97')*F(3780219886853324,10**24))/eta
    assert margin>eps and eps/2==F('.0000009225')
    print('old factor, new bound up x1e12; reserve down x1e15',
          ceil(old*10**12),ceil(new*10**12),int(margin*10**15))
    # Direct arithmetic at prime positions checks the q^b and J identities.
    counts=defaultdict(int)
    buckets=defaultdict(set)
    for p in fk.inert_primes(7,200000):
        D=lcm(*fk.periods(p))
        if D==1:continue
        f=fk.factorize(D)
        q=max(f)
        a=f[q]
        Q=q**a
        r=D//Q
        assert (p-1)%(2*Q*r)==0
        counts[min(a,4)]+=1
        buckets[q,r].add(a)
        assert (multiplier(q,a)-1)/q**(a-1)==(F(1,128*a*(a+1)) if a>1 else 0)
        for d in {1,r}:
            k=(p-1)//(2*Q*d)
            assert not r%(d) and not (d*k)%r
            phi=prod((l-1)*l**(b-1) for l,b in f.items() if d%l==0)
            assert F(1,(Q-Q//q)*phi)==F(1,(q-1)*phi*q**(a-1))
    print('inert positions by exponent 1/2/3/4+, buckets, several exponents',
          *(counts[i] for i in range(1,5)),len(buckets),sum(len(t)>1 for t in buckets.values()))

def phi(u,s):
    return u*s*s/2 if u*s<=1 else s-1/(2*u)

def one(b,G,u,sigma,t):
    delta=b*phi(u,sigma)
    s=F(1) if t*G>=b*min(1,u) else max(sigma,t*G/(b*u))
    def cost(z):
        return max(0,b*phi(u,z)-delta)+t*G*(1-z)
    v=cost(s)
    assert 0<=s<=1
    # Left and right derivatives enclosing zero, and comparison to the kink.
    if s:
        assert (b*min(1,u*s) if s>sigma else 0)<=t*G
    if s<1:
        assert b*min(1,u*s)>=t*G
    assert v<=min(cost(z) for z in (F(0),sigma,F(1),min(F(1),1/u)))
    assert v<=min(b*phi(u,F(1))-delta,t*G*(1-sigma))
    return v,delta

def dual():
    checks=0
    for b,G,u,sigma in product((F(1,4),F(1),F(2)),(F(1,2),F(1),F(3)),
                             (F(1,11),F(3,4),F(1),F(3,2),F(16)),
                             (F(0),F(1,5),F(1,2),F(3,4),F(1))):
        if b>G:continue
        for k in range(33):
            t=F(k,24)
            v,d=one(b,G,u,sigma,t)
            Gamma=G+F(1,3)
            B=b+F(1,4)
            assert v<=Gamma*(1-d/B)*min(t,B/Gamma)
            checks+=1
    print('one-prime slopes and pointwise domination',checks)
    # All profiles with u >= 1 and sigma>=1/u have a piecewise linear quote.
    # Exhaust breakpoints and stationary points on every power group.
    tests=gain=pos=0
    for q in (3,7,101):
        for z in range(125):
            rows=[]
            for a in range(1,5):
                card=1+(z//(a+1))%4
                cap=F((z*a+3)%5,6)
                w=F(1,q**(a-1))
                for i in range(card):
                    b=F(1+(7*i+z*a)%5,5)
                    sigma=F(1+(i*a+z)%4,5)
                    rows.append((w*(1-sigma),b,w*cap/card,a))
            rho=F(z+2,57)
            # Maximizer on an interval can only be interior at the local slope / 2rho.
            pts=sorted({F(0),F(1),*(b for _,b,_,_ in rows)})
            def line(x,R):
                return sum(m*min(b,x)-c*x for m,b,c,a in R)
            def net(x):
                return line(x,rows)-rho*x*x
            old=sum(max(line(x,[r for r in rows if r[3]==a]) for x in pts) for a in range(1,5))
            plain=max(line(x,rows) for x in pts)
            best=F(0)
            for l,r in zip(pts,pts[1:]):
                slope=sum((m if b>l else 0)-c for m,b,c,_ in rows)
                best=max(best,net(max(l,min(r,slope/(2*rho)))))
            U=max(0,sum(m-c for m,b,c,a in rows))
            assert 0<=best<=min(old,plain,U,U*U/(4*rho))
            assert best>=max(net(F(k,20)) for k in range(21))
            pos+=best>0
            gain+=plain<old
            tests+=1
    print('groups, positive after square, strict gain from sharing a',tests,pos,gain)
    assert gain>0 and pos>0
if __name__=='__main__':
    constants()
    dual()
    print('PASS')
