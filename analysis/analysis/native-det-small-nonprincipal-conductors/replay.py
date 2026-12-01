from fractions import Fraction
from math import gcd

s, t = 3**1176 + 5**8, 3**2352 + 5**3536
J = (t-s)//196
M, D, w, v0 = 65016, 629, 191, 48762
assert (t-s)%196 == 0 and (w*w+1)%D == 0

for a, f, expected in ((1200991, 11, [10, 6]), (615847, 19, [1, 12])):
    A, k = a*M, a//f
    assert (a%M, a//gcd(a,k)) == (30703, f)
    assert gcd(a, M*J*D) == 1
    out = []
    for b in (M, 2*M):
        tau = (J*pow(b,-1,a)-v0)*pow(M,-1,a)%a
        z = v0 + M*tau
        phase = pow(M,-1,f)*(J*pow(b,-1,f)-v0)%f
        assert (Fraction(k*z,A)-Fraction(k*v0,A)
                -Fraction(phase,f)).denominator == 1
        root = (J*pow(b+a*w,-1,D)-a*w)%D
        v = z + A*((root-z)*pow(A,-1,D)%D)
        u, rem = divmod(J-b*v, a)
        n = s + 49*((u+a)**2+(v+b)**2)
        assert rem == 0 and (u+a-w*(v+b))%D == 0
        assert n-t == 49*((u-a)**2+(v-b)**2) > 0
        assert (n%216,n%343,n%43) == (71,341,20)
        out.append(phase)
    assert out == expected
