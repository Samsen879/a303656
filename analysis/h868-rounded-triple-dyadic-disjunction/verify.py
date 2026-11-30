from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, prod

H,D = 868,1131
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

T = {4,8,368}
def rank(A):
    return (len(A&T)+1)//2

bad = hit(2,2,1)
assert menus[2][bad]==4 and legal(1-H,2,2)
cliques = [{4,8,152,248},{4,28,52,244}]
for A in cliques:
    assert all(not inert_factors(abs(x-y)) for x,y in combinations(A,2))
ternary = [frozenset()]+[hit(3,2,a) for a in range(9) if legal(a-H,3,2)]
assert all(any(A<=S-bad-B for A in cliques) for B in ternary)
present = 4*81*(7*11*19)**2
assert present==693479556

# Each exponent pair describes a rational power product of 2 and 3.
exps = {
    2:(628,-82), 4:(2339,-662), 6:(556,302), 8:(2491,-970),
    10:(-68,614), 14:(-972,660), 26:(1859,-1118), 28:(17,412),
    32:(-437,320), 52:(1337,-596), 86:(1524,-588),
    126:(1456,26), 128:(1091,-38), 152:(-2814,2190),
    206:(-2372,1592), 626:(1604,-512), 628:(1456,26),
    634:(-518,752), 652:(900,-276), 706:(-55,796), 730:(-2742,1806)}

def mon(a,b):
    return F(2)**a*F(3)**b

W = {h:mon(*v) for h,v in exps.items()}
J = mon(-883,688)
G = mon(-1456,-26)*19**2262
C = {2:mon(-2899,2392),7:mon(-955,1072)*F(19,7)**2262,
     11:J*F(19,11)**2262}
assert W.keys()<=S and all(w>=1 for w in W.values())
assert G>=1 and J>=1 and all(c>=1 for c in C.values())
assert G*J*max(W.values())<=p0**(2*D)
for p,M in menus.items():
    for A,q in M.items():
        if p==2 and A==bad:
            continue
        assert prod(W.get(h,1) for h in A)*G**(p>=7)*J**rank(A)<=C.get(p,1)*q**D
Q = 2**3922*3**1200*(7*11*19)**1508
assert (prod(W.values())*G**3*J**2/prod(C.values()))**2==Q**3

# Each tuple is (prime, depth, residue, multiplicity).
def mix_check(mix,d,absent=False):
    use,coverage = Counter(),Counter()
    rank_mass = 0
    for p,e,a,k in mix:
        assert p in P and legal(a-H,p,e) and 0<=a<p**e
        A = hit(p,e,a)
        if absent:
            assert p!=2 or A!=bad
        use[p]+=k
        rank_mass+=k*rank(A)
        for h in A:
            coverage[h]+=k
    assert max(use.values())<=d and min(coverage[h] for h in S)>=d
    assert sum(k for p,k in use.items() if p>=7)==3*d
    return rank_mass,prod(p**(e*k) for p,e,a,k in mix)

half = [(2,2,1,1),(2,7,100,1),(3,2,2,1),(3,2,4,1),
        (7,2,11,1),(7,2,35,1),(11,2,24,1),(11,2,18,1),
        (19,2,25,1),(19,2,33,1)]
assert mix_check(half,2)[0]==3

mix = [(2,4,8,209),(2,4,14,149),(2,5,12,112),(2,6,56,58),(2,7,100,226),
       (3,2,2,243),(3,2,5,58),(3,2,4,299),
       (7,2,23,80),(7,2,25,114),(7,2,11,78),(7,2,13,138),
       (7,2,17,95),(7,2,35,171),(7,2,19,56),(7,2,33,22),
       (11,2,24,200),(11,2,15,108),(11,2,17,17),(11,2,19,20),
       (11,2,16,114),(11,2,106,107),(11,2,18,188),
       (19,2,23,228),(19,2,82,261),(19,2,29,93),
       (19,2,33,2),(19,2,12,116),(19,2,31,15),(19,2,134,39)]
assert mix_check(mix,754,absent=True)==(2*754,Q)

old = 2**59*3**24*7**30*11**30*19**24*23**4*31**2
assert 452551380**754<Q<452551381**754<present**754
assert 2**(15*754)*old**754<Q**15

winner = [(2,7,62),(3,4,58),(7,2,35),(11,2,9),(19,2,7)]
n = 8024723518
assert n==H+10017**2+89019**2
assert all(n%p**e==a and legal(a-H,p,e) for p,e,a in winner)
assert frozenset().union(*(hit(p,e,a) for p,e,a in winner))==S
M = prod(p**e for p,e,a in winner)
assert M==22191345792 and 49**754*Q<M**754<50**754*Q

print("count-cut minima / two-reserve survivors",len(Rmin),0)
print("half-cover triple rank",3,2)
print("absent optimum bracket / present lower",452551380,452551381,present)
print("gain exceeds two; remaining ratio in",(49,50))

