from fractions import Fraction
from hashlib import sha256
from math import comb

def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out

def add(a, b):
    out = [0]*max(len(a), len(b))
    for f in (a, b):
        for i, x in enumerate(f):
            out[i] += x
    return out

def shift(f, x):
    return [sum(comb(j,i)*f[j]*x**(j-i)
                for j in range(i,len(f))) for i in range(len(f))]

def val(f, x):
    r = 0
    for a in reversed(f):
        r = r*x+a
    return r

def smith_counts(rows):
    # Number of Smith exponents at each successive valuation.
    m, counts = 32, []
    while rows:
        a = [[v % m for v in row] for row in rows]
        n, k = len(a), 0
        while k < n:
            hit = next(((i,j) for i in range(k,n) for j in range(k,n)
                        if a[i][j] & 1), None)
            if hit is None:
                break
            i,j = hit
            a[k],a[i] = a[i],a[k]
            for row in a:
                row[k],row[j] = row[j],row[k]
            inv = pow(a[k][k],-1,m)
            for i in range(k+1,n):
                q = a[i][k]*inv % m
                for j in range(k,n):
                    a[i][j] = (a[i][j]-q*a[k][j]) % m
            k += 1
        counts.append(k)
        rows = [[v//2 for v in row[k:]] for row in a[k:]]
        m //= 2
        assert m
    return counts

def solve(cols, rhs):
    a = [list(map(Fraction,row))+[Fraction(v)]
         for row,v in zip(zip(*cols),rhs)]
    n = len(a)
    for k in range(n):
        i = next(i for i in range(k,n) if a[i][k])
        a[k],a[i] = a[i],a[k]
        q = a[k][k]
        for j in range(k,n+1):
            a[k][j] /= q
        for i in range(k+1,n):
            q = a[i][k]
            if q:
                for j in range(k,n+1):
                    a[i][j] -= q*a[k][j]
    z = [0]*n
    for i in range(n-1,-1,-1):
        z[i] = a[i][-1]-sum(a[i][j]*z[j] for j in range(i+1,n))
    return z

def matrix(polys, counts):
    return [[0]*i+f+[0]*(sum(counts)-i-len(f))
            for f,n in zip(polys,counts) for i in range(n)]

t = 5**10
G = [3**540-3**113+7986363]+[0]*26+[1]
G[20] = -1
C,r = divmod(val(G,t),441*39929)
assert r == 0 and C.bit_length() == 832

# Fixed J in powers of d=X-t.
J = [
    1262378016842056331057095518900,
    11537212789122740103355209,
    96681450538372321944,
    73537484158587515568781932781316410294422,
    1112708390335816053880288912559075518,
    3232120046333129426631037033169,
    5381284837157576560703925766973939987866125002085904,
]
assert sha256(",".join(map(str,J)).encode()).hexdigest() == (
    "49e3bc0fcaf6264fc68507b954b31ff2237b7dc66be29cf3f55c992c717d517a"
)
K = 73357241204652568100409148
assert J[-1] == K*K and J[0] > 0
F = mul(shift(J,-t),G)
d = [-t,1]
P = [485,168,1007,102,646,960,462,15,817,524,511,621,343,542,218,681,156]
Q = [935,516,479,258,306,636,202,543,89,1002,153,411,995,522,924,300,997]
D = [308,608,781,300,452,484,888,992,792,684,40,976,113,72,80,877,316]

def columns():
    c = [[0]*i+f for f in (P,Q) for i in range(16)]
    c += [[0]*16+Q,[0]*16+mul(d,D)]
    return [row+[0]*(34-len(row)) for row in c]

def residual():
    q = add(add(mul(P,P),mul(Q,Q)),mul(d,mul(D,D)))
    return [a-b for a,b in zip(q,F)]

assert smith_counts(columns()) == [32,1,0,1]
assert smith_counts(matrix((P,Q),(16,16))) == [31,0,1]
assert smith_counts(matrix((add(mul(P,P),mul(Q,Q)),D),(16,32))) == [46,2]
assert D[-1]%128 == K%128 != (-K)%128

M = 1<<40
slots = [(P,i) for i in range(16)]+[(Q,i) for i in range(17)]+[(D,16)]
log = []
while True:
    f = [v%M for v in residual()]
    e = min((v&-v).bit_length()-1 if v else 40 for v in f)
    log.append(e)
    if e == 40:
        break
    assert e >= 11
    for (a,i),v in zip(slots,solve(columns(),[-x//2 for x in f])):
        assert v.denominator & 1
        c = v.numerator*pow(v.denominator,-1,M)%M
        assert c%2**(e-4) == 0
        a[i] = (a[i]+c)%M
assert log == [11,16,26,40]

M = 1<<32
assert D[-1]%M == K%M
def cmul(u,v):
    a,b = u
    c,e = v
    return (a*c-b*e)%M,(a*e+b*c)%M

a,b = P[-1],Q[-1]
s = pow(a*a+b*b,-1,M)
u = [cmul(z,(a*s,-b*s)) for z in zip(P,Q)]
assert u[-1] == (1,0)

def rem(f):
    f = f[:]+[(0,0)]*max(0,16-len(f))
    for i in range(len(f)-1,15,-1):
        for j,z in enumerate(u[:-1]):
            a,b = cmul(f[i],z)
            c,e = f[i-16+j]
            f[i-16+j] = (c-a)%M,(e-b)%M
    return f[:16]

v = rem([(0,x) for x in mul(d,D)])
check = [(x%M,0) for x in mul(d,F)]
for i,x in enumerate(v):
    for j,y in enumerate(v):
        a,b = cmul(x,y)
        c,e = check[i+j]
        check[i+j] = (a+c)%M,(b+e)%M
assert rem(check) == [(0,0)]*16
digest = sha256(",".join(str(a) for row in (u,v)
                       for pair in row for a in pair).encode()).hexdigest()
assert digest == "df31943933baf56a0f51de8cf52db6a3374756047a717e697e45de112cd63b3b"
assert (-3)%8 == 5 and 3%8 == 3
print(log, digest)
