from fractions import Fraction
from math import gcd, isqrt, lcm

def prime(p):
    return p > 1 and all(p % k for k in range(2, isqrt(p) + 1))

def chi(p):
    return 1 if p % 4 == 1 else -1

X, s, q, j = 10**11, 3**3 + 5, 13, 108
W = lcm(216, 16, 5, 7)
for u,v,m,d,e,first,hit,other in [
    (11,9,929,7171,4687,(39971,60091),(39047,79939),(39161,81853)),
    (17,7,1129,4597,5969,(39079,61043),(40429,72869),(39323,77587)),
]:
    t = 3**u + 5**v
    h, D = (t-s)//4, m*d
    e2 = e + q*j
    p, r = first
    K = p*r
    assert any(z*z + isqrt(m-z*z)**2 == m for z in range(isqrt(m)+1))
    assert gcd(D,q) == 1 and D*e+h == q*K
    assert all(X**2 < (d*z)**3 and (d*z)**10 <= X**7 for z in (e,e2))
    assert D*e2+h == q*hit[0]*hit[1] != q*other[0]*other[1]
    values = []
    for l,z in (hit,other):
        J = l*z
        assert len({p,r,l,z}) == 4 and all(map(prime,(p,r,l,z,q)))
        assert gcd(q*h,K*J) == 1 and J % W == hit[0]*hit[1] % W
        for T in (K,J):
            n = 4*q*T+s
            assert X < n <= 2*X and 8*q*T > 2*X-s and n % 216 == 4
            assert all((n-f)%16 == 4 and gcd(n-f,35) == 1 for f in (s,t))
        values.append(Fraction(chi(p)*chi(l)*(p-1)*(r-1), K*J))
    print(W, hit[0]*hit[1] % W,
          tuple(1 if z > 0 else -1 for z in values),
          1 if sum(values) > 0 else -1)
