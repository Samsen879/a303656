C,U,W = 20186395111860173428050,696150,156026934144900
K = C-U*(127*103*131*151+1)//2

def labels(m):
    return ((pow(3,K+U,m)+pow(5,U,m))%m,
            (pow(3,K,m)+pow(5,U+W,m))%m)

assert labels(16) == (2,10)              # L^2 = 6 mod 8; eta integral
h1,h2 = labels(243)
assert (h2-h1)%243 == 81                # v3(eta) = 4
assert 0<K<K+U<C and C//2>U+W          # h_i < 2*X0^2
assert 5**8 > 16*3**8 and C//2>=8      # Y > 16*X0
print("PASS native frozen residues and height")
from fractions import Fraction as F
from itertools import product

# The real frozen countercontrol can be replayed without approximating L.
for x,y,u,v,z,w in product(range(1,4),repeat=6):
    h1,h2=u*u+z*z,v*v+w*w
    L2,eta=F(h1+h2,2),F(h2-h1,4)
    n0=v*v*(x*x*L2+eta*eta)
    n1=v*v*(x*x*y*y+(x*x+eta)**2)
    n2=v*v*(x*x*y*y+(x*x-eta)**2)
    assert n1-n0==v*v*x*x*(y*y+x*x-h1)
    assert n2-n0==v*v*x*x*(y*y+x*x-h2)

# Check the quartic-to-rank-two coefficient formulas across rational samples.
for a,b,u,v,t in product(range(1,5),range(1,5),range(-2,3),range(-2,3),range(-2,3)):
    gamma2=4*a*b
    g=v*v-u*u
    raw=(b*b*g*g,0,2*a*b*g-gamma2*(t*t-u*u),2*gamma2*t,a*a-gamma2)
    compact=(b*b*g*g,0,2*a*b*(u*u+v*v)-gamma2*t*t,2*gamma2*t,a*a-gamma2)
    assert raw==compact
    for L in [-2,1,3]:
        assert sum(c*L**i for i,c in enumerate(compact)) == (a*L*L+b*g)**2-gamma2*L*L*((L-t)**2-u*u)
print("PASS frozen identities and exact rank-forcing coefficient formula")
