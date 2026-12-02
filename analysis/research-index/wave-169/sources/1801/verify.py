from fractions import Fraction as F
from math import gcd, isqrt, lcm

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

def pell(n,p):
    a,b = (1,0),BASE
    while n:
        if n&1:
            a = mul(a,b,p)
        b = mul(b,b,p)
        n //= 2
    return a

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

def primes(n):
    f = bytearray(b"\1")*(n+1)
    f[:2] = b"\0\0"
    for p in range(2,isqrt(n)+1):
        if f[p]:
            f[p*p::p] = b"\0"*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if f[p]]

def leg(x,p):
    v = pow(x%p,(p-1)//2,p)
    return -1 if v == p-1 else v

ps = primes(65000)

def order(p):
    n = p-leg(10,p)
    assert pell(n,p) == (1,0)
    m = n
    for q in ps:
        if q*q>m:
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

def project(n):
    m,b0 = n,S//gcd(E,S)
    while gcd(m,b0)>1:
        m //= gcd(m,b0)
    a = n//m
    return (E%a)*m*pow(m,-1,a)%n if a>1 else 0

L,panel = 1,[]
for p in ps:
    if p%4 == 3 and p != 11 and leg(-11,p) == 1:
        n = order(p)
        e = project(n)
        assert W(pell(e,p)[1])%p
        L = lcm(L,n)
        panel.append((n,e))

G = gcd(L,S)
P0 = L//G
assert (project(L)-E)%G == 0
t0 = (project(L)-E)//G*pow(S//G,-1,P0)%P0
EA,B = E+S*t0,S*P0
assert (len(panel),t0.bit_length(),P0.bit_length()) == (1636,5589,5591)
assert all(EA%n == e and B%n == 0 for n,e in panel)
assert pell(EA,11)[1] == 0 and pell(B,11) == (1,0)

def g(t):
    return t*t+356*t+49284

def read_lifts(p,n):
    assert prime(p) and prime(n)
    step = pell(2*B,p)
    assert step != (1,0) and pell(2*B*n,p) == (1,0)
    x = pell(2*EA,p)
    q = p*p
    a,b = pell(2*B*n,q)
    assert a == 1 and b%p == 0
    inv = pow(10000,-1,p)
    rows = []
    for r in range(n):
        if g(2*x[0])%p == 0:
            u,z = pell(2*(EA+B*r),q)
            assert g(2*u)%p == 0
            c = g(2*u)//p*inv%p
            s = (4*u+356)*500*z*(b//p)*inv%p
            rows.append((r,c,s,(-c*pow(s,-1,p))%p if s else None))
        x = mul(x,step,p)
    return rows

p,q,r = 9661,115933,4493
n,m,k = 4831,9661,1123
X,Y,Z = read_lifts(p,n),read_lifts(q,m),read_lifts(r,k)
assert X == [(1064,3792,4275,6433),(1313,1433,8786,4661),
             (3813,3326,875,1553),(4062,892,5386,9442)]
assert Y == [(8349,94301,33289,23578),(9545,22504,82644,105047)]
assert Z == [(531,2463,0,None),(791,2463,0,None)]

def crt(a,m,b,n):
    assert gcd(m,n) == 1
    return a+m*((b-a)*pow(m,-1,n)%n)

fixed = []
for a,c,s,_ in X:
    fixed.append([(c+s*((crt(a,n,b,m)-a)//n))%p for b,*_ in Y])
assert fixed == [[6075,876],[6208,9645],[9645,6208],[876,6075]]

H = n*m*k
M0 = H*q
assert (H,M0) == (52412982793,6076394334140869)
assert F(16*(q-1),M0) == F(192,628961218729)
v = crt(crt(X[0][0],n,Y[0][0],m),n*m,Z[0][0],k)
bad = (Y[0][3]-(v-Y[0][0])//m)*pow(H//m,-1,q)%q
assert (v,bad) == (12858596468,41729)

def reads(v):
    return [W(pell(EA+B*v,a*a)[1])%(a*a) for a in (p,q,r)]

assert reads(v) == [6075*p,12158*q,2463*r]
assert reads(v+bad*H) == [6075*p,0,2463*r]

s = 65267
assert prime(s) and s%4 == 3 and pell(s*(s-1),s*s) == (1,0)
v4 = crt(v,M0,9559,s*(s-1))
assert v4 == 6590114592245148165125737
assert reads(v4) == reads(v)
assert W(pell(EA+B*v4,s*s)[1])%(s*s) == 27111*s
for v0 in (v,v+bad*H,v4):
    assert (2*target(pell(EA+B*v0,4259**2)[1])+73)%4259**2 == 4259*4017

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
    f = (c*target(2*a*b)+d)%(p*p)
    assert f%p == 0 and f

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

# The nine identities have degree at most 16 after clearing denominators.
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

print("Three exact v=1 factors, coupled lift count, and frozen controls verified.")

assert 16*(q-1)==1854912
for p0 in (9661,115933,4493):
    assert pell(B*M0,p0*p0)==(1,0)
print("Independent literal M0 period checks passed.")
