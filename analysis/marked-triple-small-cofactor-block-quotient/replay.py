from math import gcd, prod

def floors(n, m, a, b):
    out = 0
    while True:
        c,a = divmod(a,m)
        d,b = divmod(b,m)
        out += c*n*(n-1)//2+d*n
        y = a*n+b
        if y < m:
            return out
        n,b = divmod(y,m)
        a,m = m,a

def count(l,r,z0,z1,a,Q):
    n = r-l+1
    return floors(n,Q,-a,z1-a*l)-floors(n,Q,-a,z0-1-a*l)

def point(rank,l,r,z0,z1,a,Q):
    start = l
    assert 0 < rank <= count(l,r,z0,z1,a,Q)
    while l < r:
        h = (l+r)//2
        if count(start,h,z0,z1,a,Q) >= rank:
            r = h
        else:
            l = h+1
    z = z0+(a*l-z0)%Q
    assert z <= z1 and z1-z0 < Q
    return l,z

def step(A,B,a,Q):
    u,v = B[0]-A[0],B[1]-A[1]
    d = gcd(u,v)
    u,v = u//d,v//d
    e = Q//gcd(Q,v-a*u)
    return e*u,e*v

def newton(f,df,x,e):
    i = 1
    assert f(x)%5 == 0
    while i < e:
        i = min(2*i,e)
        m = 5**i
        x = (x-f(x)*pow(df(x),-1,m))%m
    return x

def val(x,e):
    l,h = 0,e
    while l < h:
        j = (l+h+1)//2
        if x%5**j:
            h = j-1
        else:
            l = j
    return l

def classes(A,B,C,e):
    d = min(val(A,e),val(B,e),val(C,e))
    if d == e:
        return [(0,1)]
    A,B,C = (x//5**d for x in (A,B,C))
    e -= d
    if A%5 == 0:
        if B%5 == 0:
            return []
        x = newton(lambda x:A*x*x+B*x+C,lambda x:2*A*x+B,
                   -C*pow(B,-1,5)%5,e)
        return [(x,5**e)]
    D = B*B-4*A*C
    d = val(D,e)
    if d == e:
        m = 5**((e+1)//2)
        return [(-B*pow(2*A,-1,m)%m,m)]
    if d%2:
        return []
    D //= 5**d
    m = 5**(e-d//2)
    out = []
    for r in range(1,5):
        if (r*r-D)%5 == 0:
            w = newton(lambda x:x*x-D,lambda x:2*x,r,e-d)
            out.append(((5**(d//2)*w-B)*pow(2*A,-1,m)%m,m))
    return out

P = prod((103,127,131,151))
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K = C-U*((P+1)//2)

def dif(m):
    M = G*m
    H,h1,h2 = [(pow(3,a,M)+pow(5,b,M))%M for a,b in
               ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M,(h1-h2)%M
    assert d%G==t%G==0
    return d//G,t//G

# Coefficients of the five normalized roots modulo 5.
tab = []
for s in range(5):
    inv = pow(3-s*s,-1,5)
    f = [-3*inv%5]
    for i in range(1,4):
        f.append(inv*(2*s*f[i-1]+(f[i-2] if i>1 else 0))%5)
    tab.append(tuple(f[2:]))
assert tab == [(3,0),(4,2),(0,2),(0,3),(4,3)]

j,e = 3,9
Q,m = 5**j,5**e
d,T = dif(m)

def D(s,k):
    return d+k*T+k*(k-1)*(1+s*s)

def coeff(s,k,m):
    A = 1+s*s
    inv = pow(T+(2*k-1)*A,-1,m)
    a = -2*s*k*(k-1)*inv%m
    c = -(k*(k-1)+2*s*(2*k-1)*a+A*a*a)*inv%m
    return a,c

assert all(coeff(s,k,5)[1]==4 for s,k in ((0,2),(1,4),(4,4)))
for s,k5,hi,zhi,expect,depth8 in (
    (51,4,5,12,[0],0), (0,2,100,0,[0,25,50,75,100],16)
):
    k0 = newton(lambda k:D(s,k),lambda k:T+(2*k-1)*(1+s*s),k5,e)
    a,c = coeff(s,k0,m)
    assert 2*hi*zhi < Q
    n = count(0,hi,0,zhi,a,Q)
    A = point(1,0,hi,0,zhi,a,Q)
    B = point(2,0,hi,0,zhi,a,Q)
    t0,z0 = A
    u,v = step(A,B,a,Q)
    f = (-Q*c*u*u,v-a*u-2*Q*c*t0*u,z0-a*t0-Q*c*t0*t0)
    high = classes(*f,e-j)
    low = classes(*f,e-j-1)

    # Exhaustive oracle only for these small finite controls.
    pts = [(t,z) for t in range(hi+1) for z in range(zhi+1)
           if (z-a*t)%Q==0]
    assert pts == [(t0+u*i,z0+v*i) for i in range(n)]
    passed, exact = [],0
    for i,(t,z) in enumerate(pts):
        x = D(s+Q*t,k0+Q*z)
        h = any(i%M==r for r,M in high)
        l = any(i%M==r for r,M in low)
        assert h == (x%5**e==0)
        assert l == (x%5**(e-1)==0)
        if h:
            passed.append(t)
        exact += l and not h
    assert passed==expect and exact==depth8
    print(s,n,(u,v),passed,exact)
