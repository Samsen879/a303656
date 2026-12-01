from fractions import Fraction as Q
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
from runpy import run_path

root = Path(__file__).resolve().parent
for name, digest in [
    ("verify_nine.py", "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"),
    ("verify_frozen.py", "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"),
]:
    path = root / name
    assert sha256(path.read_bytes()).hexdigest() == digest
    src = run_path(str(path))

pell,R,M,K,T = (src[k] for k in ("powring","R","M","K","T"))
E0, step = 2*(R+M*K), 2*M*T
assert pell(E0,841)[1] == 319 and pell(step,841) == (1,0)
P = lambda y: 11*y**4+18*y*y-4
assert [y for y in range(841) if P(y)%841 == 0] == [399,442]

B,D = 2017,116*217**3
S = 1009*prod(p**20*(p*p-1) for p in (2,5,7,29,31))
E = E0+(346+1760575151*S)*step
H = 2**8*5**6*7**4*29**4*31**4*B**4
z = pell(E,D*H)[1]
x,w = 3958373336118539342081564437505,3911112059225496106263359515654

def read(x,w):
    N = x*x+w*w
    assert gcd(x,w) == 1 and x%5 == 0 and N%20 == 1
    y,j = Q(97*x+26*w-580*z,217),Q(97*w-26*x,58)
    m = (18+11*y*y-j*j)/217
    # Direct coefficient match from the original quartic.
    A,C,L = 11252,3016,507719240
    n,n1 = A*A+C*C,2*(A*x+C*w)
    e0,e1,e2 = 100*B*B+11*n,200*B*z+11*n1,100*z*z+18+11*N
    g1 = Q(n*e1+n1*e0,2*L)
    G = (n*e2+n1*e1+N*e0-g1*g1)/(2*L)
    assert all(a.denominator == 1 for a in (G,y,j,m))
    d1,d2 = 29*m,29*m-20*y*z
    err = N*e2-4-G*G
    assert err == P(y)-d1*d2
    return err,(y%841,m%29,(d2/29)%29)

e,r = read(x,w)
assert e%H == 0 and r == (442,17,14)
e,r = read(x+20*D*B**4*w,w)
assert e%B**4 == 0 and e%841 == 116 and r[0] == 761

for i,p,c in src["rows"]:
    zp = pell(E,p*p)[1]
    assert ((10*i-4)*zp*zp+i*i+i-1)%(p*p) == p*c
zp = pell(E,4259**2)[1]
assert (2*(500*zp**4+180*zp*zp)+73)%4259**2 == 4259*4017
print("29² control: pass and 116; protected rows and e73 pass")
assert ((Q(11)+Q(18,399**2))/20)**2 < Q(14,25)**2*(1-Q(4,399))
assert 97*11252+26*3016==2017*580
