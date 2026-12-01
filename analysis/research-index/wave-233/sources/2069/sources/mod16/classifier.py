from math import comb

t = 5**10
G = [3**540 - 3**113 + 7986363] + [0]*26 + [1]
G[20] = -1
J = [
    1262378016842056331057095518900,
    11537212789122740103355209,
    96681450538372321944,
    73537484158587515568781932781316410294422,
    1112708390335816053880288912559075518,
    3232120046333129426631037033169,
    5381284837157576560703925766973939987866125002085904,
]
S = [10,8,8,8,0,0,0,0,0,0,2,0,1,1,5,1,1]

def shift(f,a):
    return [sum(comb(i,j)*f[i]*a**(i-j) for i in range(j,len(f)))
            for j in range(len(f))]

def mul(a,b):
    c = [0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            c[i+j] += u*v
    return c

def ev(a,x):
    v = 0
    for u in reversed(a):
        v = v*x+u
    return v

def rem(a,f,M):
    d = len(f)-1
    a = [v%M for v in a]+[0]*max(0,d-len(a))
    for i in range(len(a)-1,d-1,-1):
        u = a.pop()
        if u:
            for j,v in enumerate(f[:-1]):
                k = i-d+j
                a[k] = (a[k]-u*v)%M
    return a

def word(a):
    return sum((v%2)<<i for i,v in enumerate(a))

def divide2(a,b):
    q = 0
    while a and a.bit_length() >= b.bit_length():
        i = a.bit_length()-b.bit_length()
        a ^= b<<i
        q ^= 1<<i
    return q,a

def solve_bits(cols,b):
    basis = {}
    for i,x in enumerate(cols):
        v = 1<<i
        while x:
            j = x.bit_length()
            if j not in basis:
                basis[j] = x,v
                break
            y,w = basis[j]
            x ^= y
            v ^= w
    v = 0
    while b:
        x,w = basis[b.bit_length()]
        b ^= x
        v ^= w
    return v

def lift_zero(f,e,prec):
    a = [0]*e+[1]
    n = len(f)-e
    assert not any(x%2 for x in f[:e])
    b = [x%2 for x in f[e:]]
    cols = [word([0]*i+b) for i in range(e)]
    cols += [1<<(i+e) for i in range(n)]
    for h in range(1,prec):
        M = 1<<h
        diff = [x-y for x,y in zip(f,mul(a,b))]
        assert all(v%M == 0 for v in diff)
        v = solve_bits(cols,word([x//M for x in diff]))
        a = [x+M*((v>>i)&1) for i,x in enumerate(a[:-1])]+[1]
        b = [x+M*((v>>(e+i))&1) for i,x in enumerate(b)]
    assert not any(rem(f,a,1<<prec))
    assert a[0]%4 == 2 and all(x%2 == 0 for x in a[:-1])
    return a

H = mul([t,-1],mul(G,shift(J,-t)))
k = -ev(G,t)*J[0]//4
assert k%8 == 3 and ev(S,t)%8 == 5
assert word(H)&31 == 16
assert ev(J,12)%32 == 0 and J[1]%2
assert ev(J[::-1],112)%128 == 0 and J[-2]%2

def ordinate_square(E,value):
    e = len(E)-1
    depth = 2*e+5
    M = 1<<((depth+e-1)//e)
    moduli = [1<<max(0,(depth-i+e-1)//e) for i in range(e)]
    target = [x%m for x,m in zip(rem(value,E,M),moduli)]
    for u in range(1,1<<(e+1),2):
        # Base 256 prevents carries between coefficients before reduction.
        a = sum(1<<(8*i) for i in range(e+1) if u>>i&1)**2
        y2 = [0]*4+[(a>>(8*i))&(M-1) for i in range(2*e+1)]
        r = rem(y2,E,M)
        if all(x%m == y for x,y,m in zip(r,target,moduli)):
            return u
    return None

def change(low,digit=0):
    a = S.copy()
    for i in range(5):
        a[i] += 4*((low>>i)&1)
    a[0] += 8*digit
    return a

B = lift_zero(shift(J,-t),4,4)
assert B == [14,14,6,6,1]
E_ok,J_ok = {},{}
for low in range(32):
    E = lift_zero(change(low),12,3)
    E_ok[low] = ordinate_square(E,H)
    for d in (0,1):
        value = mul([(-5*k*t)%16,(5*k)%16],change(low,d))
        J_ok[low,d] = ordinate_square(B,value)
assert {i:w for i,w in E_ok.items() if w} == {
    0:3347,15:2323,20:1299,27:275,
}
assert [(i,d,w) for (i,d),w in J_ok.items() if w] == [
    (0,0,7),(4,1,15),(11,0,11),(15,1,3),
    (16,1,7),(20,0,15),(27,1,11),(31,0,3),
]

def ffmul(a,b,f):
    z = 0
    while b:
        if b&1:
            z ^= a
        a <<= 1
        b >>= 1
    return divide2(z,f)[1]

def inv(a,f):
    n = (1<<(f.bit_length()-1))-2
    base,z = a,1
    while n:
        if n&1:
            z = ffmul(z,base,f)
        base = ffmul(base,base,f)
        n >>= 1
    assert ffmul(a,z,f) == 1
    return z

def trace(a,f):
    z = 0
    for _ in range(f.bit_length()-1):
        z ^= a
        a = ffmul(a,a,f)
    assert z in (0,1)
    return z

def dd(a):
    return [i*v for i,v in enumerate(a)][1:]

def trace_mask(u,f):
    return sum(trace(ffmul(u,1<<i,f),f)<<i for i in range(16))

f8,f4 = 505,31
f19,r = divide2(word(G),f8)
assert r == 0 and f19.bit_length() == 20
masks = [0xffff]
for f in (f8,f19):
    masks.append(trace_mask(inv(divide2(word(S),f)[1],f),f))
u = ffmul(divide2(word(dd(H)),f4)[1],
          inv(divide2(word(mul(dd(S),H)),f4)[1],f4),f4)
masks.append(trace_mask(u,f4))
assert masks == [0xffff,0x8fd6,0x9710,0x18c6]

def trace_ok(q):
    return all((q&m).bit_count()%2 == 0 for m in masks)

counts = {}
for q in range(1<<16):
    if trace_ok(q):
        for d in (0,1):
            key = (q&31,d)
            if E_ok[key[0]] and J_ok[key]:
                counts[key] = counts.get(key,0)+1

assert counts == {(0,0):256,(15,1):256,(20,0):256,(27,1):256}
assert trace_ok(15) and E_ok[15] and J_ok[15,1]
assert trace_ok(68) and not E_ok[4] and J_ok[4,1]
print(counts, "passing modulo-16 classes:", sum(counts.values())*2**15)
