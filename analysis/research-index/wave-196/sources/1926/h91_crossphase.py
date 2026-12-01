from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE = (39480499, 2496966)

def W(z):
    return 100*z**4 + 36*z*z + 5

def target(z):
    return 5*W(z)-25

def mul(a, b, m=None):
    x, y = a
    z, w = b
    u, v = x*z+250*y*w, x*w+y*z
    return (u, v) if m is None else (u%m, v%m)

def pell(n, m=None):
    a, b = (1, 0), BASE
    while n:
        if n & 1:
            a = mul(a, b, m)
        b = mul(b, b, m)
        n //= 2
    return a

def jac(a, m):
    assert m > 0 and m % 2
    a %= m
    sign = 1
    while a:
        v = (a & -a).bit_length()-1
        a >>= v
        if v % 2 and m % 8 in (3, 5):
            sign = -sign
        if a % 4 == m % 4 == 3:
            sign = -sign
        a, m = m % a, a
    return sign if m == 1 else 0

assert BASE[0]**2 - 250*BASE[1]**2 == 1
assert E % 128 == S % 128 == 64
M = 15180
x = pell(64, M)[0]
assert x == 14041 and (2*x*x-1) % M == x
assert jac(x, 5) == 1 and prod(jac(x, p) for p in (3,11,23)) == -1

def depth(h):
    x = pell(64, h)[0]
    seen = set()
    while x not in seen:
        v = jac(x, h)
        if v <= 0:
            return 6+len(seen) if v == -1 else None
        seen.add(x)
        x = (2*x*x-1) % h
    return None

assert [depth(h) for h in (1,41,53,89)] == [None,None,7,9]
qset = (7,19,23,31)
tt = (18000,112829,681803)
for i, t in enumerate(tt):
    n = E + S*t
    assert n % (128 << i) == 64 << i
    assert all((n//q)%q == 0 for q in qset)
    D = pell(64 << i)[0]
    signs = [jac(W(pell(E+S*u,D)[1]),D) for u in tt[i:]]
    assert signs == [-1]+[1]*(2-i)
    print("depth", 6+i, signs)

spec = {
 7: [(7,1),(14,-1),(56,-1)],
 19: [(19,-1),(19,1),(38,-1),(57,-1),(57,1),(76,-1),(114,-1),
      (133,-1),(152,-1)],
 23: [(23,-1),(23,1),(46,-1),(69,-1),(69,1),(92,-1),(138,-1),
      (161,-1),(161,1),(184,-1),(207,-1)],
 31: [(31,-1),(31,1),(62,-1),(93,-1),(93,1),(124,-1),(186,-1),
      (217,-1),(217,1),(248,-1),(279,-1),(279,1),(341,-1),
      (341,1),(372,-1)]
}
def bits(seq):
    return sum((s == -1) << i for i, s in enumerate(seq))

stream = []
for q in qset:
    assert E%q == S%q == 0 and (S//q)%q
    rows = []
    for m, sign in spec[q]:
        assert gcd(E,S)%m == 0 and m%q == 0
        x = pell(m)[0]
        a, b = 0, 1
        for _ in range(q//2):
            a, b = b, 2*x*b-a
        D = b+sign*a
        assert D > 0 and D%2 and D%5
        assert pell(q*m,D) in ((1,0),(D-1,0))
        step, y = pell(m,D), (1,0)
        values = []
        for _ in range(q//2+1):
            values.append(jac(W(y[1]),D))
            y = mul(y,step,D)
        assert 0 not in values
        inv = pow(m//q,-1,q)
        row = [values[min(c*inv%q,-c*inv%q)] for c in range(q//2+1)]
        rows.append(row)
        stream.append(bits(row).to_bytes(2,"little"))
    assert len(set(zip(*rows))) == q//2+1

digest = sha256(b"".join(stream)).hexdigest()
assert digest == "5354ec4694f1758659221c4685c13aec201fc864f53310be42b870a5b527d563"
assert prod(q//2+1 for q in qset) == 7680 and prod(qset) == 94829
bound = F(1,3)*prod(F(2*q-1,q*q) for q in qset)
assert bound == F(440115,8992539241)
print(digest, bound)

negative = [
 (1,32,2467,144,3041811),(1,34,563,2,158203),(1,36,443,106,97903),
 (1,37,2143,160,4594592),(1,40,463,16,214832),(1,41,283,2,13301),
 (2,1,487,216,237656),(2,5,307,72,46971),(2,9,163,18,13203),
 (2,13,331,96,109892),(2,17,479,102,114481),(2,25,151,6,2265),
 (2,29,643,12,206403),(2,37,227,23,25651),(2,41,467,74,108811),
 (2,45,787,33,309291),(2,49,1051,276,1105652),(2,53,751,6,56325),
 (2,61,431,8,18533),(2,65,359,36,64261),(2,73,4259,40,1209556),
 (2,81,347,20,60031),(2,85,211,28,44732),(2,89,587,35,171991)]
for c,d,p,r,n in negative:
    assert p%4 == 3 and all(p%i for i in range(2,isqrt(p)+1))
    assert (E//2-r)%n == (S//2)%n == 0 and pell(n,p*p)==(1,0)
    a,b = pell(r,p*p)
    v = (c*target(2*a*b)+d)%(p*p)
    assert v and v%p == 0
assert (2*target(pell(E,4259**2)[1])+73)%4259**2 == 4259*4017

small = (3,7,11,19,23,31)
for p in small:
    assert pell(E//2,p*p) == pell(S//2,p*p) == (1,0)
forms = {(1,d) for d in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms |= {(2,d) for d in range(-31,90,4)}
assert len(forms) == 47 and E%4 == S%4 == 0
assert BASE[0]%25 == 24 and BASE[1]%2 == 0
assert pell(E,4)[1] == 0 and pell(S,4)[1] == 0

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

for i in range(17):
    h = 1-250*i*i
    w,y = F(2*i,h), F(1+250*i*i,h)
    z = 2*y*w
    u,v = -60*w*w+(9+16*y)/25, 80*w*w+(-12+12*y)/25
    c,d = 200*w*w+2, -100*w*w+3
    points = {
        0:(20*z*z-6*z,10*z*z+12*z),
        5:(20*z*z-4*z+2,10*z*z+8*z+1),
        17:(20*z*z+4,10*z*z+1), 18:(20*z*z+3,10*z*z+3),
        26:(20*z*z+5,10*z*z-1), 29:(20*z*z+2,10*z*z+5),
        1:(20000*w**4+280*w*w,10000*w**4-360*w*w-1),
        16:(1400*w**3*y-40*w*w-4,200*w**3*y+20*w*y+280*w*w),
        13:(u*c-v*d,u*d+v*c)}
    assert all(a*a+b*b==target(z)+j for j,(a,b) in points.items())
print("protected 9/47/e73 checked")
