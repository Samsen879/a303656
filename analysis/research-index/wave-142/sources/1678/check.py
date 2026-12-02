from functools import lru_cache
from itertools import product
from math import comb

def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out

def trim(a, p):
    a = [x % p for x in a]
    while a and not a[-1]:
        a.pop()
    return a

def rem(a, f, p):
    a = trim(a, p)
    inv = pow(f[-1], -1, p)
    while len(a) >= len(f):
        shift = len(a) - len(f)
        k = a[-1] * inv
        for i, x in enumerate(f):
            a[shift+i] -= k*x
        a = trim(a, p)
    return a

def gcddeg(a, b, p):
    a, b = trim(a, p), trim(b, p)
    while b:
        a, b = b, rem(a, b, p)
    return len(a) - 1

def power(a, e, f, p):
    out = [1]
    while e:
        if e & 1:
            out = rem(mul(out, a), f, p)
        a = rem(mul(a, a), f, p)
        e //= 2
    return out

def degrees(f, p):
    f = trim(f, p)
    u = [0, 1]
    ds = []
    for j in range(1, len(f)):
        u = power(u, p, f, p)
        diff = u + [0]*max(0, 2-len(u))
        diff[1] -= 1
        n = gcddeg(f, diff, p) - sum(i for i in ds if j % i == 0)
        assert n >= 0 and n % j == 0
        ds.extend([j]*(n//j))
    assert sum(ds) == len(f)-1
    return ds

def val(f, x):
    y = 0
    for a in reversed(f):
        y = x*y + a
    return y

def pack(a):
    return sum((x & 1) << i for i, x in enumerate(a))

def solve(cols, rhs):
    basis = {}
    tag = 0
    for i, v in enumerate(cols):
        u = 1 << i
        while v and v.bit_length() in basis:
            w, z = basis[v.bit_length()]
            v ^= w
            u ^= z
        if v:
            basis[v.bit_length()] = v, u
    while rhs:
        if rhs.bit_length() not in basis:
            return None
        v, z = basis[rhs.bit_length()]
        rhs ^= v
        tag ^= z
    return tag, len(basis)

t = 5**10
G = [3**540-3**113+7986363] + [0]*26 + [1]
G[20] = -1
g = [sum(comb(j,i)*G[j]*t**(j-i) for j in range(i,28))
     for i in range(28)]
C, residue = divmod(g[0], 441*39929)
assert residue == 0 and C.bit_length() == 832
J = [1262378016842056331057095518900,11537212789122740103355209,
     96681450538372321944,73537484158587515568781932781316410294422,
     1112708390335816053880288912559075518,3232120046333129426631037033169,
     5381284837157576560703925766973939987866125002085904]
assert degrees(G,2) == [8,19] and degrees(G,5) == [10,17]
assert J[-1] % 73 and degrees(J,73) == [6]
F = mul(J,g)
H = [0]+F
assert H[-1] % 11 and gcddeg(H,[i*H[i] for i in range(1,35)],11) == 0
assert F[0] % 32 == 20 and g[0] % 2 and g[-2] % 2
assert [x % 8 for x in J] == [4,1,0,6,6,1,0]
assert J[-1] % 128 == 16
assert val(J,12) % 32 == 0
assert val([i*J[i] for i in range(1,7)],12) % 2
Jinf = [2**(20-4*i)*J[i] for i in range(6)] + [J[6]//16]
assert [x % 8 for x in Jinf] == [0,0,0,0,0,1,1]

base = [[0]*i+[1] for i in range(27)]
squares = [pack(rem(mul(e,e),g,2)) for e in base]
assert solve(squares,0) == (0,27)

@lru_cache(None)
def root_data(bits):
    w, rank = solve(squares,bits)
    assert rank == 27
    w = [w >> i & 1 for i in range(27)]
    cols = [s ^ pack(rem(mul(w,e),g,2)) for s,e in zip(squares,base)]
    return rem(mul(w,w),g,8), cols

def square_unit(f):
    f = (rem(f,g,8)+[0]*27)[:27]
    ww, cols = root_data(pack(f))
    ww = (ww+[0]*27)[:27]
    diff = [x-y for x,y in zip(ww,f)]
    return (all(x % 4 == 0 for x in diff)
            and solve(cols,pack([x//4 for x in diff])) is not None)

for c in (1,4,0):
    near = far = 0
    for M,L,N,B,A in product(range(8),repeat=5):
        a = [c,M,L,N,B,A]
        if not any(x & 1 for x in a) or not square_unit([-x for x in a]):
            continue
        assert c != 1 and M % 4 == A % 4 == 0
        if B & 1:
            assert B in (3,7) and N % 2 == 0
            far += 1
        else:
            assert B % 4 == N % 4 == 0 and L == 7
            near += 1
    assert (near,far) == ((0,0) if c == 1 else (8,16))
    print(c,near,far)

for B,h in product((3,7),(1,3,5,7)):
    r = -B*pow(h,-1,8) % 8
    assert not (r == 7 and (-h*7*5) % 8 == 1)
    assert (-B+2*h) % 8 != 1 and B != 1
for M in (0,4):
    assert -(1+3*M+4*7) % 8 in (3,7)

def q2square(n):
    if not n:
        return True
    v = (n & -n).bit_length()-1
    return v % 2 == 0 and (n >> v) % 8 == 1

q = [16,20,7,0,0,4]
assert square_unit([-x for x in q])
assert q2square(-val(q,12))
assert q2square(-sum(a*(-1)**i*16**(5-i) for i,a in enumerate(q)))
for d in (-16,-320):
    assert q2square(-d*val(F,d))
assert q2square(-(16+12))
assert not q2square(-((16+12)*(320+12)))
print("native near-root controls passed")

from collections import Counter
from itertools import permutations

F0 = F[0]

def parts(a):
    # Unique Hensel split modulo 8 with monic cubic U.
    u, h = [0,0,0,1], [1,0,0,0]
    for bit in (2,4):
        diff = [((x-y)//bit) % 2 for x,y in zip(a,mul(u,h))]
        for i in range(3):
            u[i] += bit*diff[i]
        for i in range(4):
            h[i] += bit*diff[i+3]
    assert [v % 8 for v in mul(u,h)] == list(a)
    return u,h

def norm3(f,u):
    cols = [(rem([0]*i+f,u,8)+[0]*3)[:3] for i in range(3)]
    return sum(
        (-1)**sum(w[i]>w[j] for i in range(3) for j in range(i+1,3))
        * cols[0][w[0]]*cols[1][w[1]]*cols[2][w[2]]
        for w in permutations(range(3))
    ) % 8

def quotient(f,r):
    a = [0]*(len(f)-1)
    for i in range(len(a)-1,-1,-1):
        a[i] = (f[i+1]+(r*a[i+1] if i+1<len(a) else 0)) % 8
    assert (f[0]+r*a[0]) % 8 == 0
    return a

ell = mul(quotient(J,4),g)
ellfar = mul(quotient(J[::-1],0),g[::-1])

def near_norm(a):
    u,h = parts(a)
    return norm3(ell,u)*ell[0]*h[0]*pow(val(h,4),-1,8) % 8

def far_norm(a):
    u,h = parts(a[::-1])
    return 5*norm3(ellfar,u)*pow(h[0],-1,8) % 8

assert all(val(F,16*r) % 32 == 4 for r in (1,3,5,7))
for c in (1,4,0):
    counts = Counter()
    for coeff in product(range(8),repeat=6):
        a = (c,*coeff)
        odds = [i for i,v in enumerate(a) if v & 1]
        if not odds or not square_unit([0]+[-(F0//4)*v for v in a]):
            continue
        counts['G'] += 1
        assert c != 1
        if odds[0] == 1:
            assert a[1] in (3,7)
            counts['simple'] += 1
        elif odds[-1] == 5:
            assert a[5] in (3,7) and a[6]%4 == a[4]%2 == 0
            counts['simple'] += 1
        else:
            assert odds == [3] and all(a[j]%4==0 for j in (1,2,4,5,6))
            counts['paired'] += 1
            if c == 4 and (1+3*a[1])%8 != 1:
                continue
            if near_norm(a) != 1:
                continue
            counts['near'] += 1
            assert far_norm(a) == 7
            counts['far veto'] += 1
    n = 4 if c == 4 else 8
    assert counts == ({} if c == 1 else
                      dict(G=112,simple=96,paired=16,near=n,**{'far veto':n}))
    print(c,dict(counts))

f = [2,2,0,1]
assert degrees(f,11)==[3] and not rem(g,f,11)
v = rem([a*pow(J[0],-1,11) for a in J],f,11)
assert power(v,665,f,11)==[1]
assert power([0,-F0%11],665,f,11)==[10]

q = [1024,0,0,3,0,0,80]
a = tuple(v%8 for v in q)
assert square_unit([0]+[-(F0//4)*v for v in q])
assert q2square(-F0*12*val(q,12))
assert q2square(-F0*(-16)*val(q[::-1],-16))
assert near_norm(a)==1 and far_norm(a)==7
print("branch and two-disk controls passed")
