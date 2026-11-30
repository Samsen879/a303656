from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, prod

H, D = 868, 30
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

def inert_factors(n):
    return {p for p in factors(n) if p>=7 and p%4==3}

def val(n,p):
    v = 0
    while n%p==0:
        n//=p
        v+=1
    return v

def legal(x,p,e):
    x %= p**e
    if not x:
        return True
    v = val(x,p)
    return (e-v==1 or (x>>v)%4==1) if p==2 else v%2==0

def hit(p,e,a):
    return frozenset(h for h in S if not legal(a-h,p,e))

def menu(p,oracle=False):
    L = max(val(y-x,p) for x,y in combinations(Z,2))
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

special = set().union(*(inert_factors(y-x) for x,y in combinations(Z,2)))
p0 = next(p for p in range(7,200,4) if p not in special
          and all(p%d for d in range(2,isqrt(p)+1)))
assert p0==199
P = (2,3,*sorted(special))
menus = {p:menu(p) for p in P}
assert all(T==menu(p,True) for p,T in menus.items())
assert len(P)==35 and sum(map(len,menus.values()))==1270

# Count cut on the projected head menus.
F0 = frozenset((2,4,8,14,26,34,52,86,126,128,134,248,626,634,
                652,730,734,854))
assert F0<=S
A,B = ({frozenset()}|{M&F0 for M in menus[p]} for p in (2,3))
R = {F0-a-b for a,b in product(A,B)}
Rmin = [T for T in R if not any(U<T for U in R)]
assert (len(R),len(Rmin))==(344,17)

def can_two(T):
    if len(T)<=2:
        return True
    G = {}
    for x,y in combinations(sorted(T),2):
        for p in inert_factors(y-x):
            G.setdefault((p,x%p),set()).update((x,y))
    for (p,_),A in G.items():
        if 2*len(A)<len(T):
            continue
        B = sorted(T-A)
        if len(B)<=1:
            return True
        if inert_factors(gcd(*(h-B[0] for h in B[1:])))-{p}:
            return True
    return False

assert all(not can_two(T) for T in Rmin)

# Exponents of 2, 3, 19, 23, 31 in the weights; scale D=30.
exps = {
    4:(0,0,-60,0,60), 8:(0,0,-60,60,0),
    28:(-7,18,-42,28,14), 32:(73,-42,-42,68,-26),
    86:(-22,-12,-132,88,44), 126:(29,-6,-6,4,2),
    128:(22,12,12,-28,16), 152:(29,-6,-6,4,2),
    244:(-8,12,12,-28,16), 248:(29,-6,54,-56,2),
    268:(22,12,72,-28,-44), 368:(-51,54,54,-36,-18),
    626:(-93,42,-18,-48,66), 628:(-7,18,-42,28,14),
    652:(22,12,12,-28,16), 706:(30,0,0,0,0),
    734:(35,30,150,-80,-70)}

def rat(v):
    return prod(F(p)**e for p,e in zip((2,3,19,23,31),v))

W = {h:rat(v) for h,v in exps.items()}
C = {2:rat((-81,54,-6,-36,42)),7:F(23,7)**60,11:F(19,11)**60}
G = rat((-22,-12,48,28,-16))
assert W.keys()<=S and all(w>=1 for w in W.values())
assert G>=1 and all(c>=1 for c in C.values())
assert G*max(W.values())<=p0**(2*D)
for p,T in menus.items():
    for A,q in T.items():
        assert prod(W.get(h,1) for h in A)*G**(p>=7)<=C.get(p,1)*q**D

Q = 2**59*3**24*7**30*11**30*19**24*23**4*31**2
assert prod(W.values())*G**3/prod(C.values())==Q**2

def check_mix(mix,d):
    use,covered = Counter(),Counter()
    for p,e,a,m in mix:
        assert p in P and 0<=a<p**e and legal(a-H,p,e)
        use[p]+=m
        for h in hit(p,e,a):
            covered[h]+=m
    assert max(use.values())<=d and min(covered[h] for h in S)>=d
    assert sum(m for p,m in use.items() if p>=7)==3*d
    return use,prod(p**(e*m) for p,e,a,m in mix)

# Each tuple is (prime, depth, residue, multiplicity).
mix = [(2,2,1,7),(2,4,14,3),(2,5,24,1),(2,7,100,4),
       (3,2,2,4),(3,2,5,1),(3,2,4,7),
       (7,2,11,7),(7,2,1,1),(7,2,35,4),(7,2,33,3),
       (11,2,24,4),(11,2,15,3),(11,2,17,3),(11,2,14,5),
       (19,2,6,1),(19,2,82,1),(19,2,33,9),(19,2,1,1),
       (23,2,31,2),(31,2,35,1)]
use,A = check_mix(mix,15)
assert A==Q and use=={2:15,3:12,7:15,11:15,19:12,23:2,31:1}

half = [(2,2,1,1),(2,7,100,1),(3,2,2,1),(3,2,4,1),
        (7,2,11,1),(7,2,35,1),(11,2,24,1),(11,2,18,1),
        (19,2,25,1),(19,2,33,1)]
use,A = check_mix(half,2)
assert use=={2:2,3:2,7:2,11:2,19:2}
base = (7*11*19)**2
assert A==2**9*3**4*base**2

M = 22191345792
old = 2**431*3**290*7**152*11**10
assert 213014018**15<Q<213014019**15
assert 940**1140*old**15<Q**76<941**1140*old**15
assert 104**15*Q<M**15<105**15*Q
assert M*M==2592*A  # M / sqrt(A) = 36 sqrt(2)

print("projected residuals / minima / two-reserve survivors",len(R),len(Rmin),0)
print("rounded optimum bracket",213014018,213014019)
print("improvement bracket / remaining gap",(940,941),(104,105))
print("fixed-color half-cover gap squared",2592)

