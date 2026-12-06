from hashlib import sha256
from math import gcd, isqrt, lcm

def odd(n):
    return n//(n&-n)

def nm(z):
    return z[0]**2+z[1]**2

def mul(z,w):
    a,b = z
    c,d = w
    return a*c-b*d,a*d+b*c

def mm(z,w,m):
    a,b = mul(z,w)
    return a%m,b%m

def power(z,k,m):
    w = (1,0)
    while k:
        if k&1:
            w = mm(w,z,m)
        z = mm(z,z,m)
        k //= 2
    return w

def seed(m,v):
    x,y,z = v
    assert m%2 and sum(w*w for w in v) == m and gcd(z,m) == 1
    inv = pow(z,-1,m)
    u = (x*inv%m,y*inv%m)
    assert nm(u)%m == m-1
    return u

def gg(z,w):
    while w != (0,0):
        d = nm(w)
        a,b = mul(z,(w[0],-w[1]))
        q = ((2*a+d)//(2*d),(2*b+d)//(2*d))
        v = mul(q,w)
        z,w = w,(z[0]-v[0],z[1]-v[1])
    return z

def saturate(m,b):
    d = gcd(m,b)
    while True:
        e = gcd(m,d*d)
        if e == d:
            return d
        d = e

def lift_axis(m,b,r):
    d = gcd(m,b)
    D = saturate(m,d)
    assert (r*r+1)%d == 0
    while d < D:
        e = gcd(D,d*d)
        assert e > d
        r = (r-(r*r+1)*pow(2*r,-1,e))%e
        assert (r*r+1)%e == 0
        d = e
    z = gg((D,0),(r,1))
    assert nm(z) == D
    return D,z

def blocks(m,u,L):
    w = power(u,2*L,m)
    prev = 1
    out = {}
    for j in range(m.bit_length()+1):
        now = saturate(m,gcd(m,w[0]-1,w[1]))
        assert now%prev == 0
        if now != prev:
            b = now//prev
            if j >= 2:
                assert b%(2<<j) in (1,(1<<j)-1)
            out[j] = b
        w = mm(w,w,m)
        prev = now
    return out

u = seed(125,(3,10,4))
assert u == (32,65) and gcd(125,u[1]) == 5
D,w = lift_axis(125,u[1],u[0])
assert D == 125 and sorted(map(abs,w)) == [2,11]
assert blocks(125,u,1) == {1:125}

# A late block can be split (17) or have an even inert valuation (49).
assert blocks(17,seed(17,(2,2,3)),1) == {2:17}
assert blocks(245,seed(245,(1,10,12)),1) == {1:5,3:49}
assert 245 == 14**2+7**2 and 245%49 == 0 and 245%343 != 0

assert blocks(385,seed(385,(4,15,12)),1) == {1:5,2:11,3:7}
assert all(385%p==0 and 385%(p*p)!=0 for p in (7,11))
assert blocks(33,seed(33,(2,2,5)),1) == {2:33}
assert blocks(9,seed(9,(2,2,1)),1) == {2:9}
assert 33%8 == 9%8 == 1 and 33%9 == 6 and 33%121 == 33
assert 9 == 3**2+0**2

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r == 0 and C.bit_length() == 832
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
m0 = C-2370**2
a,b = m0,pow(2,(m0-1)//4,m0)
assert (b*b+1)%m0 == 0
while b*b > m0:
    a,b = b,a%b
v = b,isqrt(m0-b*b),2370
assert sum(c*c for c in v) == C

points = [v]
for s in (1,-1):
    n = (1,-1,s)
    k,r = divmod(sum(a*b for a,b in zip(v,n)),3)
    assert r == 0
    points.append(tuple(a-2*k*b for a,b in zip(v,n)))

L = lcm(*(odd(e) for e in
          (540,270,113,200,2370,441,39929,C-1,C+1,m0-1,m0+1)))
assert L.bit_length() == 3348
assert sha256(str(L).encode()).hexdigest() == (
    "35b8c17654cd8a680203f876c1f9deefc33a4dd962238de14d51fbf71bed9c81")
out = []
for V in points:
    row = []
    for i in range(3):
        u = seed(C,V[i:]+V[:i])
        a,b = power(u,L << (C.bit_length()+1),C)
        row.append(gcd(C,a-1,b))
    out.append(row)
assert out == [[1,1,1]]*3
print("split saturation:",w,"norm:",nm(w))
print("native gcds:",out,"C norm status: UNKNOWN")
