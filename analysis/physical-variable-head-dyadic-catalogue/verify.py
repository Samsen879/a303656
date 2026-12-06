from itertools import combinations, product
from math import isqrt, prod

H = 126

def powers(b):
    x = 1
    while x < H:
        yield x
        x *= b

labels = [x+y for x,y in product(powers(3),powers(5)) if x+y < H]
S = sorted(set(labels))
assert H == 1+5**3
assert (len(labels),len(S),labels.count(28)) == (15,14,2)
Z = S+[H]
FULL = (1 << len(S))-1

def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))

def factors(n):
    q = 2
    while q*q <= n:
        if n%q == 0:
            yield q
            while n%q == 0:
                n //= q
        q += 1
    if n>1:
        yield n

def val(n,p):
    assert n
    v = 0
    while n%p == 0:
        n //= p
        v += 1
    return v

def legal(x,p,e):
    x %= p**e
    if not x:
        return True
    v = val(x,p)
    if p == 2:
        return e-v == 1 or (x >> v)%4 == 1
    return v%2 == 0

def mask(p,e,a):
    return sum(1 << i for i,h in enumerate(S) if not legal(a-h,p,e))

def catalogue(p,literal=False):
    L = max(val(y-x,p) for x,y in combinations(Z,2))
    E = L+4 if p == 2 else 2*((L+1)//2)+2
    out = {}
    for e in range(1 if literal else 2,E+1,1 if literal or p == 2 else 2):
        q = p**e
        if literal:
            if q <= 5000:
                A = range(q)
            else:
                m = q//p
                A = [r+j*m for r in {h%m for h in S} for j in range(p)]
        elif p == 2:
            A = {(h+3*(q//4))%q for h in S}
        else:
            m = q//p
            digits = {h%m:set() for h in S}
            for h in Z:
                j,r = divmod(h%q,m)
                if r in digits:
                    digits[r].add(j)
            A = []
            for r,J in digits.items():
                A.extend(r+m*j for j in J)
                if len(J)<p:
                    A.append(r+m*next(j for j in range(len(J)+1) if j not in J))
        for a in A:
            if legal(a-H,p,e):
                B = mask(p,e,a)
                if B:
                    item = (q,(p,e,a))
                    out[B] = min(item,out.get(B,item))
    return L,E,out

special = {p for x,y in combinations(Z,2) for p in factors(y-x)
           if p>=7 and p%4 == 3}
ordinary = []
p = 7
while len(ordinary)<2:
    if p not in special and prime(p):
        ordinary.append(p)
    p += 4
assert (sorted(special),ordinary) == ([7,11,19,23,31,47,59],[43,67])
P = (2,3,*sorted(special|set(ordinary)))

menus = {}
for p in P:
    L,E,A = catalogue(p)
    assert A == catalogue(p,True)[2]
    menus[p] = A

for e in range(1,10):
    q = 2**e
    squares = {x*x%q for x in range(q)}
    norms = {(x+y)%q for x in squares for y in squares}
    assert norms == {x for x in range(q) if legal(x,2,e)}
assert catalogue(2)[:2] == (5,9)
assert legal(-6,2,3) and not legal(-10,2,3)
assert legal(-6,2,2) and legal(-10,2,2)
assert legal(130-2,2,8) and not legal(386-2,2,9)
deep = mask(2,9,386)
assert menus[2][deep] == (512,(2,9,386))
assert all(B&deep != deep for B,(q,row) in menus[2].items() if q<=256)

def optimize(fixed=()):
    fixed = {row[0]:row for row in fixed}
    T = {(0,0,0):(1,())}
    sizes = []
    for p in P:
        V = T.copy() if p not in fixed else {}
        if p in fixed:
            row = fixed[p]
            _,e,a = row
            assert legal(a-H,p,e)
            options = [(mask(*row),(p**e,row))]
        else:
            options = menus[p].items()
        flag = 1 if p==2 else 2 if p==3 else 0
        reserve = int(p>=7)
        for (A,flags,r),(m,R) in T.items():
            if r+reserve>2:
                continue
            for B,(q,row) in options:
                key = (A|B,flags|flag,r+reserve)
                item = (m*q,R+(row,))
                V[key] = min(item,V.get(key,item))
        T = V
        sizes.append(len(T))
    return T,sizes

def costs(T):
    return [min((T[FULL,k,r][0] for k in range(4) if (FULL,k,r) in T),
                default=None) for r in range(3)]

def check(n,x,y,R):
    assert n == H+x*x+y*y
    assert len({p for p,e,a in R}) == len(R)
    cover = 0
    for p,e,a in R:
        assert n%p**e == a and legal(a-H,p,e)
        cover |= mask(p,e,a)
    assert cover == FULL
    return prod(p**e for p,e,a in R)

T,sizes = optimize()
assert sizes == [37,336,1892,6863,7275,7566,7566,7566,7566,7566,7566]
assert all((FULL,k,r) not in T for k in range(3) for r in range(3))
assert costs(T) == [4608,17424,853776]

for r,(n,x,y) in enumerate([(3458,14,56),(4736,11,67),(74432,85,259)]):
    m,R = T[FULL,3,r]
    assert check(n,x,y,R) == m
    print("optimum",r,m,R,n)

for fixed,expected in (
    (((2,7,0),),[None,139392,6830208]),
    (((3,2,0),),[None,None,334680192]),
    (((2,7,0),(3,2,0)),[None,None,334680192]),
):
    actual = costs(optimize(fixed)[0])
    assert actual == expected
    print("fixed",fixed,actual)

R = ((2,7,0),(3,2,0),(7,4,371),(11,2,9))
assert check(659941632,1575,25641,R) == 334680192
print("states",sizes)
print("depth-nine mask",[h for i,h in enumerate(S) if deep>>i&1])

