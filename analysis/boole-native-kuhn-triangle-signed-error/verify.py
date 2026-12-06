from fractions import Fraction as F
from math import gcd, isqrt

M, S = 10_000, 10**12
a, b, d = 1200, 2910, 4800
def ceildiv(n, q):
    return (n+q-1)//q

def kernel(j):
    return F(M,j)/min(3,F(d-j,a))

I = 0
for j in range(a,b):
    g = max(kernel(j), kernel(j+1))
    I += ceildiv(S*g.numerator, M*g.denominator)
log3lo = 2*sum(F(1,2)**(2*j+1)/F(2*j+1) for j in range(12))
base = log3lo/4-F(I,2*S)
print(I, base*S//1)

for sig, target in [(4300,F(".078")), (4440,F(".065")),
                    (4500,F(".056")), (4600,F(".0315")),
                    (4650,F(".0119"))]:
    h = sig-a-b
    K = 0
    for i in range(h):
        u = a+i
        for j in range(h-i):
            v = b+j
            area2 = 1 if i+j == h-1 else 2
            K += ceildiv(S*area2*a, 4*u*v*(d-min(u+v+2,sig)))
    assert base-F(K,S) > target
    print(sig, K, (base-F(K,S))*S//1)

X = 2**67
s, t = 3**4+5**5, 3**10+5**5
C, e, h = 557*1087, 3323*84731, (s-t)//9
M = 168*C*e
P = e*(127*pow(e,-1,168)%168)
for r1, expected in [(727,1), (743,0)]:
    R = 29*15889*r1
    A = (h+C*P)*pow(R,-1,M)%M
    lo, hi = (X-t)//(9*R), (2*X-t)//(9*R)
    assert gcd(A,M) == 1
    assert (hi-A)//M-(lo-A)//M == expected
    if expected:
        assert lo < A <= hi
        assert R*A-C*e*133519 == h
        assert all(A%j for j in range(2,isqrt(A)+1))
    print(r1, A, expected)
