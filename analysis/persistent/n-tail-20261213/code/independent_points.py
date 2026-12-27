# python3 -I -B -S code/independent_points.py
"""Deterministic height, binomial test and finite-place cluster checks."""
from itertools import product
from math import gcd, prod, comb


def trace():
    n=0
    for t in range(1,6):
        for tail in product(range(-2,3),repeat=t):
            if tail[-1]==0:
                continue
            f=(1,)+tail
            for j in range(1,t+4):
                # (-1)^t P(sqrt(z)) P(-sqrt(z)).
                g=tuple(sum((-1)**i*f[i]*f[2*a-i] for i in range(t+1)
                            if 0<=2*a-i<=t) for a in range(t+1))
                assert g[0]==1 and all((x-y)%(2**j)==0 for x,y in zip(f,g))
                f=g
                n+=1
    print("squared characteristic polynomials",n)


def finite():
    n=0
    for p in (7,11,13,17,31):
        for d in (3,5,15):
            if (p-1)%d:
                continue
            roots=[z for z in range(1,p) if pow(z,d,p)==1 and
                   all(pow(z,d//q,p)!=1 for q in (3,5) if d%q==0)]
            for z in roots:
                for s in range(d):
                    for m,l in product(range(-3,4),repeat=2):
                        if gcd(m,l)!=1:
                            continue
                        u,v=next((u,v) for u in range(-6,7) for v in range(-6,7)
                                 if m*v-l*u==1)
                        r=gcd(m*s+l,d)
                        q=d//r
                        w=(m*s+l)//r
                        c=((u*s+v)*pow(w,-1,q))%q
                        Q=p**5
                        y=pow(z,p**4,Q)
                        assert pow(y,d,Q)==1
                        x=pow(y,s,Q)
                        beta=pow(x,m,Q)*pow(y,l,Q)%Q
                        alpha=pow(x,u,Q)*pow(y,v,Q)%Q
                        assert pow(alpha,r,Q)==pow(beta,c,Q)
                        n+=1
    print("phase identity",n)


def close():
    n=0
    for p in (3,5,7,11):
        def ordp(x):
            assert x>0
            k=0
            while x%p==0:
                x//=p
                k+=1
            return k
        for t in range(1,6):
            for k in range(1,7):
                for u in product(range(1,4),repeat=t):
                    V=[1+(p**e)*(j*p+1) for j,e in enumerate(u)]
                    vals=[ordp(x-1) for x in V]
                    s=vals.index(max(vals))
                    assert sum(vals)-max(vals)<=sum(ordp(abs(V[j]-V[s])) for j in range(t) if j!=s)
                    assert ordp(prod(x-1 for x in V)**k)>=k*max(vals)
                    n+=1
    print("local clusters",n)


def dimensions():
    n=0
    for R in range(2,130):
        for l in range(1,R+3):
            assert comb(R+1,2)-comb(max(1,R-l+1),2)<=R*l
            n+=1
    print("rank comparisons",n)


if __name__=='__main__':
    trace()
    finite()
    close()
    dimensions()
