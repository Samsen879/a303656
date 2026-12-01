from fractions import Fraction

s, t = 3**1176 + 5**8, 3**2352 + 5**3536
assert (t-s) % 196 == 0
J = (t-s)//196
a, b, v = 1200991, 65016, 46761957961866
u, rem = divmod(J-b*v, a)
n = s+49*((u+a)**2+(v+b)**2)
assert rem == 0 and (u+a-191*(v+b)) % 629 == 0
assert n-t == 49*((u-a)**2+(v-b)**2) > 0
assert (n%216,n%343,n%43) == (71,341,20)

for ell, counts, numerators in (
    (11, (18,9),  (98,-1)),
    (17, (30,20), (254,84)),
    (37, (70,36), (1294,36)),
):
    F = [(x-J*pow(x,-1,ell)) % ell for x in range(1,ell)]
    N = tuple(sum((x-y-h)%ell == 0 for x in F for y in F)
              for h in (0,1))
    assert N == counts
    assert tuple(Fraction(ell*k-(ell-1)**2,ell) for k in N) == tuple(
        Fraction(z,ell) for z in numerators
    )
