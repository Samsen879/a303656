from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, prod

H = 126

def powers(b):
    x = 1
    while x < H:
        yield x
        x *= b

S = frozenset(a+b for a,b in product(powers(3),powers(5)) if a+b < H)
Z = sorted(S|{H})
assert H == 1+5**3 and len(S)==14

def factors(n):
    d = 2
    while d*d <= n:
        if n%d==0:
            yield d
            while n%d==0:
                n//=d
        d+=1
    if n>1:
        yield n

def val(n,p):
    assert n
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
        if oracle and q<=5000:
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
    return E,T

special = {p for x,y in combinations(Z,2) for p in factors(y-x)
           if p>=7 and p%4==3}
assert special=={7,11,19,23,31,47,59}
P = (2,3,*sorted(special))
rows = {p:menu(p)[1] for p in P}
assert all(rows[p]==menu(p,True)[1] for p in P)
assert menu(2)[0]==9 and menu(3)[0]==6

def dual(W,C):
    assert W.keys()<=S and all(w>=1 for w in W.values())
    assert all(c>=1 for c in C.values())
    assert max(W.values())<=49  # All outside primes pass directly.
    for p,T in rows.items():
        for A,q in T.items():
            assert prod(W.get(h,1) for h in A)<=q*C.get(p,1)
    return F(prod(W.values()),prod(C.values()))

W = {2:4,4:9,6:F(49,2),8:F(9,8),14:F(131072,3969),
     26:F(32,9),28:F(2048,441),34:2,82:2,106:F(64,9)}
C = {2:F(2048,9),3:F(524288,35721)}
assert dual(W,C)==4608

U = {2:F(4,3),4:2,6:F(32,9),14:F(27,4),
     26:F(4,3),28:2,34:2,106:F(9,4)}
assert dual(U,{})==768
mix = [(2,2,3,1),(2,4,0,1),(2,4,8,1),(2,5,2,2),
       (2,6,62,2),(3,2,2,2)]
assert all(legal(a-H,p,e) for p,e,a,k in mix)
assert min(sum(k for p,e,a,k in mix if h in hit(p,e,a)) for h in S)>=4
assert prod(p**(e*k) for p,e,a,k in mix)==768**4

assert all(43%d for d in range(2,isqrt(43)+1)) and 43 not in special
assert all(legal(h+43-H,43,2) and h in hit(43,2,h+43) for h in S)
assert max(min(q for T in rows.values() for A,q in T.items() if h in A)
           for h in S)==9

n,x,y = 3458,14,56
winner = [(2,9,386),(3,2,2)]
assert n==H+x*x+y*y
assert prod(p**e for p,e,a in winner)==4608
assert all(n%p**e==a and legal(a-H,p,e) for p,e,a in winner)
assert frozenset().union(*(hit(p,e,a) for p,e,a in winner))==S
print("disjoint / unit head credits / exact",9,768,4608)
print("witness / coordinates",n,x,y)

