"""Here: python3 -I -B -S code/subfield.py"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
from math import gcd,lcm
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from split import det,tr,phi,divisors,fac,fk,root,loglo

@lru_cache(None)
def subgroups(n):
    # H intersects the first axis in <(a,0)> and projects to <b> on the second.
    out={}
    for a,b in product(divisors(n),repeat=2):
        for c in range(a):
            if (n//b*c)%a:continue
            z=frozenset(((i*a+j*c)%n,j*b) for i in range(n//a) for j in range(n//b))
            assert len(z)==(n//a)*(n//b) and z not in out
            out[z]=((a%n,0),(c,b%n))
    return out

def exponent(n,w):
    return n//gcd(n,*(a for v in w for a in v))

def identity():
    ranks=changes=probes=more=0
    for n in (1,3,5,7,9,11,13,15,21,25,27,35,45):
        groups=subgroups(n)
        # Every character may occur in a cyclic reduction map.
        pts=list(product(range(n),repeat=2))
        kernels={}
        for w,G in groups.items():
            kernels[w]=frozenset(i for i,(a,b) in enumerate(pts)
                                 if all((a*x+b*y)%n==0 for x,y in G))
            assert len(kernels[w])*len(w)==n*n
        done=set()
        for w in sorted(groups,key=lambda s:(exponent(n,s),-len(s))):
            ranks+=1
            k=exponent(n,w)
            if len(w)==k*k:
                done.add(w);continue
            # Find a valid interval in the actual subgroup diagram.
            found=False
            for t in fac(k):
                if found:break
                for u in done:
                    if len(u)!=t*len(w) or not w<u:continue
                    d=frozenset((t*x%n,t*y%n) for x,y in u)
                    for l in done:
                        if len(l)*t!=len(w) or not l<w or not d<=l:continue
                        rays=[s for s in groups if l<s<u]
                        assert w in rays and len(rays)==t+1
                        for i in range(n*n):
                            f=lambda h:len(h)*int(i in kernels[h])
                            assert f(u)+t*f(l)==sum(map(f,rays))
                        probes+=n*n;changes+=1;more+=t>3
                        found=True;break
                    if found:break
            assert found
            done.add(w)
        assert done==set(groups)
    print('subgroups',ranks,'intervals',changes,'ell>3',more,'local coefficients',probes)

def lattice():
    ct=proper=0
    for n in (1,3,5,7,9,11,13,15,21,25,27):
        for m in (n,4*n):
            f=phi(m)
            base=abs(det([[tr(m,i+j) for i in range(f)] for j in range(f)]))
            for w in subgroups(n):
                d=len(w)*f
                if d>80:continue
                o3=len({x for x,y in w});o5=len({y for x,y in w})
                basis=[(i,x,y) for x,y in w for i in range(f)]
                def entry(a,b):
                    i,j,k=(u+v for u,v in zip(a,b))
                    if j%n or k%n:return 0
                    return tr(m,i)*len(w)*3**(j//n)*5**(k//n)
                disc=abs(det([[entry(a,b) for b in basis] for a in basis]))
                z=3**(d-d//o3)*5**(d-d//o5)
                assert disc==base**len(w)*len(w)**d*z
                assert disc<=d**d*z and disc%2==(m==n)
                ct+=1;proper+=o3*o5>len(w)
    print('trace lattices',ct,'not rectangular',proper)

def real():
    spots=roots=theta=0
    for m in (3,5,7,9,15,21,25,27,35,45):
        rows=[p for p in fk.inert_primes(7,2**15) if (p-1)%m==0]
        for n in sorted(divisors(m)):
            for w,G in subgroups(n).items():
                d=phi(m)*len(w);good=[]
                for p in rows:
                    spots+=1
                    def target(u):return pow(9,u[0],p)*pow(25,u[1],p)%p
                    ok=all(pow(target(u),(p-1)//n,p)==1 for u in G)
                    if p<400:
                        group={pow(a,n,p) for a in range(1,p)}
                        assert all(target(u) in group for u in w)==ok
                        roots+=1
                    if ok:good.append(p)
                v=loglo(4*d)
                for k in range(1,15):
                    X=2**k
                    u=sum(X<p<=2*X for p in good)*F(7,10)*(k+1)
                    r=root(X)[0]*v
                    assert u<=F(1,2*d)+min(F(29*X,40*d)+F(9,2)*r,F(59*X,100*d)+F(32,5)*r)
                    theta+=1
    print('inert Frobenius',spots,'direct residues',roots,'windows',theta)

if __name__=='__main__':identity();lattice();real()

def exact():
    # Compute the vanishing subgroup directly in the finite field.
    labels=checks=lines=total=0
    for n in (1,3,5,7,9,11,13,15,21,25,27,35,45):
        groups=subgroups(n)
        cyclic={h:G for h,G in groups.items() if exponent(n,h)==len(h)}
        annihilators={w:frozenset((a,b) for a,b in product(range(n),repeat=2)
                            if all((a*x+b*y)%n==0 for x,y in G))
                       for w,G in cyclic.items()}
        terms={}
        for w in cyclic:
            L=[]
            for d in divisors(len(w)):
                t=len(w)//d
                if any(a>1 for a in fac(t).values()):continue
                v=frozenset((a*t%n,b*t%n) for a,b in w)
                assert len(v)==d
                L.append(((-1)**len(fac(t)),groups[annihilators[v]],d))
            assert sum(sig*d for sig,G,d in L)==phi(len(w))
            terms[w]=L
            lines+=1
        assert sum(phi(len(w)) for w in cyclic)==n*n
        for p in fk.inert_primes(7,3000):
            if (p-1)%n:continue
            x=pow(9,(p-1)//n,p);y=pow(25,(p-1)//n,p)
            R=frozenset((a,b) for a,b in product(range(n),repeat=2)
                        if pow(x,a,p)*pow(y,b,p)%p==1)
            matches=0
            for w,L in terms.items():
                h=sum(sig for sig,G,d in L if all(v in R for v in G))
                assert h==(annihilators[w]==R)
                matches+=h;checks+=1
                if h and len(w)>1:total+=1
            assert matches==1
            labels+=1
    print('cyclic groups',lines,'prime pairs',labels,'Mobius',checks,'nontrivial',total)

if __name__=='__main__':exact()
