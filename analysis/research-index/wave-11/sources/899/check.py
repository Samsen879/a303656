from fractions import Fraction as F
from math import gcd, isqrt

X, n = 10**23, 192441665234445463355044
t, s = 3**29 + 5**7, 3**3 + 5
q, a, m = 229, 13, 14003293
d, e = 58301951, 58928563
ell, r = 3840300791, 4208187079
P, K = d*e, ell*r
h = (t-s)//4

assert X < n <= 2*X and n % 216 == 4
assert t*t > X and t**4 <= X**3 and s**4 <= X
assert (n-t) % 16 == (n-s) % 16 == 4
assert all(all(z % j for j in range(2, isqrt(z)+1))
           for z in (q, a, m, d, e, ell, r))
assert q % 4 == P % 4 == 1 and ell % 4 == r % 4 == 3
assert q**10 > X and q**5 <= X
assert P**3 > X**2 and P**10 <= X**7
assert min(d,e)**25 > X**8 and ell**12 > X**5 and ell < r
assert m == 27**2 + 3742**2 and a == 2**2 + 3**2
assert n == 4*q*a*K+s == 4*m*P+t
assert gcd(m,a*K) == 1 and gcd((m*P)*(q*a*K),35) == 1

# [K,K+m-1] 仍在实际目标窗口内。
assert 4*q*a*(K+m-1)+s <= 2*X
for f in (d,e):
    N = m*f
    assert (q*a*K-h) % N == 0 and gcd(K,N) == 1
    # 即使短区间的其余每个整数都贡献反号，仍有此下界。
    bound = 1-F(1,m-1)-F(1,f-1)-F(m,(m-1)*(f-1))
    assert bound > F(999999,1000000)
    print(N, K % N)
