from collections import Counter
from fractions import Fraction as F
from math import gcd

def in_support(n):
    p = 2
    while p*p <= n:
        if n%p == 0 and (p < 7 or p%4 != 3):
            return False
        while n%p == 0:
            n //= p
        p += 1
    return n == 1 or (n >= 7 and n%4 == 3)

def orbit(a,b,e):
    if e == 1:
        return [0]
    start,step = a%e,b%e
    assert gcd(step,e) == 1
    t,out = start,[]
    while not out or t != start:
        out.append(t)
        t = t*step%e
    return out

def collision(e):
    c,d = orbit(27,9,e),orbit(5,25,e)
    assert len(c)%2 == len(d)%2 == 1
    hist = Counter((a+b)%e for a in c for b in d)
    return F(sum(z*z for z in hist.values()),(len(c)*len(d))**2)

partial = sum(collision(e)/e for e in range(1,401) if in_support(e))
floor = partial.numerator*10**12//partial.denominator
assert floor == 1046500848948
assert collision(341) == F(109,16875)
assert collision(11)*collision(31) == F(377,84375)
for e,r in ((7,F(5,27)),(23,F(61,1331)),(49,F(5,189)),
            (77,F(13,675)),(121,F(13,1375)),(343,F(5,1323))):
    assert collision(e) == r
print("H400 floor at 10^12, joint and marginal collisions",
      floor,collision(341),collision(11)*collision(31))

def capped(n,p,a):
    if n == 0:
        return a
    r = 0
    while r < a and n%p == 0:
        n //= p
        r += 1
    return r

def exact(p,v):
    return F(p-1,p+1)*sum(F(1,p**j) for j in range(v+1))

for p in (7,11):
    for v in range(4):
        q,h = p**4,p**v
        yes = sum(capped(z,p,4)%2 == 0 and
                  capped((z+h)%q,p,4)%2 == 0 for z in range(q))
        assert 0 <= F(yes,q)-exact(p,v) <= F(2,q)

G = 9796248
X,s,t,n = 2*G,32,368,19592932
assert X < n <= 2*X and n%216 == 4
assert s%16 == t%16 and n%16 == (s+4)%16
u,h = (n-t)//4,(t-s)//4
assert u%4 == 1 and u%3 == 2 and h == 84
assert u == 430**2+2171**2 and u+h == 232**2+2201**2
assert t+4*u == n and (n+432-t)//4-u == 108
assert h%7 == 0 and h%49 != 0
print("native active step, u, h and singular factor",432,u,h,F(8,7))
