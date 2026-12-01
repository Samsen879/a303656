from math import gcd, lcm

s = 3**1176 + 5**8
t = 3**2352 + 5**3536
assert (t-s) % 196 == 0
J = (t-s)//196
M, D, w = 1512*43, 17*37, 191
assert (w*w+1) % D == 0

for a, r, v, expected_gcd in [
    (30703, 71, 27860380002, 1),
    (1266007, 179, 40504103742312, 17),
]:
    b, Q = M, a*D
    assert gcd(a,D) == expected_gcd and gcd(J,Q) == 1
    residues = []
    for step in (0, M*a, M*lcm(a,D), M*Q):
        V = v+step
        u, rem = divmod(J-b*V, a)
        assert rem == 0
        m = (u+a)**2 + (V+b)**2
        n = s+49*m
        assert n-t == 49*((u-a)**2+(V-b)**2) > 0
        assert (n%216,n%343,n%43) == (r,341,20)
        gate = (u+a-w*(V+b)) % D == 0
        assert gate == (((b+a*w)*(V+a*w)-J) % Q == 0)
        residues.append(m%D)
    assert residues == ([0,372,0,0] if expected_gcd == 1
                        else [0,576,481,0])