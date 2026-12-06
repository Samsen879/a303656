"""Actual L=1 proper-prime eighth-power control for the optional fine mesh.

No third-party dependencies. The one rational prime is proved by trial division.
The output is an arithmetic control, not a claim that its angle is critical.
"""
from math import gcd, isqrt


def mul(z, w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]


def power(z, e):
    r = (1, 0)
    for _ in range(e):
        r = mul(r, z)
    return r


def divides(g, q):
    a, b = g
    N = a*a+b*b
    return (a*q[0]+b*q[1]) % N == (a*q[1]-b*q[0]) % N == 0


L = 1
A, B = 9, 25
D, E = 12*B-3*A, A+10*B
h = D-5
Delta = h*h+20*E
alpha = (Delta-100, 20*(h+10))
b = 2*D*E*165
pi = (1, b)
p = 1+b*b
assert p == 544443355556101
assert p % 2 and all(p % d for d in range(3, isqrt(p)+1, 2))
assert p % 24 == 13 and gcd(p, 10*D*E*Delta*(alpha[0]**2+alpha[1]**2)) == 1

# At precision one the actual i-root is b mod p.
I = b % p
r = 105735041855528
assert (I*I+1) % p == 0
assert (5*r*r-h*r+5-E-(h+10)*I) % p == 0
assert (10*r-h) % p != 0

# Merely replacing the modulus in -a/b is NOT an i-root lift.
naive_I = -pow(b, -1, p*p) % (p*p)
assert (naive_I*naive_I+1) % (p*p) != 0

e = 1
while e < 8:
    e *= 2
    modulus = p**e
    I = (I-(I*I+1)*pow(2*I, -1, modulus)) % modulus
    assert (I*I+1) % modulus == 0
    value = 5*r*r-h*r+5-E-(h+10)*I
    r = (r-value*pow(10*r-h, -1, modulus)) % modulus
    assert (5*r*r-h*r+5-E-(h+10)*I) % modulus == 0

pe = p**8
G = power(pi, 8)
assert G[0]*G[0]+G[1]*G[1] == pe
assert (G[0]+G[1]*I) % pe == 0
assert (G[0]+G[1]*I) % p == 0
assert (G[0]-G[1]*I) % p != 0

# Add only the actual integrality congruence y=0 mod10.
y = r+pe*((-r*pow(pe, -1, 10)) % 10)
assert y % 10 == 0 and y % pe == r
t, rem = divmod(5*y*y-h*y+5+3*h-E, 10)
assert rem == 0
P = (h-3*t, t)
Q = (P[0]+1, P[1]+3)
S = P[0]*P[0]+P[1]*P[1]
n = S+3*A+25*B
assert Q[0]*Q[0]+Q[1]*Q[1] == S+2*D == n-3**4-5**2
assert divides(G, Q)
assert not divides((pi[0], -pi[1]), Q)

# All nine powers are actual integral rotations and preserve primitivity.
seeds = set()
for k in range(9):
    g = power(pi, k)
    N = p**k
    u = ((g[0]*Q[0]+g[1]*Q[1])//N,
         (g[0]*Q[1]-g[1]*Q[0])//N)
    assert mul(u, g) == Q
    R = mul(u, (g[0], -g[1]))
    dx, dy = R[0]-P[0], R[1]-P[1]
    assert dx % 2 == dy % 2 == 1 and gcd(dx, dy) == 1
    assert R[0]*R[0]+R[1]*R[1] == S+2*D
    seeds.add((dx*dx+dy*dy)//2)
assert len(seeds) == 9

# The FULL eighth power has an actual base-6 axis address.
phi = (p-1)*p**7
j = (phi-4)//8
assert phi % 8 == 4
assert pow(6, 4*j+2, pe) == pe-1
s = 1 if j % 2 == 0 else -1
axis_root = pow(6, 2*j+1, pe)
assert (axis_root+s*I) % pe == 0 or (axis_root-s*I) % pe == 0

print('PASS: actual L=1 pi^8 divisor, 1->2->4->8 Hensel lift, 9 integral primitive switches')
print('PASS: naive -a/b mod p^2 is rejected; reversed prime does not divide the endpoint')
print('PASS: complete pi^8 has an actual base-6 axis address, certified by modular powers')
print('parameter bits', y.bit_length(), 'source K', S.bit_length()-1,
      'period bits', (10*pe).bit_length(), 'axis-index bits', j.bit_length())
