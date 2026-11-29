from itertools import permutations, product
from math import gcd, isqrt

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def cross(a, b):
    return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))

def eg(a, b):
    if not b:
        return abs(a), 1 if a >= 0 else -1, 0
    g, x, y = eg(b, a%b)
    return g, y, x-(a//b)*y

def gram(v):
    x, y, z = v
    g, a, b = eg(x,y)
    u, w = (y//g,-x//g,0), (-z*a,-z*b,g)
    assert cross(u,w) == tuple(-x for x in v)
    while True:
        if dot(w,w) < dot(u,u):
            u, w = w, u
        A = dot(u,u)
        j = (2*dot(u,w)+A)//(2*A)
        if not j:
            break
        w = tuple(b-j*a for a,b in zip(u,w))
    A, B, D = dot(u,u), dot(w,w), abs(dot(u,w))
    assert A*B-D*D == C and 0 <= 2*D <= A <= B
    return A,B,D

def check(M, v, w, m):
    assert all((dot(row,v)-x)%m == 0 for row,x in zip(M,w))
    cols = list(zip(*M))
    assert all((dot(a,b)-(i==j))%m == 0
               for i,a in enumerate(cols) for j,b in enumerate(cols))

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert rem == 0 and C%3 == 2
m = C-2370**2
a, x = m, pow(2,(m-1)//4,m)
assert (x*x+1)%m == 0
while x*x > m:
    a, x = x, a%x
v = x,isqrt(m-x*x),2370
points = [v]
for sign in (1,-1):
    n = (1,-1,sign)
    t, rem = divmod(dot(n,v),3)
    assert rem == 0
    w = tuple(a-2*t*b for a,b in zip(v,n))
    inv = pow(3,-1,C*C)
    M = [[inv*(3*(i==j)-2*n[i]*n[j]) for j in range(3)] for i in range(3)]
    check(M,v,w,C*C)
    points.append(w)
assert all(dot(w,w)==C and gcd(*w)==1 for w in points)
G = list(map(gram,points))
assert len({A for A,B,D in G}) == 3
assert [((A+B)**2-4*C)%3 for A,B,D in G] == [1,1,2]
A,B,D = G[0]
S = A+B+2*D

def templates(A,B,D):
    ib,jb = isqrt(B*(S-1)//C),isqrt(A*(S-1)//C)
    rows = []
    for i,j in product(range(-ib,ib+1),range(-jb,jb+1)):
        h = A*i*i+2*D*i*j+B*j*j
        if (i>0 or i==0 and j>0) and gcd(i,j)==1 and h<S:
            assert isqrt(h)**2 != h
            rows.append((i,j,h))
    count, allF, strict = 0,set(),set()
    for cs in product(*(range((2*S-1)//h+1) for _,_,h in rows)):
        t = sum(a*h for a,(_,_,h) in zip(cs,rows))
        if t >= 2*S:
            continue
        p = sum(a*i*i for a,(i,j,h) in zip(cs,rows))
        q = sum(a*i*j for a,(i,j,h) in zip(cs,rows))
        r = sum(a*j*j for a,(i,j,h) in zip(cs,rows))
        if p*r <= q*q:
            continue
        disc = t*t-4*C*(p*r-q*q)
        assert disc >= 0 and isqrt(disc)**2 != disc
        count += 1
        allF.add((p,q,r))
        if S*B>C*p and (S*B-C*p)*(S*A-C*r)>(C*q+S*D)**2:
            strict.add((p,q,r))
    return len(rows),count,len(allF),len(strict)

assert [templates(*g) for g in G] == [(3,31,31,10),(3,20,20,8),(4,37,34,9)]

def local(v,w,p,e):
    m = p**e
    for perm in permutations(range(3)):
        for sign in product((-1,1),repeat=3):
            h = tuple(v[i]-sign[i]*w[perm[i]] for i in range(3))
            if p == 2:
                if any(x%2 for x in h):
                    continue
                h = tuple(x//2 for x in h)
            d = dot(h,h)
            if d%p:
                inv = pow(d,-1,m)
                M = [None]*3
                for i,j in enumerate(perm):
                    M[j] = [sign[i]*((i==k)-2*h[i]*h[k]*inv) for k in range(3)]
                check(M,v,w,m)
                return
    raise AssertionError("no local map")

local((7,1,0),(5,3,4),2,10)
local((1,4,4),(2,2,5),3,6)
for w in points[1:]:
    for p in (2,3,5,7):
        local(v,w,p,5)
print("PASS", G, S, "reflected STOP through", 100*S//9)

def simple_gram(v0):
    x,y,z=v0
    g,a,b=eg(x,y)
    u,w=(y//g,-x//g,0),(-z*a,-z*b,g)
    assert cross(u,w)==tuple(-k for k in v0)
    return dot(u,u),dot(w,w),dot(u,w)

def candidates(v0,p,j):
    A,B,D=simple_gram(v0)
    M=p**j
    squares={t*t%M for t in range(M)}
    return [(a,b) for a in range(M) for b in range(M)
            if (a%p or b%p) and (A*a*a+2*D*a*b+B*b*b)%M in squares]
for v0,p,e in [((1,4,4),3,1),((1,1,5),3,3),((2,11,22),7,1)]:
    N=dot(v0,v0)
    assert N%(p**e)==0 and N%(p**(e+1))!=0
    assert candidates(v0,p,e) and not candidates(v0,p,e+1)
K=candidates((1,2,2),3,4)
assert K and all((simple_gram((1,2,2))[0]*a*a+2*simple_gram((1,2,2))[2]*a*b+simple_gram((1,2,2))[1]*b*b)%3==0 for a,b in K)
print("literal inert valuation thresholds replayed including even inert valuation 2 at C=9")

