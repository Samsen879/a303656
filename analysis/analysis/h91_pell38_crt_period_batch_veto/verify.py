from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from hashlib import sha256

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE = (39480499,2496966)

def W(z):
    return 100*z**4+36*z*z+5

def target(z):
    return 5*W(z)-25

def pm(a,b,m):
    x,y = a
    z,w = b
    return (x*z+250*y*w)%m,(x*w+y*z)%m

def pell(n,m):
    a,b = (1,0),BASE
    while n:
        if n&1:
            a = pm(a,b,m)
        b = pm(b,b,m)
        n //= 2
    return a

Z = [0]
u,z = 1,0
for _ in range(38):
    u,z = BASE[0]*u+250*BASE[1]*z,BASE[1]*u+BASE[0]*z
    Z.append(z)
    assert u*u-250*z*z == 1

w8,w38 = W(Z[8]),W(Z[38])
big,r = divmod(w38,113)
assert r == 0 and (w8.bit_length(),big.bit_length()) == (827,3968)

def corn(m):
    a,b = m,pow(2,(m-1)//4,m)
    assert (b*b+1)%m == 0
    while b*b > m:
        a,b = b,a%b
    y = isqrt(m-b*b)
    assert b*b+y*y == m
    return b,y

corn(w8)
a,b = corn(big)
x,y = 7*a-8*b,8*a+7*b
assert x*x+y*y == w38
assert (x-2*y)**2+(2*x+y)**2 == target(Z[38])+25
assert sha256(f"{x},{y}\n".encode()).hexdigest() == (
    "8f7608668e6a5115b4ab427d2b39d9e7fd1ced1ab3873afcc90c3b0d60c62c7d")
assert E%64 == S%64 == 0 and 38%64 != 0
assert (2*target(Z[38])+73)%4259**2 == 17499215

rows = [
    (1,11047,11048),(1,23131,23132),(3,11,12),(3,21767,21768),
    (4,137,138),(4,383,384),(5,3259,3260),(6,23,24),(6,4211,4212),
    (7,47,48),(7,181,182),(9,97,98),(9,15227,15226),(10,3067,3066),
    (13,1321,1320),(14,331,332),(15,10957,10956),(15,22543,22544),
    (16,199,198),(38,113,114),(8,w8,(w8+1)//5),(38,big,big-1),
]
assert all(W(Z[j])%m == 0 and pell(n,m) == (1,0) for j,m,n in rows)
ds = [m for _,m,_ in rows]
ns = [n for _,_,n in rows]
M = prod(ds)
assert all(gcd(m,M//m) == 1 for m in ds)

def batch(moduli,periods):
    q = prod(moduli)
    masks = [q//m*pow(q//m,-1,m) for m in moduli]
    ks = [n//gcd(S,n) for n in periods]

    def mul(a,b):
        x,y = a
        z,w = b
        return (x*z-49284*y*w)%q,(x*w+y*z-356*y*w)%q

    def sub(a,b):
        return tuple((x-y)%q for x,y in zip(a,b))

    def select(a,b,mask):
        return tuple((x+mask*(y-x))%q for x,y in zip(a,b))

    U,V = pell(2*E,q)
    a,b,c = (2,0),(0,1),(1,0)
    for i in range(max(ks).bit_length()-1,-1,-1):
        mask = sum(e for e,k in zip(masks,ks) if (k>>i)&1)%q
        aa = sub(mul(a,a),(2,0))
        ab = sub(mul(a,b),(0,1))
        bb = sub(mul(b,b),(2,0))
        a,b = select(aa,ab,mask),select(ab,bb,mask)
        c = pm(pm(c,c,q),(1+mask*(U-1),mask*V),q)

    a,b = sub(a,(2*c[0],0))
    return (a*a-356*a*b+49284*b*b)%q

response = batch(ds,ns)
assert M.bit_length() == 4990 and gcd(response,M) == 1
assert sha256(str(response).encode()).hexdigest() == (
    "6e63e54731ab7f4234b21c15501719040ec37f90646d57ae298ed0471bd77638")
group = batch(ds,[lcm(*ns)]*len(ns))
assert [m for m in ds if gcd(group,m)>1] == [23131,11,23]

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
    assert p%4 == 3 and all(p%x for x in range(2,isqrt(p)+1))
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
    assert (d//2**k%4 == 3 and k+2 <= 6) or any(
        val(d,p)%2 and val(d,p)<4 for p in small)
assert len(forms) == 47 and E%4 == S%4 == 0
assert BASE[0]%25 == 24 and BASE[1]%2 == 0
assert (2*target(pell(E,4259**2)[1])+73)%4259**2 == 4259*4017

# The nine coordinate identities have numerator degree at most 16.
for j in range(17):
    h = 1-250*j*j
    w,y = F(2*j,h),F(1+250*j*j,h)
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

print("Pell e=38: exact +25; 22 factor moduli excluded; grouped loss 23131,11,23.")
print("Frozen nine positives, 47 negatives and e73 replayed.")

for mod,period in zip(ds,ns):
    assert batch([mod],[period]) == response % mod
print("All 22 independent period computations match the CRT aggregate.")
