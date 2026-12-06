from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt

def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))

def factors(n):
    ans, d = [], 2
    while d*d <= n:
        if n % d == 0:
            w = 1
            while n % d == 0:
                n //= d
                w *= d
            ans.append((d,w))
        d += 1
    if n > 1:
        ans.append((n,n))
    return ans

def order(a,p):
    n = p-1
    for q,_ in factors(n):
        while n % q == 0 and pow(a,n//q,p) == 1:
            n //= q
    return n

rows = []
for p in range(7,464,4):
    if not prime(p) or p in (7,19,31,11,71):
        continue
    a,b = order(9,p),order(pow(5,18,p),p)
    y = max([p]+[q*w for q,w in factors(a)+factors(b)])
    if y <= 463:
        rows.append((y,p,a//gcd(a,315),b//gcd(b,5)))
assert [(y,p,a,b) for y,p,a,b in rows if y == 463] == [(463,463,11,77)]
old = [(p,a,b) for y,p,a,b in rows if y < 463]
assert all(a % 7 for p,a,b in old)
v7 = [p for p,a,b in old if b % 7 == 0]
r11 = [p for p,a,b in old if a % 11 == 0 or b % 11 == 0]
assert v7 == [43,127,211,239,379] and r11 == [23,67,199,331,419]
assert next((a,b) for p,a,b in old if p == 419) == (209,209)
other = [max(a,b) for p,a,b in old if p not in v7+r11]
assert 1-sum(F(1,a) for a in other) == F(5084,188955)

def read(p,i,j):
    return (pow(3,630*i,p)+pow(5,5+90*j,p)) % p

def hist(p,I,J):
    return Counter(read(p,i,j) for i in I for j in J)

def masks(p):
    h = [0]*p
    for i in range(11):
        for j in range(11):
            h[read(p,i,j)] |= 1 << (11*i+j)
    return h

assert all(read(43,0,j) != 3 for j in range(7))
assert max((a|b).bit_count() for a in masks(23) for b in masks(67)) == 21
for p in (199,331):
    assert max(hist(p,range(11),range(11)).values()) == 2
for i in range(19):
    for j in range(19):
        assert max(hist(419,range(i,209,19),range(j,209,19)).values()) <= 2

h = hist(463,range(11),range(77))
assert tuple(Counter(h[t] for t in range(463))[k] for k in range(6)) \
       == (89,66,209,55,22,22)
left, fill = 282, []
for cap in sorted((h[t] for t in range(463)), reverse=True):
    used = min(cap,left)
    fill.append(used)
    left -= used
assert left == 0 and Counter(fill) == {5:22,4:22,3:28,0:391}
c = F(462,463**2)*sum(F(282,282-u) for u in fill)-1
assert c == F(6931293,255869337817)
print(max(fill), 282, c)
