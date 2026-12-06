from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from hashlib import sha256

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE = (39480499, 2496966)

def W(z):
    return 100*z**4+36*z*z+5

def target(z):
    return 5*W(z)-25

def mul(a,b,m):
    x,y = a
    z,w = b
    return (x*z+250*y*w)%m,(x*w+y*z)%m

def pell(n,m):
    a,b = (1,0),BASE
    while n:
        if n&1:
            a = mul(a,b,m)
        b = mul(b,b,m)
        n //= 2
    return a

def primes(n):
    flags = bytearray(b"\1")*(n+1)
    flags[:2] = b"\0\0"
    for p in range(2,isqrt(n)+1):
        if flags[p]:
            flags[p*p::p] = b"\0"*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if flags[p]]

def prime(p):
    return p>1 and all(p%q for q in range(2,isqrt(p)+1))

def leg(x,p):
    t = pow(x%p,(p-1)//2,p)
    return -1 if t == p-1 else t

ps = primes(65000)
d0 = gcd(E,S)
assert d0 == 600836544

def weight(p):
    k,q = 0,p
    while pell(d0,q)[1] == 0:
        k += 1
        q *= p
    return k

factors = [(p,weight(p)) for p in ps if pell(d0,p)[1] == 0]
J = prod(p**k for p,k in factors)
assert (len(factors),J.bit_length()) == (274,3311)
assert sha256(str(J).encode()).hexdigest() == (
    "6e98d5e30fd6c1d5630bb6c6e6407eee35fb0715ff3755580a15cb3f5c5e381b")

p1,p2,p3 = 73589,1210397,76934989
assert all(prime(p) and weight(p) == 1 for p in (p1,p2,p3))
F0 = J*p1*p2

def Cmod(q):
    k,r = divmod(pell(d0,F0*q)[1],F0)
    assert r == 0
    return k

assert Cmod(5) == 4 and leg(5,p1) == 1 and leg(5,p2) == -1
for h,z0,c0,sign in [(12589,3557,9568,-1),(58789,43601,7767,1)]:
    assert prime(h) and (h%8,h%5,h%11) == (5,4,5)
    assert leg(h,4259) == -1 and leg(h,p1) == 1 and leg(h,p2) == sign
    assert pell(d0,h)[1] == z0 and Cmod(h) == c0 and leg(c0,h) == 1

# Recover the common phase for the old inert-prime panel.
def project(n):
    off = n
    b0 = S//d0
    while gcd(off,b0)>1:
        off //= gcd(off,b0)
    on = n//off
    return (E%on)*off*pow(off,-1,on)%n if on>1 else 0

def order(p):
    n = p-leg(10,p)
    assert pell(n,p) == (1,0)
    m = n
    for q in ps:
        if q*q > m:
            break
        if m%q:
            continue
        while m%q == 0:
            m //= q
        while n%q == 0 and pell(n//q,p) == (1,0):
            n //= q
    if m>1:
        while n%m == 0 and pell(n//m,p) == (1,0):
            n //= m
    return n

tab = []
L = 1
for p in ps:
    if p%4 == 3 and p != 11 and leg(-11,p) == 1:
        n = order(p)
        e = project(n)
        assert W(pell(e,p)[1])%p
        L = lcm(L,n)
        tab.append((p,n,e))

G = gcd(L,S)
aL = project(L)
assert (aL-E)%G == 0
t = (aL-E)//G*pow(S//G,-1,L//G)%(L//G)
EA = E+S*t
assert (len(tab),t.bit_length()) == (1636,5589)
assert all(EA%n == e for _,n,e in tab)
assert W(pell(EA,440)[1])%440 == 269

negative = [
    (1,32,2467,144,3041811),(1,34,563,2,158203),(1,36,443,106,97903),
    (1,37,2143,160,4594592),(1,40,463,16,214832),(1,41,283,2,13301),
    (2,1,487,216,237656),(2,5,307,72,46971),(2,9,163,18,13203),
    (2,13,331,96,109892),(2,17,479,102,114481),(2,25,151,6,2265),
    (2,29,643,12,206403),(2,37,227,23,25651),(2,41,467,74,108811),
    (2,45,787,33,309291),(2,49,1051,276,1105652),(2,53,751,6,56325),
    (2,61,431,8,18533),(2,65,359,36,64261),(2,73,4259,40,1209556),
    (2,81,347,20,60031),(2,85,211,28,44732),(2,89,587,35,171991),
]
for c,d,p,r,n in negative:
    assert prime(p) and p%4 == 3
    assert (EA//2-r)%n == 0 and (S//2)%n == 0
    assert pell(n,p*p) == (1,0)
    a,b = pell(r,p*p)
    v = (c*target(2*a*b)+d)%(p*p)
    assert v%p == 0 and v

small = (3,7,11,19,23,31)
for p in small:
    assert pell(EA//2,p*p) == pell(S//2,p*p) == (1,0)
forms = {(1,d) for d in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms |= {(2,d) for d in range(-31,90,4)}

def val(d,p):
    k = 0
    while d%p == 0:
        d //= p
        k += 1
    return k

for c,d in forms-{(c,d) for c,d,*_ in negative}:
    k = val(d,2)
    assert (d//2**k%4 == 3 and k+2<=6) or any(
        val(d,p)%2 and val(d,p)<4 for p in small)
assert len(forms) == 47 and E%4 == S%4 == 0
assert BASE[0]%25 == 24 and BASE[1]%2 == 0
assert (2*target(pell(EA,4259**2)[1])+73)%4259**2 == 4259*4017

# The nine coordinate identities have numerator degree at most 16.
for i in range(17):
    h = 1-250*i*i
    w,y = F(2*i,h),F(1+250*i*i,h)
    z = 2*y*w
    u,v = -60*w*w+(9+16*y)/25,80*w*w+(-12+12*y)/25
    c,d = 200*w*w+2,-100*w*w+3
    points = {
        0:(20*z*z-6*z,10*z*z+12*z),5:(20*z*z-4*z+2,10*z*z+8*z+1),
        17:(20*z*z+4,10*z*z+1),18:(20*z*z+3,10*z*z+3),
        26:(20*z*z+5,10*z*z-1),29:(20*z*z+2,10*z*z+5),
        1:(20000*w**4+280*w*w,10000*w**4-360*w*w-1),
        16:(1400*w**3*y-40*w*w-4,200*w**3*y+20*w*y+280*w*w),
        13:(u*c-v*d,u*d+v*c),
    }
    assert all(a*a+b*b == target(z)+j for j,(a,b) in points.items())

print("Shared factor gate, old-panel witness phase, and protected controls verified.")

assert all(W(pell(EA,p)[1]) % p for p in ps if p % 4 == 3)
assert gcd(Cmod(440),440)==1
assert all(gcd(Cmod(p),p)==1 for p in (p1,p2))
assert leg(5,11)==1
print("Independent control: all inert p<=65000 cleared, not only split test panel.")
