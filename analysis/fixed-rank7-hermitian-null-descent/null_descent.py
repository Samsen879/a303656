from hashlib import sha256
from math import gcd, isqrt

zero,one = (0,0),(1,0)

def G(n):
    return n,0

def add(z,w):
    return z[0]+w[0],z[1]+w[1]

def neg(z):
    return -z[0],-z[1]

def conj(z):
    return z[0],-z[1]

def mul(z,w):
    a,b = z
    c,d = w
    return a*c-b*d,a*d+b*c

def norm(z):
    return z[0]**2+z[1]**2

def quotient(z,w,exact=False):
    a,b = mul(z,conj(w))
    n = norm(w)
    if exact:
        assert a%n == b%n == 0
        return a//n,b//n
    return (2*a+n)//(2*n),(2*b+n)//(2*n)

def bezout(a,b):
    x,y,u,v = one,zero,zero,one
    while b != zero:
        q = quotient(a,b)
        a,b = b,add(a,neg(mul(q,b)))
        x,y = y,add(x,neg(mul(q,y)))
        u,v = v,add(u,neg(mul(q,v)))
    return a,x,u

def H(s,w,a,b):
    return s*(norm(a)-norm(b))+2*mul(mul(a,conj(b)),conj(w))[0]

def descend(s,w,a,b):
    assert b != zero and H(s,w,a,b) == 0
    g,_,_ = bezout(a,b)
    a,b = quotient(a,g,True),quotient(b,g,True)
    u,x,y = bezout(a,b)
    assert norm(u) == 1
    c,d = neg(mul(y,conj(u))),mul(x,conj(u))
    assert add(mul(a,d),neg(mul(b,c))) == one
    first = add(mul(G(s),c),mul(w,d))
    second = add(mul(conj(w),c),neg(mul(G(s),d)))
    h = add(mul(conj(a),first),mul(conj(b),second))
    assert norm(h) == s*s+norm(w)
    return h

def from_integer(s,w,gamma):
    assert norm(gamma) == s*s+norm(w)
    z = add(gamma,neg(w))
    h,_,_ = bezout(z,G(s))
    a,b = quotient(z,h,True),quotient(G(s),h,True)
    assert H(s,w,a,b) == 0 and norm(bezout(a,b)[0]) == 1
    return a,b

s,w = 6,(2,3)
pairs = {(a,b) for a in range(-7,8) for b in range(-7,8) if a*a+b*b==49}
assert pairs == {(7,0),(-7,0),(0,7),(0,-7)}
assert all(((a-w[0])%s,(b-w[1])%s)!=(0,0) for a,b in pairs)
a,b = (5,-2),(3,-9)
P = add(mul(G(s),a),mul(w,b))
assert mul(G(5),P) == mul((21,28),b)
assert norm(bezout(a,b)[0]) == 1 and H(s,w,a,b) == 0
assert gcd(*b)==3 and s%gcd(*b)==0 and norm(b)>s*s
h = descend(s,w,a,b)
assert h == (0,-7)
a0,b0 = from_integer(s,w,(7,0))
assert norm(b0) <= s*s and norm(b0)>1
assert 4**2+4**2+1 == 33 and 33%9 == 6

def first_convergent_above(x,y,U):
    p0,p1,q0,q1 = 0,1,1,0
    while y:
        a,r = divmod(x,y)
        x,y = y,r
        p0,p1,q0,q1 = p1,a*p1+p0,q1,a*q1+q0
        if q1 > U:
            assert gcd(p1,q1) == 1
            return p1,q1
    raise AssertionError("no denominator exceeds cutoff")

def gap(x,y,U,twice_upper):
    p,q = first_convergent_above(x,y,U)
    delta = abs(q*x-p*y)
    assert q > U and 2*(y-U*delta) > q*twice_upper
    return p,q

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r == 0 and C.bit_length() == 832
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
s = 2370
m = C-s*s
a,b = m,pow(2,(m-1)//4,m)
assert (b*b+1)%m == 0
while b*b>m:
    a,b = b,a%b
x,y = b,isqrt(m-b*b)
assert x*x+y*y+s*s == C and gcd(C,s) == 1

R,B = 1<<130,s
assert gap(x,y,R*B,s*max(R,B)**2) == (
    26075838632237317410693530120293741451471643,
    18631604577455458555436428544291427428074786)
T = 1<<138
assert gap(x,y,T,max(T,s)**2) == (
    495794496071076853988764209667103927113091,
    354253112728459971228542741093207657125626)
print("rational quotient (21+28i)/5 descends to:",h)
print("native null exclusion: |a| <= 2^130, |b| <= 2370")
print("native integral norm exclusion: |gamma-w| <= 2^138; C UNKNOWN")
