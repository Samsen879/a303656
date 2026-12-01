from fractions import Fraction as Q
from hashlib import sha256
from math import gcd, lcm, prod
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

P,R,M,K,T = (src[k] for k in ("powring","R","M","K","T"))
B,L = 2017,507719240
dirs = [(10228,5576),(11252,3016),(11528,1676),(11596,1112)]
for A,C in dirs:
    n = A*A+C*C
    assert n == 135703760 and L*L == n*(100*B*B+11*n)

def raw(A,C,z,x,w):
    n,N = A*A+C*C,x*x+w*w
    n1 = 2*(A*x+C*w)
    e0,e1,e2 = 100*B*B+11*n,200*B*z+11*n1,100*z*z+18+11*N
    g1 = Q(n*e1+n1*e0,2*L)
    return N*e2-4,(n*e2+n1*e1+N*e0-g1*g1)/(2*L)

def red(a,q):
    a = Q(a)
    return a.numerator*pow(a.denominator,-1,q)%q

step = 2*M*T
E0 = 2*(R+M*K)
assert P(E0,B) == (1,0) and P(step,B) == (1809,1296)
assert P(1009*step,B) == (1,0)
need = [z for z in range(B) if ((9+50*z*z)**2+44)%B == 0]
assert need == [960,1057]
assert [(t,P(t*step,B)[1]) for t in range(1009)
        if P(t*step,B)[1] in need] == [(346,1057),(663,960)]

S = 1009*prod(p**20*(p*p-1) for p in (2,5,7,29,31))
E1 = E0+346*step
E = E1+1760575151*S*step
for p in (2,5,7,29,31):
    assert P(S*step,p**10) == (1,0)
assert P(S*step,B**2) == (1,1020602)
for i,p,c in src["rows"]:
    z = P(E,p*p)[1]
    assert ((10*i-4)*z*z+i*i+i-1)%(p*p) == p*c
z = P(E,4259**2)[1]
assert (2*(500*z**4+180*z*z)+73)%4259**2 == 4259*4017

A,C = dirs[1]
x,w = 3958373336118539342081564437505,3911112059225496106263359515654
H = 2**8*5**6*7**4*29**4*31**4*B**4
D = 116*217**3
det = abs(A*w-C*x)
assert det and gcd(x,w) == 1 and x%5 == 0 and (x*x+w*w)%20 == 1
# Actual coordinates are (x,w)+(A,C)*(Z-z0)/B.
# Z-z0 is a multiple of B*j, so these reads also verify that pair.
j = lcm(D*H,det)
z0 = P(E,B*j)[1]
f,G = raw(A,C,z0,x,w)
assert G.denominator == 1 and G%5 == 0 and (f-G*G)%H == 0
assert (z0%B**4,f%B**4,G%B**4) == (3474941095931,6090419271101,15795386430402)
f0,G0 = raw(A,C,P(E1,B**2)[1],x,w)
assert red(f0-G0*G0,B**2) == 1034721
# Use the same actual coordinates at the extra digit.
f5,G5 = raw(A,C,P(E,B**5)[1],x,w)
# If reading the affine pair too, its shift is frozen one digit deeper.
assert red(f5-G5*G5,B**5)//B**4 == 342
z6=P(E,B**6)[1]
assert (z6-z0)%B==0
q5=((z6-z0)//B) % B**5
f5,G5=raw(A,C,z6,x+A*q5,w+C*q5)
assert red(f5-G5*G5,B**5)//B**4 == 342

def v29(n):
    assert n
    k = 0
    while n%29 == 0:
        n //= 29
        k += 1
    return k

z = P(E,29**6)[1]
for A,C in (dirs[0],*dirs[2:]):
    vals = []
    for a in (1,29,0):
        x = 10*((a-C)*pow(10*A,-1,29**2)%29**2)
        f,G = raw(A,C,z,x,1)
        vals.append(v29(G.numerator)-v29(G.denominator))
        if a == 0:
            assert red(G,29) == 0 and f%29 == 25
    assert vals == [-3,-1,1]
print("three slope families excluded; protected 2017^4 pass; next digit 342")
for aa in (0,1,2):
    mod=B**(aa+2)
    z,z2=(P(i,mod)[1] for i in (E,E+B**aa*S*step))
    assert (z2-z)%(B**(aa+1))==0 and (z2-z)//B**(aa+1)%B==1325
    A,C=dirs[1]
    f,G=raw(A,C,z,3958373336118539342081564437505,3911112059225496106263359515654)
    ff,GG=raw(A,C,z2,3958373336118539342081564437505,3911112059225496106263359515654)
    ri=red(ff-GG*GG-f+G*G,mod)
    assert ri==1934*B**(aa+1)
