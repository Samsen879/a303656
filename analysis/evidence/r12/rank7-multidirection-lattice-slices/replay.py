from itertools import product
from math import gcd, isqrt, prod

def add(u, v): return u[0]+v[0], u[1]+v[1]
def mul(k, u): return k*u[0], k*u[1]
def dot(u, v): return u[0]*v[0]+u[1]*v[1]
def det(u, v): return u[0]*v[1]-u[1]*v[0]

def bez(a, b):
    if not b:
        return abs(a), (1 if a >= 0 else -1), 0
    q, r = divmod(a, b)
    g, x, y = bez(b, r)
    return g, y, x-q*y

def kernel(u, v, row, m):
    A, B = dot(row, u), dot(row, v)
    if not (A or B):
        return u, v
    d, x, y = bez(A, B)
    assert x*A+y*B == d > 0
    return (mul(m//gcd(m,d), add(mul(x,u), mul(y,v))),
            add(mul(-B//d,u), mul(A//d,v)))

def reduce_basis(u, v):
    if dot(u,u) > dot(v,v):
        u, v = v, u
    while True:
        B = dot(u,u)
        v = add(v, mul(-((2*dot(u,v)+B)//(2*B)),u))
        if dot(v,v) >= B:
            if det(u,v) < 0:
                v = mul(-1,v)
            assert 2*abs(dot(u,v)) <= B
            return u, v
        u, v = v, u

def root(n, p, e):
    assert n % p
    r = next((c for c in range(1,p) if (n-c*c)%p == 0), None)
    if r is None:
        return None
    m, h = p, pow(2*r,-1,p)
    for _ in range(1,e):
        r += m*((n-r*r)//m*h % p)
        m *= p
    assert (n-r*r)%m == 0
    return r

def verify(n, spec, count_only=False):
    assert spec and len({p for p,e,a,b in spec}) == len(spec)
    u, v, data = (1,0), (0,1), []
    for p,e,a,b in spec:
        q, g = p**e, a*a+b*b
        assert p>2 and e>0 and gcd(n*g,p)==1
        t = root(g*n,p,2*e)
        if t is None:
            return [], set()
        data.append((q,a,b,pow(g,-1,q*q),t))
        u,v = kernel(u,v,(a,b),q)
        u,v = kernel(u,v,(-b,a),q*q)

    u,v = reduce_basis(u,v)
    B, delta = dot(u,u), det(u,v)
    assert delta == prod(q**3 for q,*_ in data)
    assert all(dot(w,(a,b))%q == 0 and dot(w,(-b,a))%(q*q) == 0
               for w in (u,v) for q,a,b,_,_ in data)
    H = isqrt(n*B)
    counts, hits = [], set()

    for tail in product((1,-1), repeat=len(data)-1):
        signs = (1,)+tail
        c, m = (0,0), 1
        for (q,a,b,ig,t), sign in zip(data,signs):
            Q = q*q
            z = mul(sign*t*ig,(-b,a))
            mi = pow(m,-1,Q)
            c = add(c,mul(m,tuple((x-y)*mi%Q for x,y in zip(z,c))))
            m *= Q
        assert all(dot(c,(a,b))%q == 0 and
                   (dot(c,(-b,a))-sign*t)%(q*q) == 0
                   for (q,a,b,_,t),sign in zip(data,signs))

        c = add(c,mul(-(det(c,v)//delta),u))
        c = add(c,mul(-(det(u,c)//delta),v))
        C0 = det(u,c)
        lo, hi = -((H+C0)//delta), (H-C0)//delta
        counts.append(max(0,hi-lo+1))
        if count_only:
            continue
        for j in range(lo,hi+1):
            w = add(c,mul(j,v))
            K = n*B-(C0+j*delta)**2
            r = isqrt(K)
            if r*r != K:
                continue
            for s in {r,-r}:
                k, rem = divmod(s-dot(u,w),B)
                if rem == 0:
                    z = add(w,mul(k,u))
                    assert dot(z,z)==n
                    hits.update((z,mul(-1,z)))
    return counts,hits

def holds(z,spec):
    return all(dot(z,(a,b)) % p**e == 0 for p,e,a,b in spec)

small = 13**2+28**2
spec = [(3,1,1,-1),(5,1,1,-1),(7,1,0,1)]
direct = set()
for x in range(-isqrt(small),isqrt(small)+1):
    y = isqrt(small-x*x)
    if x*x+y*y == small:
        direct.update((x,t) for t in (y,-y) if holds((x,t),spec))
assert direct and verify(small,spec)[1] == direct

N = 3**540+5**270+7986363-3**113-5**200
C, rem = divmod(N,441*39929)
assert rem==0 and C.bit_length()==832
n = 39929*C

for h,j,k,want,rows in (
    (81,20,4,[370176438568939,212332,178],[45,44,45,44]),
    (70,45,6,[882569405004832972005079058786,597478664,10156],[2539]*4),
):
    spec = [(5,h,0,1),(3,j,1,0),(7,k,1,1)]
    widths = [sum(verify(n,spec[:i],True)[0]) for i in (1,2,3)]
    counts,hits = verify(n,spec)
    assert widths==want and counts==rows and not hits

    # 同尺度正控，明确另造目标。
    F,J,K = 5**h,3**j,7**k
    x = J*(isqrt(n//2)//J)
    while gcd(x,35)!=1:
        x += J
    t = (-x*pow(F,-1,K))%K
    y = F*(t+K*((isqrt(n-x*x)//F-t)//K))
    if y%3==0:
        y += F*K
    pos = x*x+y*y
    assert pos!=n and gcd(pos,105)==1 and holds((x,y),spec)
    pc,ph = verify(pos,spec)
    assert ph == {(x,y),(-x,-y)}
    print(h,widths,counts,pc,len(ph))
