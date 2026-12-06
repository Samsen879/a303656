from math import gcd, isqrt

X, s, q, j = 10**11, 32, 13, 108
cases = [
    (3**11+5**9, 929, 71*101, (20,23),
     [(124898662804,39971,60091,43*109),
      (162311662948,39047,79939,6091)]),
    (3**17+5**7, 1129, 4597, (20,27),
     [(124045968676,39079,61043,47*127),
      (153193081684,40429,72869,73*101)]),
]
def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))

for t,m,d,squares,rows in cases:
    h, D = (t-s)//4, m*d
    assert t*t > X and t**4 <= X**3 and s**4 <= X
    assert m == sum(x*x for x in squares) and h % q
    assert q**10 > X and q**5 <= X
    assert all(map(prime, (q,71,101,4597,43,109,6091,47,127,73)))
    K, E, signs, primes = [], [], [], []
    for n,l,r,e in rows:
        k, p = l*r, d*e
        assert prime(l) and prime(r) and l < r and l**12 > X**5
        assert X < n <= 2*X and n%216 == 4
        assert (n-s)%16 == (n-t)%16 == 4 and l%4 == r%4
        assert p**3 > X**2 and p**10 <= X**7 and min(d,e)**25 > X**8
        assert n == 4*q*k+s == 4*m*p+t
        assert gcd(m,k) == 1 and gcd((m*p)*(q*k),35) == 1
        assert 8*q*k > 2*X-s
        K.append(k); E.append(e); primes += [l,r]
        signs.append(1 if l%4 == 1 else -1)

    assert len(set(primes)) == 4 and gcd(h*D,K[0]*K[1]) == 1
    assert E[1]-E[0] == q*j and K[1]-K[0] == D*j
    assert E[1]*K[0]-E[0]*K[1] == h*j
    print(h, signs[0]*signs[1], K[0]*K[1])


# Exact full-frequency diagonal coefficient for the shifted two-prime CRT.
# Equal e is forced when B runs over a complete period.
from collections import Counter
p1,p2,cj=13,17,4
M=p1*p2
units=[e for e in range(M) if e%p1 and (e+cj)%p2]
def dw(w,e):
    a=-w*pow(e,-1,p1)%p1
    b=-w*pow(e+cj,-1,p2)%p2
    return a+p1*((b-a)*pow(p1,-1,p2)%p2)
for w,wp in ((1,1),(1,2),(1,14),(1,18)):
    counts=Counter((dw(w,e)-dw(wp,e))%M for e in units)
    expected=Counter((w-wp)*x%M for x in range(M) if gcd(x,M)==1)
    assert counts==expected
print("Exact shifted CRT Gram control")
