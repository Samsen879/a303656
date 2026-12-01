from fractions import Fraction as Q
from math import isqrt


def band(A, S, V):
    p = A*S
    M = V*V-(A+S)**2+2*p
    disc = M*M-4*p*p
    delta = isqrt(disc)
    assert delta**2 <= disc < (delta+1)**2
    return M-delta, M+delta


def compare(A, S, V, lo, hi, x, J, K, Y, passes):
    assert x*K == A and J*Y == 13*S
    delta = 13*x*J-K*Y
    assert ((13*(A+S))**2+delta**2 <= (13*V)**2) == passes
    assert (lo <= 2*(x*J)**2 <= hi) == passes
    assert ((13*x)**2+Y**2)*(J**2+K**2) == (13*(A+S))**2+delta**2


def toy(a, s, d, t, physical):
    A,S = a*s,d*t
    assert (A,S) == (432,31017)
    B = A+S
    V = isqrt(2*B*B+25)
    U = Q(169*(a*a+d*d)+s*s+t*t,26)
    assert U.denominator==1 and (U%64,U%3)==(27,2)
    assert (B < U <= V) == physical
    rx,ry = Q(3*s+2*t-13*(3*a+2*d),26),Q(-2*s+3*t-13*(-2*a+3*d),26)
    assert rx.denominator==ry.denominator==1
    lo,hi = band(A,S,V)
    compare(A,S,V,lo,hi,a,13*d,s,t,physical)


toy(6,72,49,633,True)
toy(24,18,1,31017,False)

# The fixed stock powers only. No search, prime thresholds or head alterations.
B,C = 3**92378,3**22610
A,S = (B-C)//2,(B+C)//2
V = isqrt(2*B*B+25)
assert A+S==B and S-A==C and A%C==S%C==0
assert A%169==52 and S%13==9 and 78*C*C<=B
lo,hi = band(A,S,V)
for i,j in ((0,0),(0,22610),(22610,0),(22610,22610),(13,1840)):
    p,q = 3**i,3**j
    assert A%p==S%q==0
    compare(A,S,V,lo,hi,p,13*q,A//p,S//q,False)
    compare(A,S,V,lo,hi,A//p,13*(S//q),p,q,False)
assert 22611**2 == 511257321
print("PASS: exact band and literal-stock endpoint samples, no search")
