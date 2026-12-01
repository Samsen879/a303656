from math import gcd, isqrt, prod

C, z = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert z == 0 and C.bit_length() == 832
T = 39929*C
s = isqrt(T)
assert s*s < T
r, z = divmod(25000**2*(3**113-7986363)+8*5**70+1, 9)
ps = (3, 37, 41, 1627, 67362697,
      114399845016951322909879911366867541743002035181)
rs = (1, 22, 14, 554, 57403127,
      62116241460059386400502626236697586857177715760)
assert z == 0 and r == prod(ps) and gcd(r, C) == 1

O, dets = [(1, 0)], [1]
for p, z in zip(ps, rs):
    assert 0 < z < p and (z*z-T) % p == 0
    O += [(D*p, R+D*((a-R)*pow(D, -1, p) % p))
          for D, R in O for a in (z, -z)]
    dets += [k*p for k in dets]
assert len(set(O)) == 729 and len(set(dets)) == 64

ids = [(644,20267),(651,20034),(659,18633),(660,1527),(663,13336),
       (667,5907),(676,20173),(683,20128),(684,3847),(685,8449),
       (691,18611),(692,1603),(695,564),(695,13318),(701,9595),
       (702,16780),(704,22784),(708,20009),(715,19836),(723,18843),
       (724,1615),(726,3919),(727,13476),(727,19215)]

def anchor(j, i):
    D, R = O[j]
    u, v, h0, h1, b0, b1 = -R, D, 0, 1, 1, 0
    for _ in range(i+1):
        w = (s+u)//v
        h, b = w*h1+h0, w*b1+b0
        u = w*v-u
        v, rem = divmod(T-u*u, v)
        assert rem == 0 and v > 0
        h0, h1, b0, b1 = h1, h, b1, b
    a = D*h+R*b
    m = (-1)**(i+1)*D*v
    assert a*a-T*b*b == m
    g = gcd(a, b)
    return a//g, b//g, m//(g*g)


from math import gcd, isqrt, lcm, prod

A, B = anchor(644, 20267), anchor(695, 564)
m, n = A[2], B[2]
assert m > 0 > n

def root(A):
    a, b, m = A
    return -a*pow(b, -1, abs(m)) % abs(m)

p, q = root(A), root(B)
g = gcd(m, -n)
assert (p-q) % g and (p+q) % g
L = lcm(m, -n)
c = (p, q, p+m)
assert len(set(c)) == 3 and min(c) > isqrt(T)

anchors = (A, B, A)
t = 0
f = [(t-x)**2-T for x in c]

def divide_conjugate(A, X, Y):
    a, b, m = A
    u, e = divmod(a*X+T*b*Y, m)
    v, d = divmod(b*X+a*Y, m)
    assert e == d == 0 and a*v-b*u == Y
    N = u*u-T*v*v
    assert m*N == X*X-T*Y*Y
    return u, v, N

aff = []
for i in range(3):
    a, b, N = divide_conjugate(anchors[i], t-c[i], -1)
    assert gcd(a,b) == 1 and anchors[i][2]*N == f[i]
    aff.append(N)

quad = []
for i in range(3):
    j = (i+1) % 3
    X = (t-c[i])*(t-c[j])-T
    Y = c[j]-c[i]
    a, b, N = divide_conjugate(anchors[i], X, Y)
    assert Y != 0 and anchors[i][2]*N == f[i]*f[j]
    assert N == anchors[j][2]*aff[i]*aff[j]
    quad.append(N)

assert [v < 0 for v in aff] == [False, True, False]
assert [v < 0 for v in quad] == [False, True, False]
assert m*m*n*prod(quad) == prod(f)**2
assert all(gcd(C,v) == 1 for v in [m,n]+f+aff+quad)

def private(ns, i):
    v = abs(ns[i])
    z = gcd(v, prod(abs(w) % v for j,w in enumerate(ns) if i != j) % v)
    return v//gcd(v, pow(z, v.bit_length(), v))

def nonsquare(x):
    return isqrt(x)**2 != x

assert all(nonsquare(private([m,n], i)) for i in range(2))
blocks = [private([m,n]+f, i) for i in range(2,5)]
assert all(map(nonsquare, blocks))
assert [v.bit_length() for v in blocks] == [592,597,601]
print(L.bit_length(), [abs(v).bit_length() for v in aff],
      [abs(v).bit_length() for v in quad])
# 1009 [604, 610, 607] [1824, 1822, 1816]
