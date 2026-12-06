from math import gcd, isqrt
from hashlib import sha256
from runpy import run_path
from sys import argv

f = run_path(argv[1])
E, S, BASE, pell, W = (f[k] for k in ("E","S","BASE","pell","W"))
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")
assert pell(E,5)[1] == 3 and pell(S,5) == (1,0)
assert E%128 == S%128 == 64

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def factors(n):
    out = []
    for d in range(2,isqrt(n)+1):
        if n%d == 0:
            out.append(d)
            while n%d == 0:
                n //= d
    return out+[n] if n>1 else out

def divide(a,b):
    q = 0
    while a and a.bit_length() >= b.bit_length():
        j = a.bit_length()-b.bit_length()
        q ^= 1<<j
        a ^= b<<j
    return q,a

def pgcd(a,b):
    while b:
        a,b = b,divide(a,b)[1]
    return a

def mul(a,b):
    c = 0
    while b:
        if b&1:
            c ^= a
        a <<= 1
        b >>= 1
    return c

def reduce_fraction(a,b):
    d = pgcd(a,b)
    u,r = divide(a,d)
    v,s = divide(b,d)
    assert r == s == 0
    return u,v

def add(f,g):
    a,b = f
    c,d = g
    return reduce_fraction(mul(a,d)^mul(b,c),mul(b,d))

def certificate(p,n):
    assert prime(p) and pell(n,p)==(1,0)
    assert all(pell(n//q,p)!=(1,0) for q in factors(n))
    a = (n&-n).bit_length()-1
    u = n>>a
    if u == 1:
        return 1,(0,1)
    m,v = 1,2%u
    while v not in (1,u-1):
        m,v = m+1,2*v%u
    x = pell(64<<max(0,a-6),p)[0]
    word = 0
    for j in range(m):
        assert x
        word |= (pow(x,(p-1)//2,p)==p-1)<<j
        x = (2*x*x-1)%p
    return m,reduce_fraction(word,(1<<m)|1)

def crt(t,m,a,n):
    assert gcd(m,n)==1
    return t+m*((a-t)*pow(m,-1,n)%n),m*n

native = [(6829,1366,683,648,776,11,0x801),
          (7793,866,433,197,6585,36,0x555555555),
          (9421,9422,673,22,8742,48,0x249249249249)]
F = (0,1)
t,M = 0,1
for p,n,T,b,v,period,denom in native:
    m,g = certificate(p,n)
    assert (m,g[1]) == (period,denom)
    F = add(F,g)
    assert T == n//gcd(n,S)
    assert pell(S*T*p,p*p) == (1,0)
    assert W(pell(E+S*b,p*p)[1])%(p*p) == v*p
    t,M = crt(t,M,b,T*p)

assert F == (0x49d685350d8dc9d791a6,0xe39c70e39249c70e39c7)
assert F[1].bit_length()-1 == 79
assert (t,M) == (186186681682303318,99788950941413177539)

r = 256
n = 1<<(r+1)
b = (pow(S//64,-1,n)*((1<<r)-E//64))%n
t,P = crt(t,M,b,n)
assert (E+S*t)%(64*n) == 64<<r
for p,_,_,_,v,_,_ in native:
    assert W(pell(E+S*t,p*p)[1])%(p*p) == v*p

assert add(certificate(13,3)[1],certificate(29,6)[1]) == (0,1)
assert certificate(89,44) == (5,(8,31))
print("degree",79,"forced extra charge",r+1-79)
print("r=256 representative",t)
print("r=256 period",P)
