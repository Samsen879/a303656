from math import gcd, isqrt, lcm

C, rem = divmod(3**540 + 5**270 + 7986363 - 3**113 - 5**200, 441*39929)
assert rem == 0 and C.bit_length() == 832
T = 39929*C
root = isqrt(T)
assert root*root < T
P = (3, 37, 41, 1627, 67362697,
     114399845016951322909879911366867541743002035181)
R = (1, 22, 14, 554, 57403127,
     62116241460059386400502626236697586857177715760)
O = [(1, 0)]
for p, r in zip(P, R):
    assert (r*r-T) % p == 0
    O += [(a*p, b+a*((c-b)*pow(a, -1, p) % p))
          for a, b in O for c in (r, -r)]

def anchor(j, i):
    D, R = O[j]
    a, b = -R, D
    x0, x1, y0, y1 = 0, 1, 1, 0
    for _ in range(i+1):
        q = (root+a)//b
        x0, x1, y0, y1 = x1, q*x1+x0, y1, q*y1+y0
        a = q*b-a
        b, rem = divmod(T-a*a, b)
        assert rem == 0 and b > 0
    x, y = D*x1+R*y1, y1
    g = gcd(x, y)
    x, y = x//g, y//g
    return x, y, x*x-T*y*y

rows = (anchor(644, 20267), anchor(695, 564))
assert rows[0][2] > 0 > rows[1][2]
m0, m1 = (abs(row[2]) for row in rows)
M = m0*m1
assert isqrt(M)**2 != M
r0, r1 = (-a*pow(b, -1, abs(n)) % abs(n) for a, b, n in rows)
g = gcd(3*m0, 2*m1)
w = g//gcd(g, 6*(r0+r1))
assert w == 41428058655
c0, c1 = 2*w*r0, 3*w*r1
delta = 3*c0+2*c1
assert delta % g == 0
v0 = m0*((delta//g)*pow(3*m0//g, -1, 2*m1//g) % (2*m1//g))
v1, rem = divmod(delta-3*v0, 2)
assert rem == 0 and v1 % m1 == 0
h = lcm(m0//gcd(m0, 2), m1//gcd(m1, 3))
assert m0 % 2 == m1 % 3 == (v0-c0) % 2 == 0
a, b = m0//2, -m1//3
d, D = a-b, 4*T*w*w
U0, L = v0-c0-a-b, 2*h
mu = min(U0 % L, -U0 % L)
assert d > 0 and d*d != D and 2*(mu-d) > D+1
assert tuple(k.bit_length() for k in (d,D,M,L,mu)) == (610,920,1217,1008,1007)

def v2(n):
    assert n
    return (n & -n).bit_length()-1

B0, B1 = v0-c0-m0, v1-c1-m1
g0 = (B0**2-T*(2*w)**2, 4*h*B0, 4*h*h)
g1 = (B1**2-T*(3*w)**2, -6*h*B1, 9*h*h)
assert v2(M) == 3
assert tuple(map(v2,g0)) == (5,5,6) and tuple(map(v2,g1)) == (0,4,4)
for z in (0, 2, 4, 6):
    U = U0+L*z
    f0, f1 = (U-d)**2-D, (U+d)**2-D
    n0, n1 = (sum(c*z**j for j,c in enumerate(g)) for g in (g0,g1))
    assert n0 == f0 and 4*n1 == 9*f1
    J = M*n0*n1
    assert v2(J) == 8 and (J >> 8) % 8 == 7-z
assert isqrt(J)**2 != J  # z=6

F = lambda u: u**4-6*u*u+1
assert 17*F(0) % 8 == 1
assert divmod(17*F(10), 17**2) == (553,0) and 553 % 17 == 9
assert 14**2-17*2**2 == 2*8**2
assert 7*((6-2)**2-8)*((6+2)**2-8) == 56**2
print("Literal geometry and exact controls passed")
