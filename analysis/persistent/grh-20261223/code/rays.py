"""Here: python3 -I -B -S code/rays.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import lru_cache as cache
from itertools import product
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,divisors,fac

@cache(None)
def ds(e):return tuple(sorted(divisors(e)))
@cache(None)
def mu(e):
    h=fac(e)
    return 0 if any(a>1 for a in h.values()) else (-1)**len(h)
@cache(None)
def invI(d):return prod((F(3,4) if p<=31 else F(1,2)) for p in fac(d))
@cache(None)
def price(e):return sum(mu(e//v)*v*invI(v) for v in ds(e))
@cache(None)
def phi(e):return sum(gcd(t,e)==1 for t in range(e))
@cache(None)
def rays(e):
    units=[v for v in range(e) if gcd(v,e)==1]
    r=sorted({min((u*a%e,u*b%e) for u in units) for a in range(e) for b in range(e) if gcd(a,b,e)==1})
    assert len(r)*phi(e)==sum(gcd(a,b,e)==1 for a in range(e) for b in range(e))
    assert 0<price(e)<=phi(e)*invI(e)
    return tuple(r)
def dot(c,d):
    if len(c)>len(d):c,d=d,c
    return sum(t*d.get(a,0) for a,t in c.items())

class Tag:
    def __init__(self,p,ij,z,points):
        self.p=p;self.z=z;self.ij=ij
        h,g=fk.periods(p);D=self.D=lcm(h,g);n=gcd(h,g)
        q=fk.top_prime(p);r=D
        while r%q==0:r//=q
        self.r=r
        self.grid={};self.hist={};self.norm={};self.zero={}
        assert (z!=0 or bool(points)==(pow(3,h*ij[0],p)*pow(5,g*ij[1],p)%p==p-1))
        for e in ds(r):
            G=self.grid[e]=Counter((a%e,b%e) for a,b in points)
            if not z:
                self.zero[e]=next((a,b) for a,b in rays(e)
                      if pow(9,b*(D//e),p)==pow(25,-a*(D//e),p))
            for a,b in rays(e):
                self.hist[e,a,b]={v:Counter((a*i+b*j)%v for i,j in points) for v in ds(e)}
                h0=self.norm[e,a,b]=self.inner(self,e,a,b)
                assert h0>=0
                if h0:assert a*h%e==b*g%e==0
                if not z:assert h0==((a,b)==self.zero[e])*phi(e)*D*D
            shell=sum(self.norm[e,a,b] for a,b in rays(e))
            assert shell==sum(mu(e//v)*v*v*dot(self.grid[v],self.grid[v]) for v in ds(e))
            if z and e>1:
                assert shell<=e**2*dot(G,G)-len(points)**2
                # D^2 e V(e) = e^2 sum G^2 - count^2
                assert (e**2*dot(G,G)-len(points)**2)*n**2<=D**2*e*p*gcd(n,e)
    def inner(self,t,e,a,b):
        X=self.hist[e,a,b];Y=t.hist[e,a,b]
        return sum(mu(e//v)*v*dot(X[v],Y[v]) for v in ds(e))

def check():
    ct=Counter();rays(1)
    for i,j in fk.CLASSES:
        groups=defaultdict(list)
        for p in fk.inert_primes(7,600):
            h,g=fk.periods(p);D=lcm(h,g);q=fk.top_prime(p);r=D
            while r%q==0:r//=q
            if r>30:continue
            A=[pow(3,2*a+i,p) for a in range(D)]
            B=[pow(5,2*b+j,p) for b in range(D)]
            targets={0,1,(A[-1]+B[0])%p}
            pts={z:[] for z in targets}
            for a,x in enumerate(A):
                for b,y in enumerate(B):
                    z=(x+y)%p
                    if z in targets:pts[z].append((a,b))
            for z,P in pts.items():
                if P:
                    groups[q].append(Tag(p,(i,j),z,P))
                    ct["tags"]+=1
        for block in groups.values():
            for u in block:
                for t in block:
                    d=gcd(u.r,t.r)
                    zz=int(bool(u.z))+int(bool(t.z))
                    n=0;angle=0
                    for e in ds(d):
                        g=price(e);psi=phi(e)
                        h1,h2=fk.periods(u.p);g1,g2=fk.periods(t.p)
                        allowed=any(a*h1%e==a*g1%e==b*h2%e==b*g2%e==0 for a,b in rays(e))
                        assert allowed==(lcm(gcd(h1,g1),gcd(h2,g2))%e==0)
                        if not allowed:ct['excluded']+=1
                        for a,b in rays(e):
                            h=u.inner(t,e,a,b)
                            x=u.norm[e,a,b];y=t.norm[e,a,b]
                            assert h*h<=x*y
                            n+=h
                            if h:assert allowed
                            if h<0:ct["negative"]+=1
                            if zz==0:
                                if h:angle+=g
                                assert h in (0,psi*u.D*t.D)
                            elif zz==1:
                                assert (h*invI(d))**2<=x*y*invI(e)**2
                            else:
                                assert (h*invI(d)*g)**2<=x*y*(invI(e)**2*psi)**2
                            ct["rays"]+=1
                    assert n==d*d*dot(u.grid[d],t.grid[d])
                    if zz==0:assert n*invI(d)<=u.D*t.D*angle
                    ct['mixed' if zz==1 else 'other']+=d>1
                    ct['products']+=1
    print(sorted(ct.items()))
    assert min(ct.values())>0

def support():
    total=miss=0
    for d in range(1,50,2):
        for h,g in product(ds(d),repeat=2):
            if lcm(h,g)!=d:continue
            for a,b in product(ds(d),repeat=2):
                if lcm(a,b)!=d:continue
                yes=any(x*h%d==x*a%d==y*g%d==y*b%d==0 for x,y in rays(d))
                assert yes==(lcm(gcd(h,a),gcd(g,b))%d==0)
                total+=1;miss+=not yes
    assert miss>0
    print("support",total,miss)
def envelope():
    # For all choices of four tags in two directions, compare the
    # chord bound and the exact maximum over the zero/nonzero subsets.
    n=0
    for c in product((0,2,3,6,8),repeat=4):
        for active in ((0,0,0,0),(1,0,1,0),(1,1,1,1)):
            b=[5*s for s in active]
            rem=[max(0,x-y) for x,y in zip(b,c)]
            base=sum(c);ss=(rem[0]+rem[1])**2+(rem[2]+rem[3])**2
            for flag in product((0,1),repeat=4):
                z=[f*g for f,g in zip(flag,b)]
                f=sum((1-g)*w for g,w in zip(flag,c))
                norm=(z[0]+z[1])**2+(z[2]+z[3])**2
                assert base>=f and max(0,norm-(base-f)**2-ss)**2<=4*(base-f)**2*ss
                n+=1
    print("subset comparisons",n)
if __name__=='__main__':
    check();support();envelope()
