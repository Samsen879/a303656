from math import gcd, isqrt, prod

def val(n, p):
    assert n
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

def shift(c, d, i, j, m):
    assert 0 <= i <= c and 0 <= j <= d
    return (pow(3, c-i, m) + pow(5, d-j, m)) % m

def passes(c, d, i, j, p, e, offset):
    m = p**e
    z = (shift(c,d,0,0,m) + offset - shift(c,d,i,j,m)) % m
    if not z:
        return True
    k = val(z,p)
    return (e-k == 1 or (z >> k) % 4 == 1) if p == 2 else k % 2 == 0

# A 3x3 common survivor box from the construction with S={7,11}.
a,Qx,b,Qy,w = 4980360,4601852640,366848790,732112920,2
c,d = a+2*Qx+w+1,b+2*Qy
rows = [(2,10,2),(3,7,0),(7,5,49),(11,5,1)]
for i,j in [(0,0)] + [(a+x*Qx,b+y*Qy) for x in range(3) for y in range(3)]:
    assert all(passes(c,d,i,j,*row) for row in rows)

p,c,d = 2851,78,1141
assert all(p % q for q in range(2,isqrt(p)+1))
assert tuple(next(k for k in range(1,p) if pow(g,k,p)==1)
             for g in (3,5)) == (38,95)
assert gcd(3**38-1,5**95-1) == 4*p
for I, expected in [((38,76),[1,1,1,1]), ((38,40),[1,1,0,0])]:
    cells = [(i,j) for i in I for j in (570,1140)]
    assert all(passes(c,d,i,j,2,3,2) and passes(c,d,i,j,3,2,0)
               for i,j in [(0,0)] + cells)
    actual = [val((shift(c,d,0,0,p*p)-shift(c,d,i,j,p*p))%(p*p),p)
              for i,j in cells]
    assert actual == expected
    print(I, actual)

p = 625552508473588471
fs = (2,3,5,31,67,391337,25654001)
assert all(all(q % a for a in range(2,isqrt(q)+1)) for q in fs)
assert prod(fs) == p-1 and pow(3,p-1,p) == 1
# Full Lucas certificate, also certifying ord_p(3)=p-1.
assert all(gcd(pow(3,(p-1)//q,p)-1,p)==1 for q in fs)
assert pow(5,31,p)==1 and 5 % p != 1
print("chain orders", p-1, 31)

