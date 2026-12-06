from collections import Counter
from itertools import product
from math import gcd, isqrt, lcm, prod

X, J, B = 2**36, 432, 220
D = J//4
s, t = 3**3 + 5**3, 3**15 + 5**3
assert B%216 == 4 and (B-s)%16 == (B-t)%16 == 4 and max(s,t)<X

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def crt(a,d,b,e):
    return a+d*((b-a)*pow(d,-1,e)%e)

def floors(M,Q,base,other,l,r):
    v = ((B-base)//4)*pow(M,-1,D)%D
    k = (((other-base)//4)*pow(M,-1,Q)-v)*pow(D,-1,Q)%Q
    a = base+4*M*(v+D*k)
    period = J*M*Q
    f = lambda e: (e-a)//period
    return f(r)-f(l), a+period*(f(l)+1)

def divisors(ps):
    return [prod(p for p,b in zip(ps,bits) if b)
            for bits in product((0,1),repeat=len(ps))]

for case,ps,p,n in [
    ("energy",(31,43,127),385591,84151847596),
    ("Vaughan",(19,31,43),2691463,90436739980),
]:
    Q, m = prod(ps), prod(ps)*p
    fs = ps+(p,)
    assert len(set(fs)) == 4
    assert all(prime(z) and z%12 == 7 and gcd(z,J*((t-s)//4)) == 1
               and z**10 >= X for z in fs)
    assert ps[0]**25 < X**6 and X//2 < m <= 2*X
    assert Q < p and (p**30 > Q**30*X) == (case == "Vaughan")
    raw = crt(crt(B,J,s,Q),J*Q,t,p)
    assert X < n <= 2*X and (n-raw)%(J*m) == 0
    for M,C,base,other in ((Q,p,s,t),(p,Q,t,s)):
        assert floors(M,C,base,other,X,2*X) == (1,n)
        assert floors(M,C,base,other,X,n)[0] == 1
        assert floors(M,C,base,other,n,2*X)[0] == 0
    assert floors(Q,p,t,s,X,2*X)[0] == 0

    ds = divisors(fs)
    levels = sorted((d,e) for d in ds for e in ds
                    if max(d,e) <= p and lcm(d,e) == m)
    assert p-1 > isqrt(X) and levels == [(Q,p),(p,Q)]
    assert not any(max(d,e)<p and lcm(d,e)==m for d in ds for e in ds)
    print(case,Q,p,m,n,len(levels))

    if case == "Vaughan":
        V = 1500
        inv = [pow(v,-1,Q) for v in range(1,V+1) if gcd(v,Q)==1]
        by_gcd = Counter()
        for i,u in enumerate(inv):
            for v in inv[i+1:]:
                by_gcd[gcd(u-v,Q)] += 2
        dsQ = sorted(divisors(ps))
        assert set(by_gcd) == set(dsQ)-{Q}
        assert all(sum(n for g,n in by_gcd.items() if g%d==0)
                   <= 2*V*V//d for d in dsQ)
        a = ((s-t)//4)*pow(D,-1,Q)%Q
        for d in dsQ[1:]:
            j = Q//d
            assert (j*a*pow(p,-1,Q))%Q == j*(a*pow(p,-1,d)%d)
        print("partial", sorted(by_gcd.items()))

