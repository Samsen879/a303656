from math import gcd

s, t = 3**1176 + 5**8, 3**2352 + 5**3536
assert (t-s) % 196 == 0
J = (t-s)//196
M, D, w = 65016, 629, 191
a, b, d = 1591087, 195048, 5*13*41
g, m0 = gcd(a,d), M*d
Q = a*g*D
assert g == 41 and gcd(a,M*J*D) == 1
assert (w*w+1)%D == 0 and gcd(M*d,Q) == g

targets = []
for v, flags in (
    (61901373135042,   (False,False,False)),
    (1233118257637266, (True, False,True)),
):
    u, rem = divmod(J-b*v,a)
    n = s+49*((u+a)**2+(v+b)**2)
    assert rem == 0 and (u+a-w*(v+b))%D == 0
    assert n-t == 49*((u-a)**2+(v-b)**2) > 0
    assert (n%216,n%343,n%43) == (71,341,20)
    assert tuple(
        (u+a-r*(v+b))%ell == 0 or (u-a-r*(v-b))%ell == 0
        for ell,r in ((5,2),(13,5),(41,9))
    ) == flags

    b0,u0,v0 = b%m0,u%m0,v%m0
    def lifted_rhs(u_address):
        Jg = J-a*u_address+a*w*(b0+v0)+a*a*w*w
        return J+a*D*((Jg-J)//a*pow(D,-1,g)%g)

    product = (b+a*w)*(v+a*w)
    assert gcd(lifted_rhs(u0),Q) == 1
    assert (product-lifted_rhs(u0))%Q == 0
    # Keep the low class and other small primes; change the 41-read.
    assert (product-lifted_rhs(u0+M*(d//g)))%Q != 0
    targets.append(n)

lo, hi = min(targets)-1, max(targets)
assert all(lo < n <= hi for n in targets)
