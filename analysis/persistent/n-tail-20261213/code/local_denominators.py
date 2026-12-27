# python3 -I -B -S code/local_denominators.py
"""Short lattice factors, local Galois invariance, and exact minors at finite places."""
from math import gcd,lcm,isqrt,prod
from itertools import product,combinations
from collections import Counter,defaultdict
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from skew import det,dot,basis,dirs,fk,fac
from quiet_torsion import subgroup
from hankel_box import det as determinant
from tangent import val
from jet_weights import piv
C=Counter()

def roots():
    for a,b in product(range(7),range(6)):
        d=3**a*5**b
        if d<2:continue
        phi=prod(q**(e-1)*(q-1) for q,e in fac(d).items())
        for p in [2,3,5,7,11,13,17,19,37,101,151]:
            if d%p==0:
                f=d//p**fac(d)[p]
                if f==1:n=1
                else:n=f//next(iter(fac(f)))*(next(iter(fac(f)))-1)
                assert pow(p,n,f)==1%f
                assert all(pow(p,n//q,f)!=1 for q in fac(n))
                assert n*(p-1)*p**(fac(d)[p]-1)==phi
                C['full local']+=1
                continue
            e=gcd(d,p**4-1)
            assert pow(p,4*d//e,d)==1
            assert all(pow(p,4*d//e//q,d)!=1 for q in fac(d//e))
            C['small powers']+=1

def geom(lines,d,real):
    B={j:sorted(basis(*j,d),key=lambda w:dot(w,w)) for j in lines}
    for j,(v,w) in B.items():
        assert dot(v,v)<=2*d and dot(v,v)*dot(w,w)<=2*d*d
        if real:
            p=real[j]
            assert pow(9,v[0],p)*pow(25,v[1],p)%p==1
            assert p.bit_length()-1<=9*max(map(abs,v))
            C['matched kernels']+=1
    j=max(lines,key=lambda u:dot(B[u][0],B[u][0]))
    u,v=B[j];cnt=Counter()
    for i in lines:
        if j==i:continue
        f,g=B[i]
        if dot(j,f)%d==0:
            assert dot(f,f)==dot(u,u)
            cnt[f]+=1;f=g;C['second vector']+=1
        assert dot(j,f)%d and dot(i,f)%d==0
        if real:assert pow(9,f[0],real[i])*pow(25,f[1],real[i])%real[i]==1
        C['killed kernels']+=1
    assert len(cnt)<=6
    if d<=150:
        # Half-open fundamental parallelogram by exact reduction.
        e=det(u,v);s=set()
        for a,b in product(range(d),repeat=2):
            x,y=det((a,b),v)//e,det(u,(a,b))//e
            s.add((a-x*u[0]-y*v[0],b-x*u[1]-y*v[1]))
        assert len(s)==len({dot(j,w)%d for w in s})==d
        C['parallelograms']+=1

def samples():
    rng=Random(413);L=defaultdict(dict)
    for p in fk.inert_primes(7,300001):
        d=lcm(*fk.periods(p))
        if d>2000 or not set(fac(d)).issubset({3,5}):continue
        z=subgroup(p,d);A={pow(z,i,p):i for i in range(d)}
        j=(A[9%p],A[25%p])
        if not any(det(i,j)%d==0 for i in L[d]):L[d][j]=p
    for d,M in L.items():
        geom(list(M),d,M)
        for (a,b) in product(range(-4,5),repeat=2):
            if gcd(a,b)!=1:continue
            for e in set(d//gcd(a*u+b*v,d) for u,v in M):
                x=prod(p for (u,v),p in M.items() if d//gcd(a*u+b*v,d)==e)
                assert pow(9,a*e,x)*pow(25,b*e,x)%x==1
                assert (d**sum(d//gcd(a*u+b*v,d)==e for u,v in M))<=x
                C['binomial occupancy']+=1
    for d in (3,5,9,15,25,27,45,75,81,125):
        S=list(dirs(d))
        for _ in range(9):
            geom(rng.sample(S,min(len(S),rng.randrange(3,15))),d,None)
        # Kernels with the same shortest nonprimitive vector.
        q=next(iter(fac(d)))
        geom([(1,k*(d//q)) for k in range(q)],d,None)

def selected_minors():
    rng=Random(411)
    for p,g,r in product((2,3,5,7),range(1,5),range(2,8)):
        # The column basis V has a non-unit determinant. Its first column is 1.
        V=[[1]+[pow(1+p**g*i,j) for j in range(1,r)] for i in range(r)]
        z=val(determinant(V),p)
        for a in (1,p,p**g):
            c=[a*(-1)**i*__import__('math').comb(r-1,i) for i in range(r)]
            P=[[sum(x*y[i]*y[j] for x,y in zip(c,V)) for i in range(r)] for j in range(r)]
            k=min(val(x,p) for w in P for x in w if x)
            for L in range(1,r+1):
                J=rng.sample(range(r),L)
                assert L*k<=2*z+sum(val(c[i],p) for i in J)
                C['weighted minors']+=1
    for p in (7,11,13,31,43):
        for r in range(2,min(10,p)):
            v=[[pow(i,j,p) for j in range(r)] for i in range(1,r+1)]
            for k in range(1,r):
                A=[[sum(w[i]*v[i][j] for i in range(r)) for j in range(r)] for w in v[:k]]
                # Add k different independent combinations divisible by p^b by changing basis.
                for b in (1,2):
                    B=[[x*p**b for x in w] for w in A]+[
                        [sum(w[i]*v[i][j] for i in range(r)) for j in range(r)] for w in v[k:]]
                    assert len(piv(v,p))==r and val(determinant(B),p)==b*k
                    C['amplifications']+=1

if __name__=='__main__':
    roots();samples();selected_minors();print(C)
