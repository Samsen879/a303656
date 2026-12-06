from math import comb, gcd

def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out

def val(a, x):
    out = 0
    for c in reversed(a):
        out = out*x+c
    return out

def shift(a, x):
    return [sum(comb(j, i)*a[j]*x**(j-i)
                for j in range(i, len(a))) for i in range(len(a))]

def gcd_degree(a, b, p):
    def trim(v):
        a = [c % p for c in v]
        while a and not a[-1]:
            a.pop()
        return a
    a, b = trim(a), trim(b)
    while b:
        while len(a) >= len(b):
            c = a[-1]*pow(b[-1], -1, p)
            off = len(a)-len(b)
            for i, x in enumerate(b):
                a[i+off] -= c*x
            a = trim(a)
        a, b = b, a
    return len(a)-1

def mask(a):
    return sum((v & 1) << i for i, v in enumerate(a))

t = 5**10
A = 3**540-3**113+7986363
G = [A]+[0]*26+[1]
G[20] = -1
N = val(G, t)
C, rem = divmod(N, 441*39929)
assert rem == 0 and C.bit_length() == 832
assert N % 27 == 9 and (N+120) % 9 == 3

P = [41913,20912,27075,12250,11450,2800,28250,27275,43225,
     5600,44475,16025,30475,5650,4650,38025,45400]
Q = [18659,20384,23875,2650,41050,18400,38650,15675,43025,
     38250,33425,33875,47275,45250,9200,46400,18225]
D = [6976,10200,825,24400,41400,27000,10800,14400,27600,
     13200,42000,12000,47025,46800,42200,16425,22600]
J = [44850,35400,12200,34200,25,21225,22600]
M = 8*243*25
pp, qq, dd = [mul(v, v)+[0] for v in (P,Q,D)]
for i, c in enumerate(mul(J,G)):
    assert (pp[i]+qq[i]-t*dd[i]+(dd[i-1] if i else 0)-c) % M == 0

p, q, d, j = map(mask, (P,Q,D,J))
assert (p,q,d,j) == (40325,73093,36868,48)
cols = [x << i for x in (p,q,d^(d << 1)) for i in range(17)]
cols.extend(mask(G) << i for i in range(7))
basis = {}
for v in cols:
    while v and v.bit_length() in basis:
        v ^= basis[v.bit_length()]
    if v:
        basis[v.bit_length()] = v
assert len(basis) == 34

r = 13
assert t % 27 == 22 and val(G,r) % 27 == 0
assert sum(i*c*r**(i-1) for i,c in enumerate(G) if i) % 3 == 1
assert (t-r)//9 % 3 == 1
p, q, d = (shift(v,r) for v in (P,Q,D))
assert (p[0] % 9,q[0] % 9,d[0] % 3) == (3,0,2)
assert p[-1] % 3 and gcd_degree(p[1:],q[1:],3) == 0
assert gcd_degree(D,G,3) == 0
assert 7**2 % 25 == 24

z = gcd(C,val(P,t)**2+val(Q,t)**2)
assert z == 1
print("CRT", M, "dyadic rank", len(basis), "literal evaluation gcd", z)
