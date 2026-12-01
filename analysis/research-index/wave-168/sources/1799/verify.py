from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, lcm, prod

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE = (39480499, 2496966)

def W(z):
    return 100*z**4+36*z*z+5

def target(z):
    return 5*W(z)-25

def mul(a,b,p):
    x,y = a
    z,w = b
    return (x*z+250*y*w)%p,(x*w+y*z)%p

def power(b,n,p):
    a = (1,0)
    while n:
        if n&1:
            a = mul(a,b,p)
        b = mul(b,b,p)
        n //= 2
    return a

def pell(n,p):
    return power(BASE,n,p)

def primes(n):
    f = bytearray(b"\1")*(n+1)
    f[:2] = b"\0\0"
    for p in range(2,isqrt(n)+1):
        if f[p]:
            f[p*p::p] = b"\0"*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if f[p]]

def isprime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

def leg(x,p):
    r = pow(x%p,(p-1)//2,p)
    return -1 if r == p-1 else r

ps = primes(504821)

def prime_factors(n):
    for p in ps:
        if p*p>n:
            break
        if n%p == 0:
            yield p
            while n%p == 0:
                n //= p
    if n>1:
        yield n

def order(b,p):
    n = p-leg(10,p)
    assert power(b,n,p) == (1,0)
    for f in prime_factors(n):
        while n%f == 0 and power(b,n//f,p) == (1,0):
            n //= f
    return n

def sqrtmod(a,p):
    a %= p
    if not a:
        return 0
    if leg(a,p) != 1:
        return None
    s,t = 0,p-1
    while t%2 == 0:
        s,t = s+1,t//2
    z = 2
    while leg(z,p) != -1:
        z += 1
    c,x,b = pow(z,t,p),pow(a,(t+1)//2,p),pow(a,t,p)
    while b != 1:
        i,u = 0,b
        while u != 1:
            i,u = i+1,u*u%p
        g = pow(c,1<<(s-i-1),p)
        x,c = x*g%p,g*g%p
        b,s = b*c%p,i
    return x

def active(p):
    r = sqrtmod(-11,p)
    if r is None:
        return False
    roots = []
    for tau in (-178+40*r,-178-40*r):
        u = tau*pow(2,-1,p)%p
        v = sqrtmod((u*u-1)*pow(250,-1,p),p)
        if v is not None:
            roots.extend([(u,v),(u,-v)])
    if not roots:
        return False
    n = order(pell(2*S,p),p)
    a,b = pell(2*E,p)
    return any(power(mul((a,-b),r0,p),n,p) == (1,0) for r0 in roots)

d0 = gcd(E,S)
assert d0 == 600836544 and pell(E,5)[1] == 3 and pell(S,5) == (1,0)
J = sorted(2**a*3**b*prod(p**v for p,v in zip((7,11,19,23,31),bits))
           for a in range(7) for b in range(3)
           for bits in product((0,1),repeat=5))
assert len(J) == 672 and J[-1] == d0


MASK = int("c33cf8650dbad631deb753843118ff00162e2aa5f626cc192be8c52f8955f0ab4b7953d8bf871bd5dbe8f798666e9057e4d2c2952e1bffe813f3ee058207129bfa1703101965b50e248b6a810ebefae9c14d40a3",16)
assert MASK.bit_count()==336 and MASK.bit_length()<=len(J)
def valuations(j,p):
    d,q=1,p
    while pell(j,q)[1]==0:
        d,q=q,q*p
    return d
den=[valuations(j,2)*valuations(j,5) for j in J]
def row(p):
    v=0
    for i,m in enumerate(den):
        a,r=divmod(pell(J[i],m*p)[1],m)
        assert r==0
        symbol=leg(a,p)
        assert symbol in (-1,1)
        v |= (symbol==-1)<<i
    return v
def push(pivots,x):
    while x:
        i=x.bit_length()-1
        if i not in pivots:
            pivots[i]=x
            return
        x ^= pivots[i]
primes_active=[p for p in ps if p%4==1 and p!=5 and active(p)]
assert len(primes_active)==677 and primes_active[-2:]==[504817,504821]
piv={}
for p in primes_active[:-1]:
    v=row(p)
    assert not ((v & MASK).bit_count()%2)
    push(piv,v)
assert len(piv)==671
r5=row(5)
assert (r5&MASK).bit_count()%2
push(piv,r5)
assert len(piv)==672
assert (row(504821)&MASK).bit_count()%2
print("676 active through 504820; unique 336-mask; next at 504821 contradicts")
