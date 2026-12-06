from fractions import Fraction as F
from math import gcd

def factor(n):
    out, p = [], 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            out.append((p, e))
        p = 3 if p == 2 else p+2
    return out + ([(n, 1)] if n > 1 else [])

def center(v, p):
    return (v+p//2)%p-p//2

X, A, p, q = 80_000_000_000_000, 872, 80039, 134243
f, ell, C0, D0 = 7, 29, 203, 5769308471
assert factor(A//8) == [(109,1)]
assert X**7 <= (9*A)**25 and (9*A)**250 <= X**71
assert X**351 <= p**1000 <= X**355 and p < q
assert all(v%4 == 3 and factor(v) == [(v,1)] for v in (p,q))
assert 17**100 <= X**9 < 18**100 and ell**100 <= X**11
assert D0**20 >= X**13 and C0**10 <= X**3
assert X < 2**47

for d0 in (0,1):
    h, t = 3**4+5**d0, 3**12+5**d0
    Delta = (h-t)//72
    n = h+9*A*p*q
    assert h-t == 72*Delta and max(h,t) <= X//2
    assert X < n <= 2*X and n%24 == 10+4*d0
    assert gcd(A*p*q,8*abs(Delta)) == 8
    z = (A//8)*p*q+Delta
    assert z == C0*D0 and z%4 == 1
    assert all(e == 1 for v,e in factor(z))
    x, y = (A//8)*q%ell, (A//8)*p%ell
    assert x*y%ell == (-(A//8)*Delta)%ell == 18

    phases = []
    for C,D,sign in ((C0,D0,-1),(C0//f,f*D0,1)):
        assert C*D == z and C%ell == 0
        fd = factor(D)
        assert all(v%4 == 3 and e == 1 for v,e in fd)
        assert sign == (-1)**len(fd)
        assert all(100*abs(center(g*D,v)) > v
                   for v in (p,q) for g in range(1,7))
        jp,jq = center(D,p),center(D,q)
        assert 10*abs(jp) > p and 10*abs(jq) > q
        assert (4*abs(jp) <= p) == (sign == -1)
        phases.append(F((C//ell)*D,p)+F((C//ell)*D,q))
        print(n%24,C,D,sign,x,y,x*y%ell,jp,jq)

    assert phases[0] == phases[1]
    # 原始 Fourier 和在共同固定频率 (1,1) 上不具备这次相位配对。
    assert ((f-1)*D0*(p+q)) % (p*q) != 0
