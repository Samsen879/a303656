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

def forced4(bits):
    tag, rank = solve(squares, bits)
    assert rank == 27
    w = [tag >> i & 1 for i in range(27)]
    return (rem(mul(w,w),g,4) + [0]*27)[:27]

patterns = set()
for mask in range(1,256):
    w = forced4(mask)
    if any(w[8:]):
        continue
    assert w[0] != 3                  # excludes normalized constant 1
    if w[0] == 0:
        patterns.add(tuple(-a % 4 for a in w[:8]))

assert patterns == {
    (0,0,3,0,0,0,0,0), (0,0,0,0,3,0,0,0), (0,0,0,0,0,0,3,0),
    (0,0,3,2,3,0,0,0), (0,0,3,0,2,0,3,0), (0,0,0,0,3,2,3,0),
    (0,0,3,2,1,2,3,0), (0,3,1,3,3,1,3,1),
}
for a in patterns:
    m = next(i for i,v in enumerate(a) if v & 1)
    assert (m % 2 == 0 and not any(a[:m])) or (m == 1 and a[1] == 3)

assert J[0] % 8 == 4
assert [v % 2 for v in J] == [0,1,0,0,0,1,0]
for e,m in [(1,m) for m in range(4)] + [(0,1),(0,3)]:
    a = [-v*pow(J[0]//4,-1,4) for v in mul(J,[e,m])]
    f = (rem(a,g,4) + [0]*27)[:27]
    assert f != forced4(pack(f))

q = [16,8,0,0,7,0,0,16]
assert square_unit([-a for a in q])
assert q2square(-val(q,12))
assert q2square(-sum(a*(-1)**i*16**(7-i) for i,a in enumerate(q)))
assert all(val(F,16*r) % 32 == 4 for r in (1,3,5,7))
print("8 unbranched patterns, 6 translated inputs, native controls passed")

F0 = F[0]
k = -(F0 // 4)

def fixed(a, f):
    # Square modulo 4, allowing the mod-2 value to vanish on a component.
    n = len(f)-1
    w = (rem(a,f,4)+[0]*n)[:n]
    cols = [pack(rem([0]*(2*i)+[1],f,2)) for i in range(n)]
    h, rank = solve(cols,pack(w))
    assert rank == n
    root = [h >> i & 1 for i in range(n)]
    forced = (rem(mul(root,root),f,4)+[0]*n)[:n]
    return w,forced

rows = []
for mask in range(1,512):
    p = [mask >> i & 1 for i in range(9)]
    w = forced4(pack([0]+p))
    if w[0] or any(w[10:]):
        continue
    a = tuple(pow(k,-1,4)*x % 4 for x in w[1:10])
    assert a[0] != 1
    if a[0] == 0:
        rows.append(a)
assert len(rows) == 16
extra = (0,0,3,1,3,3,1,3,1)
assert [a for a in rows if a[-1] & 1] == [extra]

for e in (1,0):
    for b,c in product(range(4),repeat=2):
        if (e|b|c) & 1:
            a = mul([0,k*(J[0]//4)],mul(J,[e,b,c]))
            value,forced = fixed(a,g)
            assert value != forced

for f, value, forced in [
    ([1,3,2,1],[1,2,2],[1,0,0]),
    ([3,0,1,1],[0,3,2],[2,3,2]),
]:
    assert degrees(f,2) == [3]
    assert not rem(list(extra),f,4)
    assert fixed([0]+[-a for a in F],f) == (value,forced)
    assert value != forced
print("16 mod-4 rows; hit branch, torsion translate and cubic disks checked")


from collections import Counter
from math import gcd
def parts_any(a,m):
    u=[0]*m+[1]; h=[v%2 for v in a[m:]]
    for bit in (2,4):
        prod0=mul(u,h)
        di=[((x-y)//bit)%2 for x,y in zip(a,prod0)]
        assert all((x-y)%bit==0 for x,y in zip(a,prod0))
        du=[]
        for i in range(m):
            du.append((di[i]-sum(du[i-j]*h[j] for j in range(1,min(i+1,len(h)))))%2)
        corr=mul(du,h)+[0]
        assert all((di[i]-corr[i])%2==0 for i in range(m))
        for i in range(m): u[i]+=bit*du[i]
        for i in range(len(h)): h[i]+=bit*((di[i+m]-corr[i+m])%2)
    assert [v%8 for v in mul(u,h)]==list(a)
    return u,h
def det(A):
    if not A:return 1
    return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in A[1:]]) for j,x in enumerate(A[0]))
def norm0(f,u):
    n=len(u)-1
    cols=[(rem([0]*i+f,u,8)+[0]*n)[:n] for i in range(n)]
    return det([list(r) for r in zip(*cols)])%8
def qlinear(f,r):
    a=[0]*(len(f)-1)
    for i in range(len(a)-1,-1,-1):
        a[i]=(f[i+1]+(r*a[i+1] if i+1<len(a) else 0))%8
    assert (f[0]+r*a[0])%8==0
    return a
ell=mul(qlinear(J,4),g)
ellfar=mul(qlinear(J[::-1],0),g[::-1])
def all_norms(a,m,M):
    u,h=parts_any(a,m)
    r0=(-1)**m*ell[0]*norm0(ell,u)*h[0]*pow(val(h,4),-1,8)%8
    u,h=parts_any(a[::-1],8-M)
    rf=5*norm0(ellfar,u)*pow(h[0],-1,8)%8
    return r0,rf
for e in (4,0):
    splits=Counter(); totals=Counter()
    for row in rows:
        for bits in range(256):
            a=(e,)+tuple(row[i]+4*(bits>>(i-1)&1) for i in range(1,9))
            if not square_unit([0]+[k*v for v in a]): continue
            indices=[i for i,v in enumerate(a) if v%2]
            m,M=min(indices),max(indices)
            if m==1:
                assert a[1] in (3,7)
                splits["near"]+=1
            elif M==7:
                assert a[7] in (3,7) and a[8]%4==a[6]%2==0
                splits["far"]+=1
            elif (m,M)==(2,8):
                assert tuple(x%4 for x in a)==extra
                splits["disk"]+=1
            else:
                assert (m,M) in ((3,3),(3,5),(5,5))
                splits[m,M]+=1
                if e==4 and (1+3*a[1])%8!=1:continue
                r0,rf=all_norms(a,m,M)
                assert r0!=1 or rf!=1
                totals[m,M,r0,rf]+=1
    print(e,dict(splits),dict(totals))
q=[1024,0,0,3,0,0,0,0,80]
qa=tuple(v%8 for v in q)
assert all_norms(qa,3,3)==(7,7)
print("corrected octic paired-norm sieve passed")
