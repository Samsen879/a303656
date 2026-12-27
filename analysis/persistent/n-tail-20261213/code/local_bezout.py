# python3 -I -B -S code/local_bezout.py
"""Local difference quotient determinant over repeated split grids and small prime fields."""
from collections import Counter
from math import comb,gcd
from itertools import product
from random import Random
rng=Random(742)
C=Counter()
def unipoly(roots):
    L=[1]
    for a in roots:L=[b-a*c for b,c in zip([0]+L,L+[0])]
    return L
def remtop(roots,n):
    p=unipoly(roots);u=[1]+[0]*(len(p)-2);t=[]
    for k in range(n+1):
        t.append(u[-1]);u=[x-y*u[-1] for x,y in zip([0]+u[:-1],p)]
    return t
def lin(i,a,b):
    return [(j,comb(i,j)*a**j*b**(i-j)) for j in range(i+1)]
def subs(m,a,b,c,d):
    out=Counter()
    for (i,j),v in m.items():
        for r,x in lin(i,a,b):
            for s,y in lin(j,c,d):out[r+s,i+j-r-s]+=x*y*v
    return {k:v for k,v in out.items() if v}
def quotient(F,w):
    M=Counter()
    for (i,j),z in F.items():
        for l in range((i,j)[w]):
            M[(i-1-l,j,l,0) if w==0 else (0,j-1-l,i,l)]+=z
    return M
def test(p,n,i,j):
    # Linear coordinates r=x+a*y, s=b*x+(1+ab)*y.
    # The cluster above (0,0) contains repeated points and distinct lifts.
    a=rng.randrange(-2,3);b=rng.randrange(-2,3)
    c=1+a*b
    R=[p*rng.randrange(3) for k in range(i)]+[1]*(n-i)
    S=[p*rng.randrange(3) for k in range(j)]+[2]*(n-j)
    if p==2:S=[p*rng.randrange(3) for k in range(j)]+[3]*(n-j)
    F=subs({(l,0):v for l,v in enumerate(unipoly(R))},1,a,b,c)
    G=subs({(0,l):v for l,v in enumerate(unipoly(S))},1,a,b,c)
    # Read out the top coordinate on the local algebra in the r,s basis.
    r=remtop(R[:i],2*n);s=remtop(S[:j],2*n)
    def fun(u,v):
        return sum(z*r[x]*s[y] for (x,y),z in subs({(u,v):1},c,-a,-b,1).items())
    lam={(u,v):fun(u,v) for u in range(2*n+1) for v in range(2*n+1-u)}
    H=Counter()
    for t,L,M in [(1,quotient(F,0),quotient(G,1)),(-1,quotient(G,0),quotient(F,1))]:
        for (x,y,u,v),q in L.items():
            for (x1,y1,u1,v1),w in M.items():H[x+x1,y+y1]+=t*q*w*lam[u+u1,v+v1]
    assert H[0,0]%p and max(x+y for x,y in H)<=2*n-2
    C['unit']+=1;C['nonradical']+=len(set(R[:i]))*len(set(S[:j]))<i*j
    # Check all mixed Hasse derivatives at the other points, including
    # those at infinity in the chart z' = z-r.
    poly=subs(H,c,-a,-b,1)
    for u,l in Counter(R).items():
        for v,k in Counter(S).items():
            if u%p==v%p==0:continue
            C['infinity']+=u==1
            for h,t in product(range(l),range(k)):
                assert not sum(w*comb(x,h)*comb(y,t)*u**(x-h)*v**(y-t)
                               for (x,y),w in poly.items() if x>=h and y>=t)
                C['vanish']+=1
    # Multiply by one factor for every point of the cluster, with length.
    rr=p**4;ss=3*p**4
    assert sum(z*rr**x*ss**y for (x,y),z in poly.items())%p
    loss=0;value=1
    def vp(x):
        e=0
        while x%p==0:e+=1;x//=p
        return e
    for u,v in product(R[:i],S[:j]):
        z=min([rr-u,ss-v],key=vp)
        loss+=vp(z);value*=z
    assert vp(value)==loss
    C['paid']+=loss
for p,n in product((2,3,5,7,11,17,23),range(2,7)):
    for i,j in product([1,n//2+1,n],[1,n-1,n]):test(p,n,i,j)
# Count translates and stabilizers of curves on small multiplicative cycles.
for p in (31,61,101,151,181,241,251):
    for _ in range(80):
        a,b=rng.randrange(1,p),rng.randrange(1,p)
        E={(pow(a,h,p),pow(b,h,p)) for h in range(p-1)}
        z=rng.randrange(1,p);m=rng.randrange(1,6)
        T={(x,y) for x,y in E if (y-x**m-z)%p==0}
        assert sum(sum((x*r%p,y*s%p) in T for x,y in T) for r,s in E)==len(T)**2
        # This curve is irreducible and not a binomial.
        assert len(T)**2<=2*m*m*(len(E)+len(T))
        x,y=rng.randrange(1,6),rng.randrange(-5,6)
        if gcd(x,y)==1:
            vals=Counter(pow(r,x,p)*pow(s,y,p)%p for r,s in E)
            assert len(vals)*max(vals.values())==len(E)
            C['character']+=1
        C['curve']+=1
print(dict(C))
