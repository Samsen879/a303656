from math import isqrt

def mul(a, b):
    v = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            v[i+j] += x*y
    return v

def add(a, b):
    out = [0]*max(len(a),len(b))
    for z in (a,b):
        for i,c in enumerate(z):
            out[i] += c
    return out

def rem(a, g, m=0):
    n = len(g)-1
    a = (a+[0]*n)[:max(n,len(a))]
    for i in range(len(a)-1,n-1,-1):
        q = a[i]%m if m else a[i]
        for j,c in enumerate(g[:-1]):
            a[i-n+j] -= q*c
    return [x%m for x in a[:n]] if m else a[:n]

def pack(v):
    return sum((x&1)<<i for i,x in enumerate(v))

def bits(x,n):
    return [(x>>i)&1 for i in range(n)]

def linear(columns,rhs):
    basis,ker = {},[]
    for i,v in enumerate(columns):
        tag = 1<<i
        while v and v.bit_length() in basis:
            w,b = basis[v.bit_length()]
            v ^= w
            tag ^= b
        if v:
            basis[v.bit_length()] = v,tag
        else:
            ker.append(tag)
    tag = 0
    while rhs:
        if rhs.bit_length() not in basis:
            return None
        v,b = basis[rhs.bit_length()]
        rhs ^= v
        tag ^= b
    return tag,ker

def roots(g,delta):
    n = len(g)-1
    delta = rem(delta,g)

    def prod(a,b,m=0):
        return rem(mul(a,b),g,m)

    base = [bits(1<<i,n) for i in range(n)]
    squares = [pack(prod(e,e,2)) for e in base]
    wmask,ker = linear(squares,pack(delta))
    assert not ker
    w = bits(wmask,n)
    mult = [pack(prod(e,w,2)) for e in base]
    inv = linear(mult,1)
    if inv is None or inv[1]:
        raise ValueError("nonunit input")
    wi = bits(inv[0],n)

    diff = [a-b for a,b in zip(prod(w,w),delta)]
    if any(v%4 for v in diff):
        return [],0,0
    init = linear([a^b for a,b in zip(squares,mult)],
                  pack([v//4 for v in diff]))
    if init is None:
        return [],0,0
    tags = [init[0]]
    for v in init[1]:
        tags += [x^v for x in tags]

    R = 1
    while R**n <= sum(abs(c)*R**i for i,c in enumerate(g[:-1])):
        R *= 2
    bound = n*(1+R)**(n-1)*(1+isqrt(
        sum(abs(c)*R**i for i,c in enumerate(delta))))
    K = (2*bound).bit_length()
    M = 1<<K
    dg = [i*g[i] for i in range(1,n+1)]
    target = prod(prod(dg,dg),delta)
    result = []
    for tag in tags:
        u = bits(tag,n)
        precision = 1
        while precision < K:
            k = min(2*precision,K)
            m = 1<<k
            derivative = add(w,[2*c for c in u])
            v,h = wi,1
            while h < k:
                h = min(2*h,k)
                modulus = 1<<h
                err = add([2],[-c for c in prod(derivative,v,modulus)])
                v = prod(v,err,modulus)
            f = add(add(prod(u,u,m),prod(w,u,m)),[c//4 for c in diff])
            u = [(a-b)%m for a,b in zip(u,prod(f,v,m))]
            precision = k
        U = prod(dg,add(w,[2*c for c in u]),M)
        U = [c-M if c > M//2 else c for c in U]
        if all(abs(c)<=bound for c in U) and prod(U,U)==target:
            result.append(U)
    return result,K,len(tags)

def val(a,t):
    out = 0
    for c in reversed(a):
        out = out*t+c
    return out

t = 5**10
G = [3**540-3**113+7986363]+[0]*26+[1]
G[20] = -1
C,r = divmod(val(G,t),441*39929)
assert r == 0 and C.bit_length() == 832

a = [4,0,2,2,2,0,7,2,1]
b = [1,2,2,6,7,3,6,6,7]
c = [5,2,0,6,7,1,2,0,0]
assert tuple(map(pack,(a,b,c))) == (320,305,49)
P = [1,0,3,2,2,0,2,3,1,0,3,1,3,2,2,1,0]
Q = [3,0,3,2,2,0,2,3,1,2,1,3,3,2,0,0,1]
D = bits(36868,17)
assert all(v%8 == 0 for v in add(add(mul(a,D),mul(b,P)),mul(c,Q)))
delta = add(mul([t,-1],add(mul(b,b),mul(c,c))),[-v for v in mul(a,a)])
assert roots(G,delta) == ([],1113,4)

H = [0]*28
for i,c in ((0,1),(10,2),(20,1),(26,-2),(27,1)):
    H[i] = c
rr,k,branches = roots(H,[2,-1])
assert (len(rr),k,branches) == (2,68,4)
dg = [i*H[i] for i in range(1,28)]
expected = rem(mul(dg,[1]+[0]*9+[1]),H)
for U in rr:
    got = rem(mul(U,[0]*13+[1]),H)
    assert got == expected or got == [-x for x in expected]
assert val(H,3) == 59050**2+1594323**2
print("literal: 4 local branches, 1113 bits, 0 global roots")
print("control: 4 local branches, 68 bits, 2 global roots")
