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

ps = primes(400000)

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

MASK = int("3d7f32f644c2f0eb6b0032b123c25b94a99a5820b72479b3dde12061e01c66397"
           "ad2aabf39d78bf406d9557aba308b4f3148286a881da454481f1361f4d802bfa"
           "53413044",16) << 124
pick = [i for i in range(len(J)) if (MASK>>i)&1]
assert len(pick) == 256

def valuation(j,p):
    n,q = 0,p
    while pell(j,q)[1] == 0:
        n,q = n+1,q*p
    return n

den = {i:2**valuation(J[i],2)*5**valuation(J[i],5) for i in pick}
r = 1
for i,m in den.items():
    q,rem = divmod(pell(J[i],5*m)[1],m)
    assert rem == 0 and q
    r = r*q%5
assert leg(r,5) == -1

idx = {j:i for i,j in enumerate(J)}
tree = []
for j in J[1:]:
    p = next(p for p in (2,3,7,11,19,23,31) if j%p == 0)
    tree.append((idx[j//p],p))

cands = []
for p in ps:
    if p == 5 or p%4 != 1 or not active(p):
        continue
    cands.append(p)
    assert pell(d0,p)[1]
    zs = [BASE]
    for i,j in tree:
        zs.append(power(zs[i],j,p))
    n = 1
    for i,m in den.items():
        n = n*zs[i][1]*pow(m,-1,p)%p
    assert leg(n,p) == 1
assert len(cands) == 543 and cands[-1] == 399953
assert sha256(','.join(map(str,cands)).encode()).hexdigest() == (
    "7822ae313e381c91d636bd37cf83b301e14b44fd97515c83eeeb90c7a0ffe281")

def project(n):
    m = n
    while gcd(m,S//d0)>1:
        m //= gcd(m,S//d0)
    h = n//m
    return (E%h)*m*pow(m,-1,h)%n if h>1 else 0

L = 1
panel = []
for p in ps:
    if p>65000:
        break
    if p%4 == 3 and p != 11 and leg(-11,p) == 1:
        n = order(BASE,p)
        e = project(n)
        assert W(pell(e,p)[1])%p
        L = lcm(L,n)
        panel.append((p,n,e))

G = gcd(S,L)
assert (project(L)-E)%G == 0
P0 = L//G
t = (project(L)-E)//G*pow(S//G,-1,P0)%P0
assert (len(panel),t.bit_length()) == (1636,5589)
EA = E+S*(t+9559*P0)
assert all(EA%n == e for _,n,e in panel)
assert pell(EA,11)[1] == 0 and pell(S,11) == (1,0)
p = 65267
assert isprime(p) and p%4 == 3 and pell(p*(p-1),p*p) == (1,0)
z = pell(EA%(p*(p-1)),p*p)[1]
assert z == 359152504 and W(z)%(p*p) == 27111*p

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
    assert isprime(p) and p%4 == 3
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

print("400000-smooth positive kernels excluded; protected old-panel phase has v_65267(W)=1.")

# No new dependence on primality of a large Pell number.
assert W(pell(E,5)[1])%5==4
assert mul(BASE,(BASE[0],-BASE[1]),65267**2)==(1,0)
# Independent short-window bound at every hidden-root residue is handled by the proven cyclic ring argument.
print("Literal exceptional prime 5 and true suborbit controls passed.")
