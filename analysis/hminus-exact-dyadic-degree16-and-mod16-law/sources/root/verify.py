from collections import Counter
from functools import lru_cache
from math import comb

t = 5**10
c = 3**540 - 3**113 + 7986363
J0 = [
    1262378016842056331057095518900,
    11537212789122740103355209,
    96681450538372321944,
    73537484158587515568781932781316410294422,
    1112708390335816053880288912559075518,
    3232120046333129426631037033169,
    5381284837157576560703925766973939987866125002085904,
]
F0 = (t**27-t**20+c)*J0[0]
assert (t%8,c%8,F0%32) == (1,1,20)
assert sum(v*12**i for i,v in enumerate(J0))%32 == 0
assert J0[1]%2 == 1
G = [1]+[0]*26+[1]
G[20] = 3
J = [a%4 for a in J0]

def shift(f,a):
    return [sum(comb(i,j)*f[i]*a**(i-j) for i in range(j,len(f)))%4
            for j in range(len(f))]

def mul(a,b):
    z = [0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            z[i+j] = (z[i+j]+u*v)%4
    return z

def cut(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a

def rem(a,f):
    a = list(a)+[0]*max(0,len(f)-1-len(a))
    for i in range(len(a)-1,len(f)-2,-1):
        v = a.pop()
        for j,x in enumerate(f[:-1]):
            k = i-len(f)+1+j
            a[k] = (a[k]-v*x)%4
    return a

def bits(a):
    return sum((v%2)<<i for i,v in enumerate(a))

def vec(a,n=None):
    return [(a>>i)&1 for i in range(a.bit_length() if n is None else n)]

def div2(a,b):
    q = 0
    while a and a >= 1<<(b.bit_length()-1):
        i = a.bit_length()-b.bit_length()
        q ^= 1<<i
        a ^= b<<i
    return q,a

def gcd2(a,b):
    while b:
        a,b = b,div2(a,b)[1]
    return a

def frob_mask(a,f):
    return div2(sum(1<<(2*i) for i in range(a.bit_length()) if a>>i&1),f)[1]

def irreducible(f):
    d,x = f.bit_length()-1,2
    for _ in range(d//2):
        x = frob_mask(x,f)
        if gcd2(x^2,f) != 1:
            return False
    return True

g19,rr = div2(bits(G),505)
assert rr == 0 and g19.bit_length() == 20
assert irreducible(505) and irreducible(g19)

H = mul([1,3],mul(G,shift(J,-1)))
A0 = mul(mul([0,0,1],[1,1]),[1]+[0]*9+[1])
assert H[0] == 2
assert bits(H)^bits(mul(A0,A0)) == (1<<31)|(1<<33)
dH = bits([i*v for i,v in enumerate(H[1:],1)])
near_unit = mul(shift(G,1),J[1:])
assert near_unit[0] == 1

def solver(cols):
    table = {}
    for i,z in enumerate(cols):
        u = 1<<i
        while z:
            k = z.bit_length()-1
            if k not in table:
                table[k] = z,u
                break
            a,b = table[k]
            z ^= a
            u ^= b
    def solve(z):
        ans = 0
        while z:
            a,b = table[z.bit_length()-1]
            z ^= a
            ans ^= b
        return ans
    return solve

@lru_cache(None)
def sqrt_solver(f):
    return solver([frob_mask(1<<i,f) for i in range(f.bit_length()-1)])

def square4(B):
    h = rem(H,B)
    w = vec(sqrt_solver(bits(B))(bits(h)))
    return rem(mul(w,w),B) == h if w else not any(h)

def profiles():
    inv = sqrt_solver(bits(G))
    basis = [sum(1<<(8*i) for i,v in enumerate(vec(inv(1<<j))) if v)
             for j in range(18)]
    root = [0]*(1<<18)
    for u in range(1,1<<18):
        low = u&-u
        root[u] = root[u^low]^basis[low.bit_length()-1]
        z = root[u]**2
        d = rem([(z>>(8*i))&3 for i in range(53)],G)
        if not any(d[18:]):
            assert bits(d) == u
            yield cut(d)

IR = [f for d in range(1,9) for f in range(1<<d,2<<d)
      if irreducible(f)]

def groups(p):
    u = resto = bits(p)
    common = []
    for f in IR:
        power,m = [1],0
        while resto > 1:
            q,r = div2(resto,f)
            if r:
                break
            resto = q
            m += 1
            power = mul(power,vec(f))
        if m:
            common.append((f,m,power))
    if resto > 1:
        assert irreducible(resto)
        common.append((resto,1,vec(resto)))
    for f,m,A in common:
        av = vec(bits(A))
        d = len(av)-1
        w,rr = div2(u,bits(av))
        assert rr == 0
        b,n = vec(w),len(p)
        solve = solver([bits([0]*i+b) for i in range(d)]
                       +[bits([0]*i+av) for i in range(n-d)])
        q = mul(av,b)+[0]*(n-(len(av)+len(b)-1))
        diff = [(x-y)%4 for x,y in zip(p,q)]
        assert all(v%2 == 0 for v in diff)
        v = vec(solve(bits([x//2 for x in diff])),d)
        E = [a+2*z for a,z in zip(av[:-1],v)]+[1]
        assert not any(rem(p,E))
        yield f,m,E

def norm4(a,B):
    n = len(B)-1
    matrix = [rem([0]*i+a,B) for i in range(n)]
    d = 1
    for i in range(n):
        pivot = next(h for h in range(i,n) if matrix[h][i]%2)
        if pivot != i:
            matrix[i],matrix[pivot] = matrix[pivot],matrix[i]
            d = -d
        unit = matrix[i][i]
        d = d*unit%4
        for j in range(i+1,n):
            a = matrix[j][i]*unit
            matrix[j] = [(x-a*y)%4 for x,y in zip(matrix[j],matrix[i])]
    return d

def eisenstein_square(B):
    h = rem(H,B)
    n = len(h)
    half = (n+1)//2
    if any(v%2 for v in h[1::2]):
        return False
    w = [h[2*i]%2 for i in range(half)]
    for tag in range(1<<(n-half)):
        v = w+vec(tag,n-half)
        if rem(mul(v,v),B) == h:
            return True
    return False

def gate(p,r):
    w = sum(p)%4
    if w not in (0,1):
        return 'normalization'
    deriv = sum(i*v for i,v in enumerate(p))%4
    if r%2 and (w == 1 or deriv == 3):
        return 'odd rational branch'
    if r%2 == 0 and w == 1 and deriv%2:
        return 'even rational branch'
    for f,m,B in groups(p):
        if f == 3 and norm4(near_unit,shift(B,1)) != (-1)**(r+m)%4:
            return 'near norm'
        if f == 2 and m%2:
            return 'odd zero cluster'
        if m == 1 and not square4(B):
            return 'simple cluster'
        if m == 2 and div2(dH,f)[1] and B != mul(vec(f),vec(f)):
            return 'double cluster'
        if f == 2 and B[0] == 2 and not eisenstein_square(B):
            return 'Eisenstein cluster'
    return 'pass'

def support(v,r):
    if r%2:
        return cut([(-x)%4 for x in v])
    # Divide by c = 1-X modulo 4.
    if len(v) < 2 or sum(v)%4:
        return []
    out,previous = [],0
    for x in v[:-1]:
        previous = (previous+x)%4
        out.append(previous)
    assert mul([1,3],out) == v
    return cut(out)

pp = list(profiles())
assert len(pp) == 1193
survivor = [2]+[0]*9+[2,0]+[1]*5
for r in range(17):
    names,left = Counter(),[]
    for v in pp:
        if len(v) > r+1+(r%2 == 0):
            continue
        p = support(v,r)
        if not p or len(p) > r+1:
            continue
        name = gate(p,r)
        names[name] += 1
        if name == 'pass':
            left.append(p)
    print(r,sum(names.values()),dict(names),left)
    assert left == ([survivor] if r == 16 else [])
