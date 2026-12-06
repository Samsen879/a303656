from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd, isqrt, prod
from subprocess import run
import sys

B, C = 3**92378, 3**22610
A, S = (B-C)//2, (B+C)//2
E = (20748,45220,13260,184756,15708,20020,12540)
F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)

def divisors(n):
    return sorted({q for d in range(1,isqrt(n)+1) if n%d == 0
                   for q in (d,n//d)})

@cache
def phi(g,n):
    z = 3**(g*n)-1
    for d in divisors(n)[:-1]:
        z,r = divmod(z,phi(g,d))
        assert r == 0
    return z

def odd(n):
    return n//(n & -n)

def val(n,q):
    e = 0
    while n%q == 0:
        n //= q
        e += 1
    return e

def refine(words):
    words = set(words)-{1}
    while True:
        v = sorted(words)
        hit = next(((x,y,gcd(x,y)) for i,x in enumerate(v) for y in v[:i]
                    if gcd(x,y)>1),None)
        if hit is None:
            return v
        x,y,g = hit
        words.difference_update((x,y))
        words.update({g,x//g,y//g}-{1})

a0 = 2*prod(odd(phi(19,d)) for d in
    (1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672))//7
d0 = 97*prod(odd(phi(1,d)) for d in (432,816,912,2448,5168,139536))
base = [phi(1,d) for d in divisors(69768)]
signed = [gcd(phi(1,d),3**(d//6)+1+sign*3**((d//6+1)//2))
          for d in divisors(69768) if d%12 == 6 for sign in (-1,1)]
minus = base + signed + [a0,A//C//a0]
la = [q for q in refine(minus) if any(z%q == 0 for z in signed)]
ra = refine([odd(phi(1,d)) for d in divisors(139536) if 69768%d]
            + [d0,S//C//d0])

def stock(P,z,atoms):
    assert P%z == 0
    menu = [(q,val(P,q)) for q in atoms]
    D = prod(q**e for q,e in menu)
    fixed = z//gcd(z,D)
    other = (P//z)//gcd(P//z,D)
    assert fixed*other*D == P and gcd(fixed*other,D) == 1
    return menu,fixed

def choice(menu,code):
    for q,j in menu:
        code,k = divmod(code,j+1)
        yield q,j,k
    assert code == 0

def seed(st,code):
    i,k = divmod(code,22611)
    menu,fixed = st
    return fixed*3**k*prod(q**j for q,e,j in choice(menu,i))

left = stock(A//C,a0,refine(la+[13]))
right = stock(S//C,d0,refine(ra+[577,769,1418632417,56227703611393,6529]))
atoms = refine(refine(minus+[2,13])+[a0,A//C//a0,*F[5:]])
active = [(q,val(A,q)) for q in atoms if gcd(q,6*prod(F[5:])) == 1]
active = active[:int(sys.argv[1])]
G = prod(q**e for q,e in active)
half = [sorted(active[j::2]) for j in range(2)]

for p in (*F,*I):
    assert all(p%d for d in range(2,isqrt(p)+1))
for j,p in enumerate(F,1):
    assert all((pow(3,e,p) == 1) == bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1))

def reads(u,j,p):
    rr = [(u*u-pow(3,e,p*p))%(p*p) for e in E]
    return all(r and (r%p == 0) == bool((i&j).bit_count()%2)
               for i,r in enumerate(rr,1))

def twice_mul(a,b,c,d):
    return 2*(a*c-b*d),2*(a*d+b*c)

def ceil(a,b):
    return -(-a//b)

def log_series(x):
    t = (x-1)/(x+1)
    y,s = t,Fraction(0)
    for k in range(34):
        s += 2*y/(2*k+1)
        y *= t*t
    return s,s+2*y/(69*(1-t*t))

L2,L3 = log_series(Fraction(2)),log_series(Fraction(3))
@cache
def logs(x):
    e = x.bit_length()-1
    k = max(0,e-34)
    n = x>>k
    l = log_series(Fraction(n,1<<(e-k)))[0]
    h = log_series(Fraction(n+int(k>0),1<<(e-k)))[1]
    l = 65536*(e*L2[0]+l)/L3[1]
    h = 65536*(e*L2[1]+h)/L3[0]
    return l.numerator//l.denominator,ceil(h.numerator,h.denominator)

def project(K,t,p):
    g,h = K*K%p,(A//K)**2%p
    roots = set()
    for sig in (-1,1):
        c = (2*sig-t)%p
        for w in range(1,p):
            if ((g*w-c)*w+h)%p == 0 and pow(w,(p-1)//2,p) == 1:
                roots.add(w)
    return sorted(roots)

def crt(X,m,Y,p):
    k = pow(m,-1,p)
    return [x+m*((y-x)*k%p) for x in X for y in Y],m*p

V = isqrt(2*B*B+25)
p = int(sys.argv[2])
old,ac,dc = {
    5301533:(53,333444417,32770686208),
    956353:(29,326389785,35424943221),
}[p]
seed_a,d = seed(left,ac),seed(right,dc)
K = seed_a//gcd(seed_a,G)
J,rem = divmod(A,K*G)
assert not rem and val(K,2) == 1 and val(A,2) == 4 and K%3
t,rem = divmod(S,d)
assert not rem and d%2 == t%2 == 1 and d%3 == t%3 == 0
T = d*d+t*t
W = 2*V-T
assert W >= 2*A
disc = isqrt(W*W-4*A*A)
lo,hi = isqrt(ceil(W-disc,2)-1)+1,isqrt((W+disc)//2)
low,high = logs(ceil(lo,K))[0],logs(hi//K)[1]
dy = [w for w in range(32) if (K*K*w+64+T)%128 == 54]
keys,m = crt(dy,32,project(K,T,p),p)
keys,m = crt(keys,m,project(K,T,old),old)
assert keys and gcd(G,m) == 1

lines = [f"{m} {low} {high} {len(keys)}",' '.join(map(str,keys))]
for side in half:
    lines.append(str(len(side)))
    for q,e in reversed(side):
        l,h = logs(q)
        lines.append(f"{e} {pow(q,2,m)} {pow(q,-2,m)} {l} {h}")
r = run(['./bucket'],input='\n'.join(lines)+'\n',text=True,
        capture_output=True,check=True)

@cache
def powers(q,k,mod):
    return pow(q,2*k,mod)

def residue(ks,mod):
    a2,s2 = pow(K,2,mod),pow(J,2,mod)
    for q,j,k in ks:
        a2 = a2*powers(q,k,mod)%mod
        s2 = s2*powers(q,j-k,mod)%mod
    return (a2+s2+T%mod)*pow(2,-1,mod)%mod

counts = [0]*7
profiles = Counter()
seen = set()
base_mod = prod(F)
for line in r.stdout.splitlines():
    codes = list(map(int,line.split()))
    ks = [qjk for h,c in zip(half,codes) for qjk in choice(h,c)]
    u_base = residue(ks,base_mod)
    base = [q for q in F if u_base%q in (1,q-1)]
    assert p in base and old in base
    counts[0] += 1
    counts[1] += len(base)>=3
    if len(base)<4:
        continue
    counts[2] += 1
    full = tuple(q for q in base if reads(residue(ks,q*q),F.index(q)+1,q))
    complete = p in full and old in full and len(full)>=4
    counts[3] += complete

    a = K*prod(q**k for q,j,k in ks)
    if not lo<=a<=hi:
        continue
    s,rem = divmod(A,a)
    assert not rem and (s-a)%2 == 0 and (t-d)%2 == 0
    x,y = (s-a)//2,(t-d)//2
    U = B+2*(x*x+y*y)
    assert 2*U == a*a+s*s+T and (U%64,U%3) == (27,2)
    if not B<U<=V:
        continue
    assert full == tuple(q for j,q in enumerate(F,1) if reads(U,j,q))
    counts[4] += complete
    if not all((U*U-pow(3,b,q))%q for q in I for b in E):
        continue
    if not complete:
        counts[5] += 1
        if p == 5301533 and codes == [6000998,12846925]:
            assert U%73**2 == 1678
            assert (U*U-pow(3,15708,73**2))%73**2 == 0
        print("lift failure",codes,U%2**32,tuple(base),full)
        continue

    counts[6] += 1
    profiles[full] += 1
    assert U%2**32 not in seen
    seen.add(U%2**32)
    for i,z in ((4,twice_mul(x,y,x+a,y+d)),
                (2,twice_mul(x+a,y,x,y+d))):
        assert sum(c*c for c in z) == U*U-3**E[i-1]
    print("witness",codes,U%2**32,full)

print("join",r.stderr.strip())
print("counts",counts)
print("profiles",sorted(profiles.items()))
