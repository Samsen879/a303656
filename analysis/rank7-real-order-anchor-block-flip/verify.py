from math import gcd, isqrt

def cf(D):
    a0 = isqrt(D)
    assert a0*a0 < D
    P, Q, a = 0, 1, a0
    q, prev = 1, 0
    while True:
        q, prev = a*q+prev, q
        P = a*Q-P
        Q, rem = divmod(D-P*P, Q)
        assert rem == 0 and Q > 0
        a = (a0+P)//Q
        yield q, Q, P, a

C, rem = divmod(
    3**540+5**270+7986363-3**113-5**200, 441*39929
)
assert rem == 0 and C.bit_length() == 832
M = C-2370**2
r = pow(2, (M-1)//4, M)
assert r*r % M == M-1
a, b = M, r
while b*b > M:
    a, b = b, a % b
v = (b, isqrt(M-b*b), 2370)
assert sum(x*x for x in v) == C and gcd(*v) == 1

for h,j,B,wanted in (((1,-1,1),2,5,90), ((1,-1,-1),1,25,50)):
    t, rem = divmod(sum(x*y for x,y in zip(h,v)), 3)
    assert rem == 0
    w = tuple(x-2*t*y for x,y in zip(v,h))
    M = C-w[j]**2
    x,y = (w[i] for i in range(3) if i != j)
    assert M == x*x+y*y and gcd(x,y) == gcd(M,2*C) == 1
    assert M % 125 == wanted and M % B == 0 and gcd(B,M//B) == 1
    print("literal anchor", B, wanted)

stream = cf(C)
Qmin = min(Q for i,(_,Q,_,_) in zip(range(4096),stream) if i%2==0)
q, *_ = next(stream)
Bmax = isqrt(Qmin-1)
assert Bmax == 15877509999108342605856077707086071235690300998141648217570966
assert 4*Bmax**4 < C and q.bit_length() == 7440
print("literal cutoff", 4096, Qmin.bit_length(), q.bit_length())

D, z, B = 1961, 4, 5
M = D-z*z
assert M == 3**2+44**2 == 5*389
assert 44**2-D == -B*B
assert (6*6-D)%25 == (44+6)%25 == 0 and (6+z)%5 == 0
assert 357**2-D*8**2 == M
assert (357-8*z)%5 == (357+8*z)%389 == 0
rho = 44*pow(B,-1,D)%D
assert (rho*rho+1)%D == 0 and D == 44**2+5**2
a0 = isqrt(D)
period = next(j for j,(_,Q,P,a) in enumerate(cf(D),1)
              if (Q,P,a) == (1,a0,2*a0))
assert period == 16
print("positive", D, M, period, (5,44))

D = 161
assert D-4**2 == 1**2+12**2 == 5*29
assert D%49 == 14 and (-25)%7 not in {x*x%7 for x in range(7)}
print("negative", D, D%49)
