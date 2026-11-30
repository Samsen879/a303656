from math import gcd, isqrt

X, h, hp = 80_000_000_000_000, 3**4+1, 3**12+1
A, p = 968, 80039
a, delta = 9*A, (h-hp)//9

def prime(n):
    return n > 1 and all(n%d for d in range(2,isqrt(n)+1))

def v(n,p):
    e = 0
    while n%p == 0:
        n //= p
        e += 1
    return e

assert hp <= X//2 and (h-hp)%864 == 0 and (h-hp)%11 != 0
assert A == 22**2+22**2 and A%3 and v(A,2) == 3
assert gcd(A,abs(delta)) == 8 and prime(p) and p%4 == 3
assert X**7 <= a**25 and a**250 <= X**71
assert X**351 <= p**1000 and p**200 <= X**71

for q, positive in ((116239,True),(114799,False)):
    assert prime(q) and q%4 == 3 and p < q
    x = A*p*q
    n, m = h+9*x, x+delta
    assert X <= n <= 2*X and n%24 == 10
    assert gcd(x,abs(delta)) == 8 and x%3 and m%3
    assert all(v(m,ell)%2 == 0 for ell in (3,7,11))
    if positive:
        assert m == 33878**2+3000798**2
    else:
        assert prime(383) and 383%4 == 3 and v(m,383) == 1
    print(q,n,m,int(positive))
