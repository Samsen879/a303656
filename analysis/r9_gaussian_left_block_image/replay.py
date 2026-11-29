from math import gcd, isqrt

def add(a, b):
    return a[0]+b[0], a[1]+b[1]

def neg(a):
    return -a[0], -a[1]

def bar(a):
    return a[0], -a[1]

def mul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]

def norm(a):
    return a[0]**2+a[1]**2

def qr(a, b):
    x, y = mul(a, bar(b))
    n = norm(b)
    q = ((2*x+n)//(2*n), (2*y+n)//(2*n))
    return q, add(a, neg(mul(q, b)))

def div(a, b):
    q, r = qr(a, b)
    assert r == (0, 0)
    return q

def gg(a, b):
    while b != (0, 0):
        a, b = b, qr(a, b)[1]
    return a

def block(c, a, b, u, v):
    L = norm(u)+norm(v)
    A = add(mul(a,u), neg(mul((b,0),v)))
    B = add(mul((b,0),u), mul(bar(a),v))
    assert norm(A)+norm(B) == c*L
    d = gg(A, B)
    z = div((c*L,0), bar(d))
    delta = gg((c,0), z)
    eta = div((c,0), delta)
    assert norm(z) % c == 0 and gcd(*eta) == 1
    assert norm(delta) == c*gcd(c, *z, norm(z)//c)
    return norm(d), norm(eta), delta

def left(c, a, b, A0):
    u = (1,1)
    v = add(mul((pow(b,-1,c),0), add(mul(a,u),neg(A0))), (c,c))
    if sum(v) % 2 == 0:
        v = add(v, (c,0))
    assert norm(gg(u,v)) == 1
    return u, v

N = 3**540+5**270+7986363
C, rem = divmod(N-3**113-5**200, 441*39929)
assert rem == 0 and C % 2 == 1
b = 2370
D = C-b*b
x, y = D, pow(2,(D-1)//4,D)
assert (y*y+1) % D == 0
while y*y > D:
    x, y = y, x % y
X, Y = y, isqrt(D-y*y)
a = (X,Y)
assert norm(a)+b*b == C and gcd(C,b*X*Y) == 1

for A0, expected in [((1,0),1), ((0,0),C*C)]:
    u, v = left(C,a,b,A0)
    assert all((*u,*v))
    assert block(C,a,b,u,v)[:2] == (expected,1)

for c, a0, b0, join in [(65,(6,5),2,169), (25,(4,0),3,25)]:
    f = [block(c,a0,b0,*left(c,a0,b0,e)) for e in [(2,1),(2,-1)]]
    assert [row[1] for row in f] == [5,5]
    assert norm(gg(f[0][2],f[1][2])) == join

for t, expected in [(41,5), (50,13), (59,65)]:
    w = (2*t-5)*pow(6,-1,65) % 65
    assert block(65,(5,6),2,(1,0),(t,0))[1] == gcd(65,w*w+1) == expected
print("PASS", X, Y)

# Complete period checks on distinct small odd controls, including
# nonsquarefree split/inert mixtures; no factorization oracle in the block.
small_cases=[(65,(5,6),2),(125,(10,4),3),(45,(5,4),2),
             (117,(4,10),1),(325,(15,8),6),(1125,(10,32),1)]
assert all(norm(A)+b0*b0==c and gcd(c,b0*A[1])==1 for c,A,b0 in small_cases)
for c,A,b0 in small_cases:
    vals=set()
    for t in range(c):
        w=(b0*t-A[0])*pow(A[1],-1,c)%c
        value=gcd(c,w*w+1)
        assert block(c,A,b0,(1,0),(t,0))[1]==value
        vals.add(value)
    for u0 in range(-3,4):
        for u1 in range(-3,4):
            for v0 in range(-3,4):
                for v1 in range(-3,4):
                    if any((u0,u1,v0,v1)):
                        assert block(c,A,b0,(u0,u1),(v0,v1))[1] in vals
print("PASS independent complete small periods and arbitrary-left holdouts",small_cases)
