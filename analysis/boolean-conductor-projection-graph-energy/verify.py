from fractions import Fraction as F
from math import gcd, lcm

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

X, A, p, Y, ell = 80_000_000_000_000, 872, 80039, 17, 19
assert Y**100 <= X**9 < (Y+1)**100 and ell**10 <= X
assert X**7 <= (9*A)**25 and (9*A)**250 <= X**71
assert X**351 <= p**1000 <= X**355 and p%4 == 3
assert factor(p) == [(p,1)] and factor(A//8) == [(109,1)]
assert X < 2**47                         # sqrt(log X) < 7

for d0 in (0, 1):
    h, t = 3**4+5**d0, 3**12+5**d0
    Delta = (h-t)//72
    assert h-t == 72*Delta and abs(Delta)**25 <= X**7
    assert max(h,t) <= X//2
    for q,C,D,sign in ((254699,1729,1285169461,1),
                       (142979,323,3861872063,-1)):
        n = h+9*A*p*q
        assert X < n <= 2*X and n%24 == 10+4*d0
        assert p < q and q%4 == 3 and factor(q) == [(q,1)]
        assert gcd(A*p*q,8*abs(Delta)) == 8
        assert (A//8)*p*q+Delta == C*D and C*D%4 == 1
        assert D**20 >= X**13 and C**10 <= X**3 and C%ell == 0
        assert all(e == 1 for l,e in factor(C*D))
        assert any(l >= 7 and l%4 == 1 for l,e in factor(C))
        fd = factor(D)
        assert all(l%4 == 3 and e == 1 for l,e in fd)
        assert (-1)**len(fd) == sign == 2*(C%4 == 1)-1
        assert all(100*abs(center(g*D,v)) > v
                   for v in (p,q) for g in range(1,7))
        assert all(20*abs(center(D,v)) > v for v in (p,q))

        U = [v for v in range(C) if gcd(v,C) == 1]
        ds = [d for d in range(1,Y+1) if C%d == 0]
        x,y = ((A//8)*q)%C, ((A//8)*p)%C

        def P(d,f):
            vals = [f(u) for u in U if (u-x)%d == 0]
            return sum(vals)/len(vals)

        if C == 1729:
            assert ds == [1,7,13]
            def f(u):
                return (F((u-x)%7==0)-F(1,6))*(F((u-x)%13==0)-F(1,12))
            assert P(7,f)+P(13,f)-P(1,f) == 0
            assert P(lcm(*ds),f) == F(55,72)
        else:
            assert ds == [1,17]

        m = ell-1
        R = [[sign*(F(i==x%ell)-F(1,m))*(F(j==y%ell)-F(1,m))
              for j in range(1,ell)] for i in range(1,ell)]
        assert x*y%ell == (-(A//8)*Delta)%ell
        assert all(sum(row)==0 for row in R)
        assert all(sum(col)==0 for col in zip(*R))
        norm = sum(v*v for row in R for v in row)
        assert norm == F(289,324)
        assert sum(R[i-1][j-1] for i in range(1,ell) for j in range(1,ell)
                   if i*j%ell == x*y%ell) == sign*F(17,18)
        print(n%24,q,C,sign,ds,x%ell,y%ell,norm)
