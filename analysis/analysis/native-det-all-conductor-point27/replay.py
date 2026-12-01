from fractions import Fraction

s, t = 3**1176 + 5**8, 3**2352 + 5**3536
assert (t-s) % 196 == 0
J = (t-s)//196
p, q, f, M, e, d, w = 17, 37, 11, 65016, 19, 13, 191
D, j0 = p*q, e*d
a, b, v = 309441847, 1235304, 329224770
gstar, bstar = a//f, b
assert J%d == gstar%j0 == bstar%(M*e) == 0
assert (J-b*v)%a == 120570131  # intermediate row, excluded in the full sum
assert (J-b*v+a*a-w*a*(v+b))%D == 0

Delta, k0 = 1, 238771
assert f*M*(2*q+8*p)-k0*D == Delta
U, V = 23*e*j0, 10*e*j0
B, G = e*Delta-U//j0, V//e
assert (U-w*V)%D == 0
cf = pow(D*M,-1,f)
bf = B*pow(D*M*e,-1,f)
for z in range(1,f):
    old = k0*pow(M,-1,f)*J*pow(z,-1,f) + bf*(z-bstar)
    new = cf*(z-J*pow(z,-1,f)-bstar)-23*cf*(z-bstar)
    assert (old-new)%f == 0

for ell in (p,q):
    c = pow(f*M*(D//ell),-1,ell)
    alpha = G*pow((D//ell)*M*j0,-1,ell)
    beta = B*pow(f*(D//ell)*M*e,-1,ell)
    for g in range(1,ell):
        for z in range(1,ell):
            b0 = z-f*w*g
            old = c*f*w*g-c*J*pow(z,-1,ell)
            old += alpha*(g-gstar)+beta*(b0-bstar)
            new = c*(z-J*pow(z,-1,ell)-bstar)
            new -= 23*c*(z-bstar)+alpha*gstar
            assert (old-new)%ell == 0

# Zero shift, beta=0. Orthogonality counts x=y or xy=-J.
hits = sum(
    (x-J*pow(x,-1,f)-y+J*pow(y,-1,f))%f == 0
    for x in range(1,f) for y in range(1,f)
)
fixed = sum((x*x+J)%f == 0 for x in range(1,f))
assert hits == 2*(f-1)-fixed
assert Fraction(f*hits-(f-1)**2, f) == Fraction(98,11)
