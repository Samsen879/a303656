from functools import cache
from itertools import product
from math import gcd, isqrt

def factor(n):
    out = []
    p = 2
    while p*p <= n:
        e = 0
        while n%p == 0:
            n //= p
            e += 1
        if e:
            out.append((p,e))
        p += 1
    if n > 1:
        out.append((n,1))
    return out

@cache
def roots(d,p,e):
    # The modulus is p**(2*e).  d is squarefree.
    if d%p == 0:
        return []
    a = [r for r in range(p) if (r*r-d)%p == 0]
    m = p
    for _ in range(1,2*e):
        if p == 2:
            a = [r+j*m for r in a for j in (0,1)
                 if ((r+j*m)**2-d)%(2*m) == 0]
        else:
            a = [r+m*((d-r*r)//m*pow(2*r,-1,p)%p) for r in a]
        m *= p
    return a

def rootsets(d,delta):
    f = factor(delta)
    for es in product(*(range(e+1) for p,e in f)):
        h,m,rr = 1,1,[0]
        for (p,_),e in zip(f,es):
            if e:
                Q = p**(2*e)
                h *= p**e
                inv = pow(m,-1,Q)
                rr = [r+m*((t-r)*inv%Q) for r in rr for t in roots(d,p,e)]
                m *= Q
        assert m == h*h
        if rr:
            yield h,rr

def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]

def gauss(a,b):
    if dot(a,a) > dot(b,b):
        a,b = b,a
    while True:
        n = dot(a,a)
        k = (2*dot(a,b)+n)//(2*n)
        b = (b[0]-k*a[0],b[1]-k*a[1])
        if dot(b,b) >= n:
            return a,b
        a,b = b,a

def seeds(d,delta,xmax):
    out = set()
    grids = boxes = tests = 0
    for h,rr in rootsets(d,delta):
        g,L,m = delta//h,xmax//(delta//h),h*h
        B = ((2*L+2*h-1)//h).bit_length()
        S = 1 << (2*B+10)
        R = isqrt(d*S*S)
        scale = S << B
        rad = (3*h*scale)**2
        for r in rr:
            grids += 1
            for j in range(-B,B):
                boxes += 1
                U,V = 1<<(B-j),1<<(B+j)
                a,b = gauss((U*S*m,V*S*m),
                            (U*(S*r+R),V*(S*r-R)))
                assert dot(a,a) >= (h*scale)**2
                for k in range(-5,6):
                    for l in range(-4,5):
                        tests += 1
                        t = (k*a[0]+l*b[0],k*a[1]+l*b[1])
                        if dot(t,t) > rad:
                            continue
                        assert t[0]%U == t[1]%V == 0
                        X,Y = t[0]//U,t[1]//V
                        assert (X+Y)%(2*S) == (X-Y)%(2*R) == 0
                        x,y = (X+Y)//(2*S),(X-Y)//(2*R)
                        if abs(x)<=L and y>0 and x*x-d*y*y==-m and gcd(x,y)==1:
                            out.add((g*x,g*y))
    return sorted(out),grids,boxes,tests

direct = []
for x in range(-31,32):
    y = isqrt((x*x+144)//5)
    if x*x-5*y*y == -144:
        direct.append((x,y))
assert seeds(5,12,31)[0] == direct

def mul(a,b,d,q):
    x,y = a
    u,v = b
    return (x*u+d*y*v)%q,(x*v+y*u)%q

def power(a,n,d,q):
    b = (1,0)
    while n:
        if n&1:
            b = mul(b,a,d,q)
        a = mul(a,a,d,q)
        n //= 2
    return b

J,d,C,delta = 78013467072450,661,2725,11244
assert 202501*d-C*C == delta*delta
eps = (16421658242965910275055840472270471049,
       638728478116949861246791167518480580)
p,r = eps
assert p*p-d*r*r == 1
lim = delta*(isqrt(2*p)+1)//2+1
rows,grids,boxes,tests = seeds(d,delta,lim)
assert (lim,len(rows),grids,boxes,tests) == (
    32219169671891525708815,10,9,1134,112266)

# theta/delta < 3*d*5**J and eps > 2**(p.bit_length()-1).
cap = 1+(3*J+(3*d).bit_length())//(p.bit_length()-1)
assert cap == 1902767489573
P1 = next(k for k in range(1,26) if power(eps,k,d,5) == (1,0))
edge = []
for seed in rows:
    P,q = P1,5
    state = [n for n in range(P)
             if mul(seed,power(eps,n,d,q),d,q)[0] == C%q]
    for j in range(2,23):
        if not state:
            break
        q *= 5
        state = [t for n in state for k in range(5)
                 if (t := n+k*P) <= cap
                 and mul(seed,power(eps,t,d,q),d,q)[0] == C%q]
        P *= 5
        if j == 21 and state:
            edge.append((seed,state))
    assert not state

assert edge == [((-2130254537721640,82857298498676),[1340049190967])]
seed,ns = edge[0]
assert mul(seed,power(eps,ns[0],d,5**22),d,5**22)[0] == C+2*5**21
print("PASS", len(rows),grids,boxes,tests)
