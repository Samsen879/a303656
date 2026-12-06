from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, prod

H, D = 868, 1250

def powers(b):
    x = 1
    while x < H:
        yield x
        x *= b

S = frozenset(x+y for x,y in product(powers(3),powers(5)) if x+y<H)
Z = sorted(S|{H})
assert H == 3**5+5**4 and len(S)==32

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

# Three useful reserves are necessary.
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

def rank(A):
    return (len(A&{4,8,368})+1)//2

# Present branch of the dyadic split.
bad = hit(2,2,1)
assert menus[2][bad]==4 and legal(1-H,2,2)
cliques = [{4,8,152,248},{4,28,52,244}]
for A in cliques:
    assert all(not inert_factors(abs(x-y)) for x,y in combinations(A,2))
ternary = [frozenset()]+[hit(3,2,a) for a in range(9) if legal(a-H,3,2)]
assert all(any(A<=S-bad-B for A in cliques) for B in ternary)
present = 4*81*(7*11*19)**2

# Pocket cut: eight head pairs.
X = [hit(2,7,a) for a in (62,100)]
Y = [hit(3,e,a) for e,a in ((4,58),(2,2),(2,4),(2,5))]
pocket = {(19,7),(23,3)}
forces = [
    [(26,86,126,634,854),(4,10,28,106),(4,26,86,634,854),(4,10,28,106)],
    [(26,32,128,706),(2,10,28,34),(26,32,128,706),(10,28,34,82)],
]
for i,A in enumerate(X):
    for j,B in enumerate(Y):
        F0 = set(forces[i][j])
        assert F0<=S-A-B
        pairs = {}
        for x,y in combinations(sorted(F0),2):
            for p in inert_factors(y-x):
                if (p,x%p) not in pocket:
                    pairs.setdefault((p,x%p),set()).update((x,y))
        if len(F0)==4:
            assert not pairs
        else:
            assert len(F0)==5 and all(len(A)==2 for A in pairs.values())
            assert all(p==q or A&B
                       for ((p,r),A),((q,t),B) in combinations(pairs.items(),2))

def sigma(p,A):
    if p==2:
        return int(A in X)
    if p==3:
        return int(A in Y)
    assert len({h%p for h in A})==1
    return -int((p,min(A)%p) in pocket)

# Rational weights are powers of 2 and 3.
exps = {
    2:(540,40),4:(3374,-1176),6:(1250,0),8:(2806,-1144),
    10:(1009,84),14:(-792,608),28:(314,264),32:(-297,228),
    52:(-763,712),86:(1177,-348),126:(2186,-264),128:(1179,4),
    152:(-1044,1256),206:(-169,256),248:(-566,384),626:(2197,-828),
    628:(2752,-648),634:(-181,644),652:(936,-264),706:(458,608),
    730:(-1188,912)}

def mon(a,b):
    return F(2)**a*F(3)**b

W = {h:mon(*v) for h,v in exps.items()}
J = mon(-1188,912)
G = mon(-2186,264)*19**2500
V = mon(2124,-1176)
C = {2:mon(-915,1460),7:mon(-478,872)*F(19,7)**2500,
     11:J*F(19,11)**2500}
assert W.keys()<=S and all(w>=1 for w in W.values())
assert min(G,J,V)>=1 and min(C.values())>=1
assert p0>23 and G*J*max(W.values())<=p0**(2*D)
for p,M in menus.items():
    for A,q in M.items():
        if p==2 and A==bad:
            continue
        lhs = prod(W.get(h,1) for h in A)*G**(p>=7)*J**rank(A)
        assert lhs<=C.get(p,1)*q**D*V**sigma(p,A)
Q = 2**6701*3**1876*(7*11*19)**2500
assert prod(W.values())*G**3*J**2/(V*prod(C.values()))==Q

# Fractional attaining cover. Divide the multiplicities by 1250.
mix = [(2,3,0,4),(2,4,8,280),(2,4,14,166),(2,5,12,185),
       (2,5,30,22),(2,6,36,95),(2,6,56,186),(2,7,100,312),
       (3,2,2,403),(3,2,5,66),(3,2,4,469),
       (7,2,9,133),(7,2,11,288),(7,2,48,199),
       (7,2,17,189),(7,2,35,255),(7,2,33,186),
       (11,2,24,393),(11,2,15,178),(11,2,17,60),
       (11,2,16,127),(11,2,18,492),
       (19,2,23,472),(19,2,82,377),(19,2,29,122),
       (19,2,31,276),(19,2,1,3)]
use,coverage = Counter(),Counter()
rank_mass = pocket_lhs = 0
for p,e,a,m in mix:
    assert p in P and 0<=a<p**e and legal(a-H,p,e)
    A = hit(p,e,a)
    assert A and (p!=2 or A!=bad)
    use[p] += m
    for h in A:
        coverage[h] += m
    rank_mass += m*rank(A)
    pocket_lhs += m*sigma(p,A)
assert use=={2:D,3:938,7:D,11:D,19:D}
assert min(coverage[h] for h in S)>=D
assert rank_mass==2*D and pocket_lhs==D
assert prod(p**(e*m) for p,e,a,m in mix)==Q

# Existing physical optimum is a positive control.
winner = [(2,7,62),(3,4,58),(7,2,35),(11,2,9),(19,2,7)]
n = 8024723518
assert n==H+10017**2+89019**2
assert all(n%p**e==a and legal(a-H,p,e) for p,e,a in winner)
assert frozenset().union(*(hit(p,e,a) for p,e,a in winner))==S
assert hit(*winner[0])!=bad
assert sum(sigma(p,hit(p,e,a)) for p,e,a in winner)==1
M = prod(p**e for p,e,a in winner)
assert M==22191345792
assert 452551381**D<457418612**D<Q<457418613**D<present**D
assert 48**D*Q<M**D<49**D*Q

print("count / pocket projection tests",len(Rmin),8)
print("fractional rank and pocket numerators",rank_mass,pocket_lhs,D)
print("absent optimum bracket / present lower",457418612,457418613,present)
print("integer lower / gap bracket",457418613,(48,49))

