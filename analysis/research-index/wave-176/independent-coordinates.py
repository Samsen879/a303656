"""Rebuild both Xi coordinates by oriented Gaussian prime division."""
from math import gcd, isqrt

def mul(z,w):
    a,b=z
    c,d=w
    return a*c-b*d,a*d+b*c

def norm(z):
    return z[0]*z[0]+z[1]*z[1]

def conjugate(z):
    return z[0],-z[1]

def source(j,k,p,expected_common):
    b,c=3**j,3**k
    x,r=divmod(b*b+c*c,306)
    y,s=divmod(c*c-b*b,208)
    assert r==s==0
    scale=gcd(x,y)
    primitive=(x//scale,y//scale)
    pairs=[]
    for a in range(1,isqrt(p)+1):
        v=isqrt(p-a*a)
        if v*v==p-a*a:
            for t in (v,-v):
                G=(a,t)
                q=mul(primitive,conjugate(G))
                if all(w%p==0 for w in q):
                    pairs.append((G,tuple(w//p for w in q)))
    assert pairs
    G,Q=pairs[0]
    assert mul(G,Q)==primitive
    assert gcd(p,norm(Q))==expected_common
    F=tuple(scale*z for z in Q)
    U,rem=divmod(185**2*p+norm(F),2)
    assert rem==0 and U*U>2*b**4+25
    G=conjugate(G)
    f2=mul(F,F)
    outputs=[]
    for tau in (-153,153):
        H=mul((tau,104),G)
        pos=mul(H,H)
        assert all((k-l)%2==0 for k,l in zip(pos,f2))
        outputs.append(tuple((k-l)//2 for k,l in zip(pos,f2)))
    assert sorted(map(norm,outputs))==sorted((U*U-b**4,U*U-c**4))
    if expected_common>1:
        assert norm(Q)%p==0 and norm(Q)%(p*p)!=0
    else:
        assert U%64==27 and U%3==2
    return p,gcd(p,norm(Q)),U.bit_length()

print("direct oriented prime coordinates",source(46189,11305,1093,1),source(15277,1,353,353))
