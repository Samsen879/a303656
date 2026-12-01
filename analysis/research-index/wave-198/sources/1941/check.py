from fractions import Fraction as F
from math import gcd, isqrt

p = 43
factors = (2, 7, 13, 29, 43, 73, 197, 1009, 3529)
assert gcd(3**1176-1, 5**3528-1) == 2**5*7**3*13*29*43*73*197*1009*3529
assert all(all(q % d for d in range(2, isqrt(q)+1)) for q in factors)
assert pow(3, 1176, p*p) == 560
for d in (8, 3536):
    residues = {(pow(3,1176*i,p*p)+pow(5,d,p*p)) % (p*p)
                for i in range(p)}
    assert len(residues) == p and {x % p for x in residues} == {14}

gain_factor = F(44,43)*(1-F(1,43**2))-1
assert gain_factor == F(1805,79507)
lower = (1+F(4785,100000))*F(43,44)-1
assert lower == F(21151,880000)
assert gain_factor*(1+lower) > F(23248,10**6)

def crt(x, m, y, q):
    return x+m*((y-x)*pow(m,-1,q) % q)

def norm(w, p):
    return next((a,b) for a in range(p) for b in range(p)
                if (a*a+b*b-w) % p == 0)

s,t = 3**2352+5**8, 3**3528+5**3536
for r in (71,179):
    for live in (s,t):
        for scale in (1,43):
            inv = pow(7*scale,-1,216)
            u = crt(inv,216,pow(scale,-1,7),7)
            v = crt((54 if r == 71 else 0)*inv,216,0,7)
            K = 49*scale**2
            a,b = norm((11-live)*pow(K,-1,19) % 19,19)
            u,v = crt(u,1512,a,19),crt(v,1512,b,19)
            M = 1512*19
            a,b = norm(-live*pow(K,-1,43) % 43,43) if scale == 1 else (1,0)
            u,v = crt(u,M,a,43)+43*M*(s+t),crt(v,M,b,43)
            n = live+K*(u*u+v*v)
            assert n > max(s,t)
            assert (n%216,n%343,n%19) == (r,341,11)
            assert (n-live)//49 == (scale*u)**2+(scale*v)**2
            if scale == 1:
                assert n % 43 == 0
            else:
                assert ((n-live)//49) % 43**3 == 43**2

            Q = 49*M
            k = next(k for k in range(1,43) if (s+43*k-t) % 43**2)
            bad = n+Q*((s+43*k-n)*pow(Q,-1,43**2) % 43**2)
            assert bad % Q == n % Q
            assert all((bad-z)%43 == 0 and (bad-z)%43**2 for z in (s,t))

print("selector comparison, lift counts, and native norm/veto checks passed")