from math import isqrt

# Return all roots as at most two arithmetic progressions.
def roots(a,p,e):
    a %= p**e
    if a == 0:
        return (0,), p**((e+1)//2)
    v = 0
    while a%p == 0:
        a //= p
        v += 1
    if v%2:
        return (),1
    r = next((j for j in range(1,p) if (j*j-a)%p == 0),None)
    if r is None:
        return (),1
    m,inv = p,pow(2*r,-1,p)
    for _ in range(e-v-1):
        r += m*((a-r*r)//m*inv%p)
        m *= p
    assert (r*r-a)%m == 0
    h = p**(v//2)
    return (h*r,-h*r),h*m

# S3 is the normalized 3-adic target; T5 is the 5-adic target.
# Return Y progressions conditional on X and 5**h | Y.
def joint_y(x,S3,T5,e3,e5,h):
    assert x%3 == 0
    F = 5**h
    assert (T5-x*x)%F**2 == 0
    zs,m = roots(S3-(x//3)**2,3,e3-2)
    ks,q = roots((T5-x*x)//F**2,5,e5-2*h)
    m *= 3
    inv = pow(F,-1,m)
    return [(F*(a+m*((k-a)*pow(m,-1,q)%q)),F*m*q)
            for z in zs for a in (3*z*inv%m,) for k in ks]

A,B,J = 3**270,5**135,7986363
D = 441*39929
N = A*A+B*B-3**113-5**200+J
C,rem = divmod(N,D)
assert rem == 0 and C.bit_length() == 832
assert 2100**2+3633**2 == D
S,T = 5**270-5**200+J,3**540-3**113+J
assert N%27 == S%27 == 9 and T%5 == 1
assert (N-S)%3**113 == (N-T)%5**200 == 0

R = isqrt(N)
us,q = roots(T,5,182)
Xs = sorted(x for u in us for x in range(u%q,R+1,q))
assert len(Xs) == 81
assert [x%9 for x in Xs if abs(x-A)<=2**422] == [5]

xs = [x for x in Xs if x%3 == 0]
assert len(xs) == 27
good = branches = box = 0
dist = []
for x in xs:
    Y = joint_y(x,S//9,T,113,200,91)
    good += bool(Y)
    branches += len(Y)
    f = isqrt(N-x*x)
    for y,m in Y:
        assert (x*x+y*y-N)%(3**113*5**200) == 0
        dist.append(min((f-y)%m,(y-f)%m))
        box += max(0,1+(R-y)//m)
assert (good,branches,box) == (5,20,9)
assert min(dist) > 2**421

x,y = 3**4+18,3*5**8
P = x*x+y*y
Q = P+3*3**5*5**4
assert (P,Q) == (1373291025426,1373291481051)
for n in (P,Q):
    assert isqrt(n-x*x) == y
    assert any((y-a)%m == 0 for a,m in joint_y(x,n//9,n,5,4,1))
assert Q%49 == 7

print("81 / 27 / 5 / 20 / 9; tube radius 2^421 excluded")
print("positive coordinates verified; matched negative has v_7=1")
