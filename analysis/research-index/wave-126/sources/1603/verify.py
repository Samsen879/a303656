from math import isqrt

def bits(v, n):
    return [(v >> i) & 1 for i in range(n)]

def add(a, b):
    out = [0]*max(len(a), len(b))
    for z in (a,b):
        for i, v in enumerate(z):
            out[i] += v
    return out

def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, v in enumerate(a):
        for j, w in enumerate(b):
            out[i+j] += v*w
    return out

def val(a, x):
    out = 0
    for v in reversed(a):
        out = out*x+v
    return out

def rem(a, g):
    n = len(g)-1
    a = a[:]+[0]*max(0,n-len(a))
    for i in range(len(a)-1,n-1,-1):
        q = a[i]
        if q:
            for j,w in enumerate(g[:-1]):
                a[i-n+j] -= q*w
    return a[:n]

def relations(z, g, p, k):
    columns = [rem([0]*i+a,g) for a in z for i in range(k+1)]
    basis, out = {}, []
    for i, col in enumerate(columns):
        v = [c % p for c in col]
        tag = [int(i == j) for j in range(len(columns))]
        while any(v):
            pivot = next(j for j,c in enumerate(v) if c)
            if pivot not in basis:
                f = pow(v[pivot],-1,p)
                basis[pivot] = ([x*f%p for x in v],
                                [x*f%p for x in tag])
                break
            w,u = basis[pivot]
            f = v[pivot]
            v = [(a-f*b)%p for a,b in zip(v,w)]
            tag = [(a-f*b)%p for a,b in zip(tag,u)]
        else:
            out.append(tag)
    return out

def det(a):
    a = [list(row) for row in a]
    n, sign, last = len(a), 1, 1
    for k in range(n-1):
        r = next((i for i in range(k,n) if a[i][k]),None)
        if r is None:
            return 0
        if r != k:
            a[r],a[k] = a[k],a[r]
            sign = -sign
        pivot = a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                q,r = divmod(pivot*a[i][j]-a[i][k]*a[k][j],last)
                assert r == 0
                a[i][j] = q
            a[i][k] = 0
        last = pivot
    return sign*a[-1][-1]

def factor_degrees(g, p):
    def trim(a):
        a = [v % p for v in a]
        while a and not a[-1]:
            a.pop()
        return a

    def gcd_degree(a, b):
        a,b = trim(a),trim(b)
        while b:
            inv = pow(b[-1],-1,p)
            b = [v*inv%p for v in b]
            a,b = b,trim(rem(a,b))
        return len(a)-1

    u, out = [0,1], []
    for d in range(1,len(g)):
        power = [1]
        for _ in range(p):
            power = [v%p for v in rem(mul(power,u),g)]
        u = power
        count = gcd_degree(g,add(u,[0,-1]))
        count -= sum(k for k in out if d % k == 0)
        assert count >= 0 and count % d == 0
        out.extend([d]*(count//d))
    assert sum(out) == len(g)-1
    return out

t = 5**10
G = [3**540-3**113+7986363]+[0]*26+[1]
G[20] = -1
assert factor_degrees(G,2) == [8,19]
assert factor_degrees(G,5) == [10,17]
C,r = divmod(val(G,t),441*39929)
assert r == 0 and C.bit_length() == 832

z = [bits(w,17) for w in (36868,40325,73093)]
assert relations(z,G,2,7) == []
r8 = relations(z,G,2,8)
masks = [tuple(sum(v << i for i,v in enumerate(row[9*j:9*j+9]))
               for j in range(3)) for row in r8]
assert masks == [(320,305,49),(373,64,132)]
assert len(relations(z,G,2,9)) == 4

results = []
for row in masks+[(53,369,181)]:
    a,b,c = [bits(v,9) for v in row]
    delta = add(mul([t,-1],add(mul(b,b),mul(c,c))),
                [-v for v in mul(a,a)])
    norm = det(zip(*(rem([0]*i+delta,G) for i in range(27))))
    assert norm < 0 or isqrt(norm)**2 != norm
    results.append((1 if norm > 0 else -1,abs(norm).bit_length()))
assert results == [(1,14550),(-1,13695),(1,14550)]

P = [1,0,1]+[0]*6+[1]
Q = P+[0]*3+[2]
D = [0]*13+[1]
Gc = add(mul([-2,1],mul(D,D)),add(mul(P,P),mul(Q,Q)))
assert Gc[-1] == 1 and Gc[0]%4 == 2 and all(v%2 == 0 for v in Gc[:-1])
assert val(Gc,2) == 517**2+16901**2 == 285911090
A = [1]+[0]*11+[1]
B = [1]+[0]*11+[-1]
rotated = [mul(D,A),add(mul(P,B),mul(Q,[0]*6+[-2])),
           add(mul(Q,B),mul(P,[0]*6+[2]))]
assert relations(rotated,Gc,5,8) == []
print("literal relation norms:", results, "fixed-witness sharp degree:", 18)
