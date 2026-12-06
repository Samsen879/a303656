from fractions import Fraction as F
from math import gcd

s, t = 3**1176 + 5**8, 3**2352 + 5**3536
assert (t-s) % 196 == 0
J = (t-s)//196
a, M, p, q, w = 30703, 65016, 17, 37, 191
b, v0, A = M, 27860380002, a*M
assert (w*w+1) % (p*q) == 0 and gcd(A*J, p*q) == 1
roots = {l: (J*pow(b+a*w, -1, l)-a*w) % l for l in (p,q)}
assert roots == {17: 8, 37: 11}

def read(b, v):
    u, rem = divmod(J-b*v, a)
    assert rem == 0
    n = s + 49*((u+a)**2+(v+b)**2)
    assert n-t == 49*((u-a)**2+(v-b)**2) > 0
    assert (n%216, n%343, n%43) == (71, 341, 20)
    return n, [int((u+a-w*(v+b)) % l == 0) for l in (p,q)]

rows = [read(b, v0+A*k) for k in (0,p,q,1)]
x, end = min(n for n,_ in rows)-1, max(n for n,_ in rows)
assert all(x < n <= end for n,_ in rows)
assert [g for _,g in rows] == [[1,1],[1,0],[0,1],[0,0]]
assert [(F(h)-F(1,p))*(F(g)-F(1,q)) for _,(h,g) in rows] == [
    F(576,629), F(-16,629), F(-36,629), F(1,629)
]

bad_b = 8*M
assert gcd(a,bad_b) == 1 and (bad_b+a*w) % p == 0
bad_v = v0 + M*((J-bad_b*v0)*pow(bad_b*M,-1,a) % a)
assert read(bad_b,bad_v)[1][0] == 0

for i,j,k in ((1,1,0), (16,36,7), (5,13,-2)):
    d = A*(i*q+j*p)-k*p*q
    assert i == d*pow(A*q,-1,p) % p
    assert j == d*pow(A*p,-1,q) % q
    assert F(k,A)-F(i,p)-F(j,q) == -F(d,A*p*q)