from fractions import Fraction as F
from math import gcd

def factor(n):
    out, r = [], 2
    while r*r <= n:
        e = 0
        while n%r == 0:
            n //= r
            e += 1
        if e:
            out.append((r,e))
        r = 3 if r == 2 else r+2
    return out + ([(n,1)] if n > 1 else [])

def center(d,p):
    return (d+p//2)%p-p//2

X = 10**15
assert all(factor(v) == [(v,1)] and v%4 == 3 for v in (7,11,79))
for A,p,q,f0,ell,expected in (
    (1768,207547,333103,19,29,(True,True)),
    (1832,188351,380047,23,37,(True,False)),
):
    assert X**7 <= (9*A)**25 and (9*A)**250 <= X**71
    assert X**351 <= p**1000 <= X**355 and p < q
    assert all(factor(v) == [(v,1)] and v%4 == 3 for v in (p,q,f0))
    assert all(v%4 == 1 and e == 1 for v,e in factor(A//8))
    assert factor(ell) == [(ell,1)] and ell%4 == 1
    assert ell**100 > X**9 and ell**100 <= X**11

    for d0 in (0,1):
        h,t = 3**4+5**d0,3**12+5**d0
        Delta = (h-t)//72
        n = h+9*A*p*q
        assert h-t == 72*Delta and max(h,t) <= X//2
        assert X < n <= 2*X and n%24 == 10+4*d0
        assert gcd(A*p*q,8*abs(Delta)) == 8
        z = (A//8)*p*q+Delta
        assert all(e == 1 for v,e in factor(z))

        divisor, phase, gates = [], [], []
        for C,sign in ((77*ell,+1),(79*ell,-1)):
            assert z%C == 0
            D = z//C
            fd = factor(D)
            assert D%f0 == 0 and all(v%4 == 3 and e == 1 for v,e in fd)
            assert (-1)**len(fd) == sign
            assert C**10 <= X**3
            assert (f0*C)**10 > X**3 or (D//f0)**20 < X**13
            assert all(20*abs(center(D,v)) > v for v in (p,q))
            assert all(100*abs(center(g*D,v)) > v
                       for v in (p,q) for g in range(1,6))
            divisor.append(D)
            phase.append(F((C//ell)*D,p)+F((C//ell)*D,q))
            gates.append(D**20 >= X**13)
            print(n%24,A,C,D,sign,int(gates[-1]))

        assert tuple(gates) == expected and phase[0] == phase[1]
        assert ((divisor[0]-divisor[1])*(p+q))%(p*q) != 0
