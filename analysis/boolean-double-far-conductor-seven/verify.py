from fractions import Fraction as F
from math import factorial, gcd

def factor(n):
    out, p = [], 2
    while p*p <= n:
        k = 0
        while n % p == 0:
            n //= p
            k += 1
        if k:
            out.append((p, k))
        p = 3 if p == 2 else p+2
    return out + ([(n, 1)] if n > 1 else [])

def atan8(q):
    return sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(8))

pi0 = 16*atan8(5)-4*atan8(239)
err = F(16,17*5**17)+F(4,17*239**17)+F(4**26,factorial(26))
assert err < F(1,10**6)

def cosine(t):
    r = t - (t+F(1,2))//1
    x = 2*pi0*r
    return sum((-1)**i*x**(2*i)/factorial(2*i) for i in range(13))

def centered(v, p):
    return (v+p//2)%p-p//2

X, A, p = 80_000_000_000_000, 872, 80039
assert X**7 <= (9*A)**25 and (9*A)**250 <= X**71
assert X**351 <= p**1000 <= X**355 and p%4 == 3
assert factor(p) == [(p,1)] and factor(A//8) == [(109,1)]
assert X < 2**47                             # sqrt(log X) < 7

for d0 in (0,1):
    h, t = 3**4+5**d0, 3**12+5**d0
    Delta = (h-t)//72
    assert h <= X//2 and t <= X//2 and h-t == 72*Delta
    assert abs(Delta)**25 <= X**7
    for q,C,D,sign in ((254699,1729,1285169461,1),
                       (134243,203,5769308471,-1)):
        n = h+9*A*p*q
        assert X < n <= 2*X and n%24 == 10+4*d0
        assert q > p and q%4 == 3 and factor(q) == [(q,1)]
        assert gcd(A*p*q,8*abs(Delta)) == 8
        assert (A//8)*p*q+Delta == C*D and (C*D)%4 == 1
        assert D**20 >= X**13 and C**10 <= X**3 and C%7 == 0
        assert all(k == 1 for ell,k in factor(C*D))
        assert any(ell >= 7 and ell%4 == 1 for ell,k in factor(C))
        fd = factor(D)
        assert all(ell%4 == 3 and k == 1 for ell,k in fd)
        assert (-1)**len(fd) == sign == 2*(C%4 == 1)-1
        assert all(100*abs(centered(g*D,v)) > v
                   for v in (p,q) for g in range(1,7))
        assert all(10*abs(centered(D,v)) > v for v in (p,q))

        total = F(0)
        for a in range(1,7):
            for b in range(1,7):
                phase = F((C//7)*a*D,p)+F((C//7)*b*D,q)
                assert phase == (F((A//8)*(a*q+b*p),7)
                                 + Delta*(F(a,7*p)+F(b,7*q)))
                total += cosine(phase)
        total *= F(sign,36)
        print(n%24,q,C,sign,(1000*(total-err))//1,
                          (1000*(total+err))//1+1)
