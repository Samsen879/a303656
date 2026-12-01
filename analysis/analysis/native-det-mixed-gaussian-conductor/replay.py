from math import gcd

s, t = 3**1176 + 5**8, 3**2352 + 5**3536
assert (t-s) % 196 == 0
J = (t-s)//196
a, b, v, f, M = 1200991, 65016, 46761957961866, 11, 65016
p, q, w = 17, 37, 191
D = p*q
assert (w*w+1)%D == 0 and gcd(a*M*J,D) == 1
u, rem = divmod(J-b*v, a)
n = s+49*((u+a)**2+(v+b)**2)
assert rem == 0 and (u+a-w*(v+b))%D == 0
assert n-t == 49*((u-a)**2+(v-b)**2) > 0
assert (n%216,n%343,n%43) == (71,341,20)

i, j, k0 = 2, 8, 238771
Delta = f*M*(i*q+j*p)-k0*D
assert Delta == 1 and gcd(k0,f) == 1
for B, G, flags, multiplier in (
    (-22, 10, (True, True), 576),
    (-22, 27, (True, False), -16),
    (-22, 11, (False, False), 1),
):
    U, V = Delta-B, G  # e=j0=1
    hit = tuple((U-w*V)%ell == 0 for ell in (p,q))
    assert hit == flags
    assert (p*hit[0]-1)*(q*hit[1]-1) == multiplier
assert 23**2+10**2 == D
