from itertools import product
from math import gcd, isqrt, prod

def v(z,p):
    assert z
    k = 0
    while z % p == 0:
        z //= p
        k += 1
    return k

def bad(z,p,e):
    z %= p**e
    if not z:
        return False
    k = v(z,p)
    return (k+2 <= e and (z >> k) % 4 == 3) if p == 2 else k % 2 == 1

def requirements(z):
    k = v(z,2)
    z >>= k
    out = {2:k+2} if z % 4 == 3 else {}
    t = 3
    while t*t <= z:
        k = 0
        while z % t == 0:
            z //= t
            k += 1
        if t % 4 == 3 and k % 2:
            out[t] = k+1
        t += 2
    if z % 4 == 3:
        out[z] = 2
    return out

H,n = 2312,610802
assert H == 3**7+5**3 and n-H == 69**2+777**2
S = {3**a+5**b for a,b in product(range(8),range(5)) if 3**a+5**b<H}
assert 3**8 > H and 5**5 > H and len(S) == 37
A = [requirements(n-h) for h in (754,8,10,34,82,106)]
assert len(set().union(*A)) == sum(map(len,A))

prices = []
for e in (2,3,4):
    rows = [(2,10),(3,4)]+[(p,e) for p in (7,11,23,59)]
    assert all(not bad(n-H,p,k) for p,k in rows)
    assert all(any(bad(n-h,p,k) for p,k in rows) for h in S)
    assert all(bad(n-h,p,2)==bad(n-h,p,3)
               for p in (7,11,23,59) for h in S | {H})
    price = prod(p**k for p,k in rows)
    assert price == prod(min(p**(max(e,k) if p>=7 else k)
                             for p,k in R.items()) for R in A)
    prices.append(price)
assert prices == [905578537780224,94622995834117825536,9887062211711137472431104]

p = 625552508473588471
G = p-1
fs = (2,3,5,31,67,391337,25654001)
assert prod(fs) == G and pow(3,G,p) == 1
assert all(all(q%d for d in range(2,isqrt(q)+1)) and
           gcd(pow(3,G//q,p)-1,p)==1 for q in fs)
assert pow(3,G,8)==pow(5,G,8)==pow(5,G,9)==1
C = 68136205867701580
a,b = [((pow(g,G,p*p)-1)//p)%p for g in (3,5)]
assert b and a*pow(3,C,p)%p == b
L = G//2
c,d = p*(L+1)*G+C,p*(L+1)*G
for scale,expected in ((1,1),(p,2)):
    for x,y in ((1,1),(L,L)):
        assert c-scale*G*x>=2 and d-scale*G*y>=0
        m = p**3
        z = (pow(3,c,m)+pow(5,d,m)
             -pow(3,c-scale*G*x,m)-pow(5,d-scale*G*y,m))%m
        assert v(z,p) == expected
print(prices)
print("pressure side length", L, "valuation 1 -> 2")

