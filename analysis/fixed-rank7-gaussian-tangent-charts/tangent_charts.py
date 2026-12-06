from hashlib import sha256
from itertools import product
from math import gcd, isqrt

def norm(a):
    return a[0]*a[0]+a[1]*a[1]

def mul(a,b):
    x,y = a
    u,v = b
    return x*u-y*v,x*v+y*u

def sub(a,b):
    return a[0]-b[0],a[1]-b[1]

def divexact(a,b):
    x,y = mul(a,(b[0],-b[1]))
    n = norm(b)
    assert x%n == y%n == 0
    return x//n,y//n

def divides(b,a):
    x,y = mul(a,(b[0],-b[1]))
    n = norm(b)
    return x%n == y%n == 0

def convergents(A,B):
    pp,p,qq,q = 0,1,1,0
    while B:
        n,r = divmod(A,B)
        A,B = B,r
        pp,p,qq,q = p,pp+n*p,q,qq+n*q
        yield p,q

def interval(C,W,m,R,p,q):
    x,y = W
    assert y>0 and m>0 and R>=0 and q>0 and gcd(p,q)==1
    E = m*m*C-norm(W)
    e = p*y-q*x
    S = 2*y*(p*x+q*y)+q*E
    error = 2*abs(e)*m*R
    den = 2*m*y
    lo = -((q*(m*R)**2+error-S)//den)
    return lo,(S+error)//den

residues = [(m,{j*j%m for j in range(m)}) for m in (64,63,65,11,17)]

def certify(C,W,m,R,w0=(0,0),d=(1,0)):
    # The optional Gaussian coset is w0+d Z[i].
    x,y = W
    A,B = d
    best = None
    for p,q in convergents(x,y):
        lo,hi = interval(C,W,m,R,p,q)
        h = gcd(p*A+q*B,q*A-p*B)
        offset = p*w0[0]+q*w0[1]
        start = lo+(offset-lo)%h
        count = max(0,(hi-start)//h+1)
        cand = (count,p*p+q*q,p,q,start,h)
        if best is None or cand<best:
            best = cand
    count,Q,p,q,start,h = best
    out = set()
    roots = 0
    circle = C*Q
    for k in range(start,start+count*h,h):
        D = circle-k*k
        if D<0 or any(D%m0 not in S for m0,S in residues):
            continue
        z = isqrt(D)
        if z*z != D:
            continue
        roots += 1
        for ell in {z,-z}:
            a,b = p*k-q*ell,q*k+p*ell
            if a%Q or b%Q:
                continue
            u,v = a//Q,b//Q
            assert u*u+v*v == C
            if norm((m*u-x,m*v-y)) <= (m*R)**2 and divides(d,sub((u,v),w0)):
                out.add((u,v))
    return out,count,roots

def brute(C,W,m,R,w0=(0,0),d=(1,0)):
    r = isqrt(C)
    return {(x,y) for x in range(-r,r+1) for y in range(-r,r+1)
            if x*x+y*y==C
            and norm((m*x-W[0],m*y-W[1]))<=(m*R)**2
            and divides(d,sub((x,y),w0))}

for C in (9,33,49,65):
    for W,m,R in [((2,3),1,6),((-6,13),5,5),((0,7),1,0)]:
        for w0,d in [((0,0),(1,0)),((2,3),(3,1)),((2,3),(1,1))]:
            assert certify(C,W,m,R,w0,d)[0] == brute(C,W,m,R,w0,d)

assert not certify(49,(2,3),1,11,(2,3),(6,0))[0]
assert certify(49,(2,3),1,11,(2,3),(1,0))[0] == {
    (7,0),(-7,0),(0,7),(0,-7)}
assert norm((-3,35-39)) == 5**2
assert certify(49,(3,39),5,1)[0] == {(0,7)}

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r == 0 and C.bit_length() == 832
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
s = 2370
m0 = C-s*s
a,b = m0,pow(2,(m0-1)//4,m0)
assert (b*b+1)%m0 == 0
while b*b>m0:
    a,b = b,a%b
x,y = b,isqrt(m0-b*b)
w = (x,y)
assert norm(w)+s*s == C

R = 1<<150
W = (3*x-4*y,4*x+3*y)
summary = []
for V,m in ((w,1),(W,5)):
    assert norm(V) == m*m*m0
    ans,lines,roots = certify(C,V,m,R)
    assert not ans
    summary.append((lines,roots))
assert summary == [(219477,0),(156939,0)]

centers = [(u*a,v*b,m) for (X,Y),m in ((w,1),(W,5))
           for a,b in ((X,Y),(Y,X)) for u,v in product((-1,1),repeat=2)]
assert len(centers) == 16
for j,(a,b,m) in enumerate(centers):
    for c,d,n in centers[:j]:
        assert norm((n*a-m*c,n*b-m*d)) > (2*R*m*n)**2

betas = set()
for exps in product(range(3),range(2),range(2),range(2),range(2)):
    beta = (1,0)
    for g,k in zip(((1,1),(3,0),(2,1),(2,-1),(79,0)),exps):
        for _ in range(k):
            beta = mul(beta,g)
    beta = min(mul(beta,u) for u in ((1,0),(0,1),(-1,0),(0,-1)))
    betas.add(beta)
assert len(betas)==48 and all(norm(divexact((s,0),b))<=s*s for b in betas)
print("projection lines and square discriminants:",summary)
print("16 disjoint disks; 48 normalized b charts; C UNKNOWN")
