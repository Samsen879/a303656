from fractions import Fraction
from math import isqrt

J, r = 432*49, 11
cases = [
    (2**16, 31, 307, (3, 3), (9, 5), 95260),
    (2**18, 43, 811, (9, 5), (11, 7), 290956),
    (2**19, 43, 1759, (5, 3), (11, 5), 933124),
]

def prime(p):
    return p >= 2 and all(p % k for k in range(2, isqrt(p)+1))

def crt(x, m, y, n):
    return x + m*((y-x)*pow(m, -1, n) % n)

def check(lo, hi, B, p, q, s, t, route):
    D = J//4
    h = (t-s)//4
    v = ((B-t)//4)*pow(q, -1, D) % D
    a = r if route else 1
    if route:
        z = (-h*pow(q, -1, r)) % r if route == "s" else 0
        v = crt(v, D, z, r)
        D *= r
    v = crt(v, D, -h*pow(q, -1, p) % p, p)
    g, step = t+4*q*v, J*a*p*q
    switched = [g+step*k for k in
                range((lo-g)//step+1, (hi-g)//step+1)]
    cell = list(range(B+J*((lo-B)//J+1), hi+1, J))
    direct = [n for n in cell if (n-s)%p == (n-t)%q == 0
              and (not route or (n-(s if route=="s" else t))%r==0)]
    assert switched == direct
    return direct, Fraction(len(direct))-Fraction(len(cell), a*p*q)

for X,p,q,cd,ef,N in cases:
    s,t = [3**c+5**d for c,d in (cd,ef)]
    B = N % J
    assert 0 < s < X and 0 < t < X and s != t
    assert all(u%2 for u in cd+ef) and all(u!=v for u,v in zip(cd,ef))
    assert s%16 == t%16 and N%216 == 4 and (N-t)%16 == 4
    assert all((N-y)%7 or (N-y)%49==0 for y in (s,t))
    assert all(prime(u) and u%12==7 and (s-t)%u for u in (p,q))
    assert (s-t)%r and X < 8*p*q and 6*p*q <= X
    assert X**13 < p**50 and p**40 <= X**13
    assert (p*q)**4 > X**3 and (q*r)**4 <= X**3
    pos = [check(X,2*X,B,p,q,s,t,z) for z in ("","s","t")]
    rev = [check(X,2*X,B,p,q,t,s,z) for z in ("","s","t")]
    assert pos[0][0] == [N] and rev[0][0] == []
    assert check(X,N,B,p,q,s,t,"")[0] == [N]
    assert check(N,2*X,B,p,q,s,t,"")[0] == []
    print(X, B, [len(x) for x,_ in pos], [len(x) for x,_ in rev],
          str(pos[0][1]), str(rev[0][1]))

