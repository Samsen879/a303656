from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from math import gcd, isqrt, lcm, prod

J, Z = 432*49, 2**18
cases = (
    (2**30,163,151,199,211,(5,9),(15,3),1802609644,"short"),
    (10**9,151,163,199,211,(13,11),(11,9),1994177236,"near"),
    (2**30,151,163,199,211,(11,1),(13,11),1615410004,"long"),
)

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def sign(x):
    return (x>0)-(x<0)

def test(X,q,p,r,u,cd,ef,N,want):
    s,t = [3**c+5**d for c,d in (cd,ef)]
    R,D,B = r*u,J//4,N%J
    h,m = (t-s)//4,p*q*R
    fs = (p,q,r,u)
    assert len(set(fs))==4 and p<r<u
    assert all(prime(v) and v%12==7 and v**25>=X**6 and v**50<=X**13
               for v in fs)
    assert X<2*m and m<=2*X and X<N<=2*X and gcd(J*h,m)==1
    assert 0<s<X and 0<t<X and (s-t)%16==0
    assert N%216==4 and (N-s)%16==4
    assert all((N-v)%7 or (N-v)%49==0 for v in (s,t))
    method = ("short" if p<q else "near") if X**997<=(q*q*R)**1000 else "long"
    assert method==want

    def count(L,U,s,t):
        root = s+p*R*((t-s)*pow(p*R,-1,q)%q)
        hits = [n for n in range(root+m*((L-root)//m+1),U+1,m) if n%J==B]
        v0 = ((B-s)//4)*pow(R*p,-1,D)%D
        y = F((((t-s)//4)*pow(R*p,-1,q)-v0)*pow(D,-1,q)%q,q)
        a,b = [(F(x-s,4*R*p)-v0)/(D*q) for x in (L,U)]
        assert (b-y)//1-(a-y)//1==len(hits)
        return hits,sign(len(hits)-F((U-B)//J-(L-B)//J,m))

    a,b = count(X,2*X,s,t),count(X,2*X,t,s)
    assert a[0]==[N] and b[0]==[]
    assert count(X,N,s,t)[0]==[N] and count(N,2*X,s,t)[0]==[]
    print(method,B,a,b)
    if method!="near":
        return

    ds = [prod(v for v,j in zip(fs,mask) if j)
          for mask in product((0,1),repeat=4)]
    def support(z):
        return [(a,b) for a in ds for b in ds
                if a<=z and b<=z and lcm(a,b)==m]
    edge = min(max(d,m//d) for d in ds)
    assert isqrt(X)<edge<Z<m
    good = [v for v in range(11,Z//min(fs)+1,4) if prime(v) and h%v]

    @lru_cache(None)
    def V(y,d):
        if y<1:
            return F(0)
        w = {1:F(1)}
        for v in good:
            if d%v:
                for a,b in tuple(w.items()):
                    if a*v<=y:
                        w[a*v] = b*F(2,v-2)
        return sum(w.values())

    def coeff(z):
        def lam(d):
            assert d>1
            return prod(F(-v,v-2) for v in fs if d%v==0)*V(z//d,d)
        return sum(lam(a)*lam(b) for a,b in support(z))

    for z in (edge-1,edge,Z):
        print(z,len(support(z)),sign(coeff(z)))
    z = max(m//v for v in fs)
    assert z<m and len(support(z))==50
    print("all proper supports",z,len(support(z)))
    z = p*q*r
    assert (p*q,r*u) in support(z)
    assert V(z//(p*q),q)-V(z//(p*q),p*q)==F(2,p-2)
    print("active pair correction",z,F(2,p-2))

for case in cases:
    test(*case)

