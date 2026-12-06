from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, prod

H,D = 868,76
assert H == 3**5+5**4

def powers(b):
    x = 1
    while x < H:
        yield x
        x *= b

S = frozenset(x+y for x,y in product(powers(3),powers(5)) if x+y<H)
Z = sorted(S|{H})
assert len(S)==32

def factors(n):
    p = 2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:
                n//=p
        p+=1
    if n>1:
        yield n

def legal(x,p,e):
    x %= p**e
    if not x:
        return True
    v = 0
    while x%p==0:
        x//=p
        v+=1
    return (e-v==1 or x%4==1) if p==2 else v%2==0

def hit(p,e,a):
    return frozenset(h for h in S if not legal(a-h,p,e))

def menu(p,oracle=False):
    def val(x):
        v = 0
        while x%p==0:
            x//=p
            v+=1
        return v
    L = max(val(y-x) for x,y in combinations(Z,2))
    E = L+4 if p==2 else 2*((L+1)//2)+2
    T = {}
    for e in range(1 if oracle else 2,E+1,1 if oracle or p==2 else 2):
        q = p**e
        if oracle and q<=10000:
            A = range(q)
        elif p==2:
            A = {(h+3*(q//4))%q for h in S}
        else:
            m = q//p
            digits = {h%m:set() for h in S}
            for z in Z:
                j,r = divmod(z%q,m)
                if r in digits:
                    digits[r].add(j)
            A = []
            for r,J in digits.items():
                A.extend(r+j*m for j in (range(p) if oracle else J))
                if not oracle and len(J)<p:
                    j = next(j for j in range(len(J)+1) if j not in J)
                    A.append(r+j*m)
        for a in A:
            if legal(a-H,p,e):
                B = hit(p,e,a)
                if B:
                    T[B] = min(q,T.get(B,q))
    return T

special = {p for x,y in combinations(Z,2) for p in factors(y-x)
           if p>=7 and p%4==3}
p0 = next(p for p in range(7,200,4) if p not in special
          and all(p%d for d in range(2,isqrt(p)+1)))
assert p0==199
P = (2,3,*sorted(special))
assert len(P)==35

# Exponents of 2, 3, 7, 11. Unlisted weights and credits are 1.
exponents = {
    2:(29,-154,152,-42), 4:(76,0,0,0), 6:(0,-152,152,0),
    8:(127,290,0,-142), 14:(98,-164,0,52), 26:(-167,-130,152,6),
    28:(291,90,0,-86), 32:(-69,10,152,-94), 52:(-32,-24,152,-48),
    86:(-32,128,0,-48), 126:(-389,74,152,34), 128:(0,-152,0,152),
    152:(76,0,0,0), 248:(152,0,0,0), 268:(-292,-504,152,208),
    368:(-7,-162,0,94), 626:(-120,24,0,48), 628:(91,130,0,-6),
    634:(0,152,0,0), 652:(-76,152,0,0), 706:(0,152,0,0)}

def value(v):
    return prod(F(p)**e for p,e in zip((2,3,7,11),v))

W = {h:value(v) for h,v in exponents.items()}
C = {2:value((-733,-70,608,50)),3:value((58,-460,304,68))}
assert W.keys()<=S and all(w>=1 for w in W.values())
assert all(c>=1 for c in C.values())
assert max(W.values())<=p0**(2*D)

nmenus = 0
for p in P:
    T = menu(p)
    assert T==menu(p,True)
    nmenus += len(T)
    for A,q in T.items():
        assert prod(W.get(h,1) for h in A)<=C.get(p,1)*q**D
assert nmenus==1270
Q = 2**431*3**290*7**152*11**10
assert prod(W.values())/prod(C.values())==Q

# (prime, depth, residue, multiplicity); divide multiplicity by D.
mix = [(2,2,1,20),(2,6,36,8),(2,6,54,6),(2,6,56,1),
       (2,7,94,6),(2,7,100,14),(2,7,120,7),(2,8,184,7),(2,8,76,7),
       (3,2,5,10),(3,2,8,10),(3,2,4,7),(3,4,58,12),
       (3,4,32,15),(3,4,20,2),(3,6,220,20),
       (7,2,11,30),(7,2,48,7),(7,2,13,8),(7,2,17,8),
       (7,2,35,15),(7,2,33,8),(11,2,106,5)]

prime_mass, coverage = Counter(), Counter()
for p,e,a,m in mix:
    assert p in P and 0<=a<p**e and legal(a-H,p,e)
    prime_mass[p]+=m
    for h in hit(p,e,a):
        coverage[h]+=m
assert min(coverage[h] for h in S)>=D
assert prime_mass=={2:76,3:76,7:76,11:5}
reserve = sum(m for p,m in prime_mass.items() if p>=7)
assert reserve==81<=3*D
assert prod(p**(e*m) for p,e,a,m in mix)==Q

M = 22191345792
assert 226450**D<Q<226451**D
assert 97996**D*Q<M**D<97997**D*Q
print("exact menus / primes",nmenus,len(P))
print("reserve mass",reserve,D)
print("fractional bracket / gap bracket",(226450,226451),(97996,97997))

