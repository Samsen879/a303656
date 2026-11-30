from collections import Counter
from math import isqrt, prod

C = (20748,45220,13260,184756,15708,20020,12540)
P = (73,1181,29,5501,53,956353,5301533)
T = 2*prod(p*p for p in P)
k = 8732953510580026147810689787569370037240378698023
for p in range(3,101400,4):
    if any(p%d==0 for d in range(3,isqrt(p)+1,2)):
        continue
    a = [pow(3,c//2,p) for c in C]
    roots = {x for v in a for x in (v,-v%p)}
    s = next(s for s in range(15) if (a[3]+2*s*s)%p not in roots)
    k += T*((s-k)*pow(T,-1,p)%p)
    T *= p
assert (T.bit_length(),k.bit_length(),k>>(73200-64),k%2**64) == (
    73201,73200,11018518487015651349,17396238690116892453)
b = 3**46189
K = isqrt((isqrt(2*b**4+25)-b*b)//2)
assert 0<k<T and (K-k)//T==88
A = [3**c for j,c in enumerate(C,1) if j!=4]

def cbrt(n):
    r = 1<<((n.bit_length()+2)//3)
    while True:
        z = (2*r+n//(r*r))//3
        if z>=r:
            assert r**3<=n<(r+1)**3
            return r
        r = z

def directions():
    # Negative convergents of 1/sqrt(8), suitable at x0=U//3.
    p0,q0,p,q = 0,1,1,0
    i = 0
    while True:
        a = 0 if i==0 else 2 if i==1 else 1 if i%2==0 else 4
        p0,p,q0,q = p,a*p+p0,q,a*q+q0
        yield -p,q
        i += 1

def slab(U, A, x0, Q, p, q, stats):
    V = Q//2
    assert 0<=4*x0<=3*U and 20*V<=U
    assert 5*Q*max(A)<=U and 100*max(A)<=U*U
    assert U%16==11 and all(a%16==1 for a in A)
    assert 1<=q<=Q
    N = U*U-x0*x0
    L = 4*Q
    v = q*x0*L
    # Certify |q*(-x0/sqrt(N))-p| <= 5/(4Q).
    assert max(0,-p*L-5)**2*N<=v*v<=(-p*L+5)**2*N

    W = q*q*N
    z = isqrt(W)-p*x0
    h = z-(z-2*(q-p))%4
    lines = []
    for ell in (h,h+4):
        y = 2*(ell+p*x0)
        if y+3>=0 and max(0,y-3)**2<=4*W<=(y+3)**2:
            lines.append(ell)
    assert len(lines)<=1
    if not lines:
        stats["no line"] += 1
        return set()

    stats["one line"] += 1
    ell = lines[0]
    m = p*p+q*q
    hits = set()
    for j,a in enumerate(A):
        B = m*(U*U-a)-ell*ell
        if B<0:
            stats["negative"] += 1
            continue
        s = isqrt(B)
        if s*s!=B:
            stats["nonsquare"] += 1
            continue
        for n in (-p*ell-q*s,-p*ell+q*s):
            if n%m:
                continue
            x = n//m
            y,r = divmod(p*x+ell,q)
            if r==0 and x>=0 and y>=0 and abs(x-x0)<=V:
                assert x*x+y*y==U*U-a
                hits.add((j,x,y))
    return hits

it = directions()
nxt = next(it)
stats = Counter()
for t in range(89):
    z = k+t*T
    U = b*b+2*z*z
    Q = cbrt(U)
    while nxt[1]<=Q:
        pair,nxt = nxt,next(it)
    assert not slab(U,A,U//3,Q,*pair,stats)

assert stats == {
    "no line":24, "one line":65, "negative":192, "nonsquare":198
}
assert slab(9611,[81],6798,cbrt(9611),-1,1,Counter()) == {
    (0,6798,6794), (0,6794,6798)
}
print("PASS", dict(stats))
