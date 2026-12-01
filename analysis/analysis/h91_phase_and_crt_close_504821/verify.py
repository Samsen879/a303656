from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE = (39480499,2496966)

def target(z):
    return 500*z**4+180*z*z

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

def pf(n):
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
    for f in pf(n):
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
    return any(power(mul((a,-b),r,n0),n,n0)==(1,0)
               for r in roots for n0 in (p,))

d = gcd(E,S)
Js = sorted(2**a*3**b*prod(p**v for p,v in zip((7,11,19,23,31),vs))
            for a in range(7) for b in range(3)
            for vs in product((0,1),repeat=5))
assert len(Js) == 672 and Js[-1] == d == 600836544
assert pell(E,5)[1] == 3 and pell(S,5) == (1,0)

idx = {j:i for i,j in enumerate(Js)}
tree = []
for j in Js[1:]:
    p = next(p for p in (2,3,7,11,19,23,31) if j%p == 0)
    tree.append((idx[j//p],p))

def peel(j,i,pp):
    den = 1
    for p in pp:
        m = p
        while pell(j,m)[i] == 0:
            den *= p
            m *= p
    return den

def zrow(j):
    den = peel(j,1,(2,5))
    z,rem = divmod(pell(j,5*den)[1],den)
    assert not rem and z
    return den,int(leg(z,5) == -1)

def urow(j):
    den = peel(j,0,(2,3,5,11,23))
    u,rem = divmod(pell(j,3036*den)[0],den)
    assert not rem and gcd(u,3036) == 1
    return den,sum((leg(u,p)==-1)+(u%4==3) for p in (3,11,23))%2

def bits(seq):
    return sum(b<<i for i,b in enumerate(seq))

def bit(x):
    return x.bit_count()%2

def reduce(v,w,bas):
    while v and v.bit_length() in bas:
        a,b = bas[v.bit_length()]
        v,w = v^a,w^b
    return v,w

zrows = [zrow(j) for j in Js]
target_vector = bits(s for _,s in zrows)
bas,ker,qs = {},[],[]
for p in ps:
    if p == 5 or p%4 != 1 or not active(p):
        continue
    if p == 504821:
        assert len(qs) == 676 and len(bas) == 671
        assert reduce(target_vector,0,bas)[0]

    vals = [BASE]
    for i,k in tree:
        vals.append(power(vals[i],k,p))
    signs = [leg(z*pow(den,-1,p),p)
             for (_,z),(den,_) in zip(vals,zrows)]
    assert all(signs)
    v,w = reduce(bits(int(s==-1) for s in signs),1<<len(qs),bas)
    qs.append(p)
    if v:
        bas[v.bit_length()] = (v,w)
    else:
        ker.append(w)

assert (len(qs),len(bas),len(ker),qs[-1]) == (677,672,5,504821)
r,sol = reduce(target_vector,0,bas)
assert not r
masks = [sol]
for v in ker:
    masks += [m^v for m in masks]
assert (len(masks),min(m.bit_count() for m in masks),
        max(m.bit_count() for m in masks)) == (32,322,372)
assert sha256(','.join(map(str,qs)).encode()).hexdigest() == (
    "21f5f8f06a822dca04e9c16207f2883549b52697854791eb6f0843938739ab86")
assert sha256('\n'.join(format(m,'x') for m in masks).encode()).hexdigest() == (
    "5ec124ce572dfeb279c11d76e20fd6375c59be81aa13f6193c1b378b1b66c161")

assert E%128 == S%128 == 64
assert ((-E//64)*pow(S//64,-1,128))%128 == 111
pick = {6:[120384],7:[291456],8:[8448,17664],9:[3317248],
        10:[1024,7168],11:[206739456],12:[45056]}
for k,jj in pick.items():
    lhs,rhs = 0,0
    for j in jj:
        assert j%(1<<k) == 0 and (j>>k)%2 == 1
        assert (d//64)%(j>>k) == 0
        den,sign = urow(j)
        ls = [leg(pell(j,p)[0]*pow(den,-1,p),p) for p in qs]
        assert all(ls)
        lhs ^= bits(int(s==-1) for s in ls)
        rhs ^= sign
    assert all(bit(lhs&t) == 0 for t in ker) and bit(lhs&sol) != rhs

def addresses(p,n):
    step = pell(2*S,p)
    assert power(step,n,p) == (1,0)
    assert all(power(step,n//q,p) != (1,0) for q in pf(n))
    x,out = pell(2*E,p),[]
    for t in range(n):
        tau = 2*x[0]
        if (tau*tau+356*tau+49284)%p == 0:
            out.append(t)
        x = mul(x,step,p)
    return out

pairs = [
    ((249797,62449,[13369,44212]),(330313,165157,[2812,50014]),16),
    ((375533,93883,[68485,85129]),(386237,96559,[26854,80153]),8),
    ((17581,149,[115]),(316177,158089,[129706,148710]),4),
    ((167341,11953,[242,2198,9493,11449]),(191249,11953,[1456,10235]),2),
    ((443369,55421,[1976,42850]),(485021,80837,[5629,63907]),2),
]
live = masks
for (p,n,a0),(q,m,b0),count in pairs:
    assert addresses(p,n) == a0 and addresses(q,m) == b0
    g = gcd(n,m)
    assert {a%g for a in a0}.isdisjoint(b%g for b in b0)
    pbit,qbit = 1<<qs.index(p),1<<qs.index(q)
    nxt = [x for x in live if not (x&pbit and x&qbit)]
    assert len(live)-len(nxt) == count
    live = nxt
assert not live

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
    assert (E//2-r)%n == 0 and (S//2)%n == 0
    assert pell(n,p*p) == (1,0)
    a,b = pell(r,p*p)
    v = (c*target(2*a*b)+d)%(p*p)
    assert v%p == 0 and v

small = (3,7,11,19,23,31)
for p in small:
    assert pell(E//2,p*p) == pell(S//2,p*p) == (1,0)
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
assert (2*target(pell(E,4259**2)[1])+73)%4259**2 == 4259*4017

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

print("504821: U certificates and all-phase CRT closure verified; original protections replayed.")
