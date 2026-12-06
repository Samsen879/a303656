from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from math import gcd, isqrt
R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
K=19059321475261936011424447850491342103772576551277721903480072872874955270941495614096873862985384048324350762802
T=6192353070793181189928967510086883671371208793715523321497666744059419239241382467842698496838640840677702335167894143287983
frozen_rows=[[1,83,57],[2,17923,14280],[3,11,1],[4,19,1],[5,2243,480],[6,439,337],[7,11,5],[8,71,1],[9,79,7],[10,839,368],[11,131,1],[12,31,5],[13,3011,808],[14,11,8],[15,1447,417],[16,271,1],[17,1543,1387],[18,11,9],[19,379,1],[20,419,1],[21,2083,1542],[22,2203,102],[23,19,10],[24,151,69],[25,11,4],[26,739,189],[27,4007,3473],[28,2179,2051],[29,11,2],[30,1879,330],[31,991,1],[32,547,431],[33,19,2],[34,2011,1621],[35,463,123],[36,4243,2749],[37,1187,419],[38,1459,185],[39,1423,969],[40,11,6],[41,1747,1124],[42,2539,1014],[43,31,30],[44,107,42],[45,1451,138],[46,479,144],[47,11,7],[48,107,28]]
def powring(e,q,d=250,b=(39480499,2496966)):
    def mul(a,b):
        x,y=a;z,w=b
        return (x*z+d*y*w)%q,(x*w+y*z)%q
    z=(1,0)
    while e:
        if e&1: z=mul(z,b)
        b=mul(b,b); e//=2
    return z

pell=powring
E,S = 2*(R+M*K),2*M*T
W = lambda z: 100*z**4+36*z*z+5
u,z = 1,0
for _ in range(8):
    u,z = 39480499*u+250*2496966*z,2496966*u+39480499*z
m = W(z)
a,b = m,pow(2,(m-1)//4,m)
assert (b*b+1)%m == 0
while b*b > m:
    a,b = b,a%b
x,y = b,isqrt(m-b*b)
assert x*x+y*y == m and m.bit_length() == 827
A,B = -4*z*z-2,6*z*z+1
r = -A*pow(B,-1,m)%m
assert (r*r-r+3)%m == 0

def ip(u,v):
    a,b,c,d = u
    e,f,g,h = v
    return a*e+c*g+3*(b*f+d*h)+Q(a*f+b*e+c*h+d*g,2)

def gs(rows):
    ort,mu,ss = [],[],[]
    for v in rows:
        row = [ip(v,o)/s for o,s in zip(ort,ss)]
        o = [x-sum(t*a[j] for t,a in zip(row,ort)) for j,x in enumerate(v)]
        ort.append(o)
        mu.append(row)
        ss.append(ip(o,o))
    return mu,ss

rows = [[x,0,y,0],[-y,0,x,0],[-r,1,0,0],[0,0,-r,1]]
i = 1
while i < 4:
    mu,ss = gs(rows)
    for j in range(i-1,-1,-1):
        q = round(mu[i][j])
        if q:
            rows[i] = [a-q*b for a,b in zip(rows[i],rows[j])]
            mu,ss = gs(rows)
    if ss[i] >= (Q(3,4)-mu[i][i-1]**2)*ss[i-1]:
        i += 1
    else:
        rows[i],rows[i-1] = rows[i-1],rows[i]
        i = max(1,i-1)

def relative(v):
    a,b,c,d = v
    return a*a+c*c-3*(b*b+d*d),2*(a*b+c*d)+b*b+d*d

for ks in product(range(-2,3),repeat=4):  # enough for this fixture
    v = [sum(k*r[j] for k,r in zip(ks,rows)) for j in range(4)]
    if relative(v) == (A,B):
        break
else:
    raise AssertionError("Relative reconstruction failed")

assert (m+1)%5 == 0
n = (m+1)//5
assert E%64 == S%64 == 0
assert pell(n,m) == (1,0) and gcd(S,n) == 78 and E%78 == 30
assert (8+4*n)%64 == 0 and W(pell(8+4*n,m)[1])%m == 0
k = n//78
u,_ = pell(30*k,m)
C = (4*u*u-2)%m

def mul(a,b):
    x,y = a
    z,t = b
    return (x*z-49284*y*t)%m,(x*t+y*z-356*y*t)%m

def sub(a,b):
    return tuple((x-y)%m for x,y in zip(a,b))

a,b = (2,0),(0,1)
for bit in bin(k)[2:]:
    aa = sub(mul(a,a),(2,0))
    ab = sub(mul(a,b),(0,1))
    bb = sub(mul(b,b),(2,0))
    a,b = (aa,ab) if bit == "0" else (ab,bb)
a,b = sub(a,(C,0))
N = (a*a-356*a*b+49284*b*b)%m
assert gcd(N,m) == 1
assert sha256(str(N).encode()).hexdigest() == (
    "50d485993590a07fde59f0a21acd4ed2fcac7837be0a22c1e3e847984c1c22fd")

e = E+205*S
assert W(pell(e,1439**2)[1])%(1439**2) == 276*1439
for j,p,c in frozen_rows:
    z = pell(e,p*p)[1]
    assert ((10*j-4)*z*z+j*j+j-1)%(p*p) == p*c
z = pell(e,4259**2)[1]
assert (2*(500*z**4+180*z*z)+73)%4259**2 == 4259*4017
print("Relative coordinates recovered; factor transfer blocked on all frozen phases.")
