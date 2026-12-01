from fractions import Fraction as Q
from math import gcd, isqrt


def square_divisors(m):
    return [d for d in range(1, isqrt(m)+1) if m % (d*d) == 0]


def outputs(a, s, d, t):
    # Independent computation directly from the signed Gaussian products.
    N, u, v = 13, 3, -2
    p = (u*(s-N*a)-v*(t-N*d))/(2*N)
    q = (v*(s-N*a)+u*(t-N*d))/(2*N)
    x, y = u*a-v*d, v*a+u*d
    lo = (2*(p*(p+x)-q*(q+y)), 2*(p*(q+y)+q*(p+x)))
    hi = (lo[0]-4*u*v*a*d, lo[1]+2*(u*u-v*v)*a*d)
    return lo, hi


N, A, S = 13, 52, 9
candidates, hits = {}, []
for x in range(1, A+1):
    if A % x:
        continue
    K = A//x
    for J in range(1, N*S+1):
        if N*S % J or x*J % N:
            continue
        Y = N*S//J
        left, right = (N*x)**2+Y*Y, J*J+K*K
        for D in square_divisors(left):
            for E in square_divisors(right):
                if not (D % 2 and E % 2 and gcd(D,E)==gcd(D,N*x*Y)==gcd(E,J*K)==1):
                    continue
                C = D*D*(right//(E*E))-E*E*(left//(D*D))
                I = 2*(K*Y-N*x*J)
                phase = ((5*C+12*I) % 338, (-12*C+5*I) % 338)
                key = (D,E,x,J,K,Y)
                a,s,d,t = Q(E*x,D), Q(D*K,E), Q(D*J,N*E), Q(E*Y,D)
                assert (a*s,d*t) == (A,S)
                lo,hi = outputs(a,s,d,t)
                assert lo == (Q(5*C+12*I,338),Q(-12*C+5*I,338))
                assert (phase==(0,0)) == all(r.denominator==1 for r in lo+hi)
                candidates[key] = phase
                if phase==(0,0):
                    hits.append(key)
assert len(candidates)==34 and hits==[(1,5,26,39,2,3)]
assert candidates[(1,1,26,39,2,3)]==(288,120)
assert candidates[(1,5,13,3,4,39)]==(31,196)
assert outputs(Q(130),Q(2,5),Q(3,5),Q(15))==((-43188,101016),(-41316,101796))
print("PASS: 34 positive-axis fixed slots, 1 oriented integral-output tuple")
