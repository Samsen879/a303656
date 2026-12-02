"""Independent normalization budgets, all-slice caps, and height model."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from json import loads
from math import gcd, isqrt, lcm, prod
from pathlib import Path

# Prime-factor floor from a sieve, independent of the frozen trial division.
primes=bytearray(b'\1')*40001
primes[:2]=b'\0\0'
for p in range(2,isqrt(40000)+1):
    if primes[p]:
        primes[p*p:40001:p]=bytes(1+(40000-p*p)//p)
inert=[p for p in range(7,40001,4) if primes[p]]
assert len(inert)==2116
assert prod(F(p-1,p) for p in inert)<F(13,32)
w=2**140
log2=F(25,36)
L=(2+2*140)*log2
assert F(15,8)*L<368 and F(5,8)*L*F(13,32)<50
assert (3+1/F(w))*F(15,16)*(2+L)+F(1,2**300)<557
assert 400*400*2**300<3**400
assert lcm(*range(1,40001))%(64*27)==0
assert (w&-w).bit_length()-1==140
# Small analogues of the LCM v2 calculation, including the lower-panel effect.
for n in range(1,9):
    w0=2**n
    q0=lcm(*range(1,25),3**w0,*(3**j-1 for j in range(1,w0+1)))
    assert (q0&-q0).bit_length()-1==max(4,n+2)
assert 9*2**448>2**451

# Full-rectangle b=N_labels/M_X uses b-1<=9/C and b^2-1<=45/C.
# This is the direct normalization bill before optimizing or using Haar.
expected_first=F(3,4)
expected_second=F(13,8)
raw_low_coefficient=24*13*(16+8*expected_first+45)
raw_finite_high=2*24*16*2*13
raw_rough=24*16*2*13
assert raw_low_coefficient==20904
assert raw_low_coefficient+raw_finite_high+raw_rough<160000
assert 384*106<41000
assert 21==9+12
# S-weighted high and low Fourier components, independently combined.
assert 4*(32+16*expected_first+21)+2*64<400
assert 4*(53**2+32*53*expected_first+16**2*expected_second)<30000
assert 4*(8+F(3,2))*106==4028
assert 4*(32+2)*106==14416
assert 41000+2*4028<50000

s=328
C,x=2**(s-1),2**s
qlog=2*w*w
assert 16*40000+F(8,5)*(w+w*(w+1)//2)<qlog
U0=2**160
raw=F(18480,C)+F(160000*U0,C)*(1+2*(s-1)*log2)
raw+=F(800*368*U0,C)+F(50000,U0)*(5+2*160*log2)
assert max(100+10*2**257-x//32,7+2*qlog-x//2,6+3*qlog-x)<-200
assert raw+3*F(1,2**200)<F(1,2**135)
U=2**218
first=F(30000*368*U*U,C*C)+F(14416,U)*(5+2*218*log2)+F(512*368,C)
assert first<F(1,2**192)
assert max(10+qlog-x//2,10+2*qlog-x)<-200
assert 217*(F(1,2**96)+2*F(1,2**200))<F(1,2**88)
assert qlog+217-x<-60
A=2*F(11,10)*216*50
D=217*(F(557,w)+F(1,2**135))
t=F(1,2**45)
delta=F(35,10**11)
assert A*t/3+D/t**2+2*F(1,2**88)/t<delta
rows=loads(Path("sources/1592/slice-totals.json").read_text())
assert [(r["slice"],r["addresses"]) for r in rows]==[(i,3220063) for i in range(216)]
scores=[int(r["score"]) for r in rows]
assert sum(scores)==155940044968311763172
assert [i for i,v in enumerate(scores) if v==max(scores)]==[71,179]
den=3220063*10**15
eps=F(1,10**18)
caps=[F(v,den)+eps+delta for v in scores]
ceil18=lambda v:-(-v.numerator*10**18//v.denominator)
assert tuple(map(ceil18,(max(caps[::2]),max(caps[1::2]),sum(caps)/216+eps)))==(
    225002196400802,226887315867680,224202377299180)
print("1629 Euler floor, finite normalization constants, both order cuts, and 216 caps")

# Independent native entering-height check by translation covariance.
X,q=F(65,2),144
tags=[3**c+5**d for c,d in product(range(5),range(4)) if 3**c+5**d<=2*X]
assert (len(tags),tags.count(28))==(12,2)
kernel=Counter((a*a+b*b)%q for a,b in product(range(q),repeat=2))
kernel=[F(kernel[i],q) for i in range(q)]
cov=[sum(kernel[i]*kernel[(i+h)%q] for i in range(q))/q for h in range(q)]
length=lambda s:max(0,2*X-max(X,s))/X
pair=sum(length(max(s,t))*cov[(s-t)%q] for s,t in product(tags,repeat=2))
diag=sum(length(s)*cov[0] for s in tags for t in tags if s==t)
mean2=sum(length(s)*length(t)*cov[(s-t)%q] for s,t in product(tags,repeat=2))
assert (pair,diag,pair-diag,mean2,pair-mean2)==(
    F(485941,3510),F(7595,234),F(186008,1755),F(6284641,45630),F(5432,7605))
assert F(3,2)*35*(3+2*log2)<240
# Omitted b/j partition constants, including normalization b^2<=16.
assert 8*16==128 and 8*32+8*16*2==512
assert 4*16*240==15360 and 4*32+4*16*2==256
assert 2**265<320*2**257<2**266
print("1632 independent covariance height variance and omitted b/j constants")
