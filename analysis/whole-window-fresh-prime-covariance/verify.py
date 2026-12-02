import sys
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import floor, isqrt
from pathlib import Path

stage = Path(__file__).resolve().parent/"pinned"
for name,digest in (
    ("EXTRA_BASE3_BAND.md","3f04ce5dabd0c6d712bee9b735d07e63bdc28ec7a006274ef0654bf58dd52068"),
    ("SIGNED_NEAR_LINEAR.md","f1aeb5c7dfb44f36f46db5c0d28263bc1be404bb23bd8e523a6c66fded149c40"),
    ("SIGNED_BONFERRONI_TRANSFER.md","85f4e9ad4a451710c07b9a84964b1e893f620bca28c5027bffc1bc12b6f4495c"),
    ("DENOMINATOR_PAIRS.md","5024937445beb1d186415fee9a396bdf0c219234d898308592a1810d893e24a6"),
):
    assert sha256((stage/name).read_bytes()).hexdigest()==digest

p,ell = 81944351,79000000
assert 2**26<p<2**27 and p%4==3 and p<2**29
assert all(p%d for d in range(2,isqrt(p)+1))
assert 24461==61*401 and pow(3,24461,p)==1
assert all(pow(3,24461//d,p)!=1 for d in (61,401))
assert pow(3,(p-1)//2,p)==pow(5,(p-1)//2,p)==1
a,b = F(p+1,p*p),F(1,p)
err = F(1,2**184)
assert a*(1-a)-b*(1-b)==F(p*p-2*p-1,p**4)
assert (a-err-b)*(1-a-err-b)>F(1,4*p*p)>F(1,2**56)

qbits = 52000027
assert 26*1979314+18<52000000
assert qbits+7<ell-600
assert 8+2*26+300+F(qbits-ell,2)<-295
assert 2*(F(1,2**292)+2*F(1,2**295))+F(1,2**295)<F(1,2**285)
assert 2+384928028<2**29 and 15230000+33<ell//4
assert ell+1<2**27 and 27-ell//2<-20
assert F(100,2**20)<F(1,1200) and F(25,6*200)==F(1,48)

X = F(457,4)
N = floor(2*X)-floor(X)
def powers(base):
    z=1
    while (4*z)**100<=X**99:
        yield z
        z*=base

P3,P5 = list(powers(3)),list(powers(5))
labels = [u+v for u,v in product(P3,P5)]
assert N==114 and labels.count(28)==2
rep = Counter()
for sigma in labels:
    assert floor(2*X-sigma)-floor(X-sigma)==N
    R=isqrt(floor(2*X-sigma))
    for u,v in product(range(-R,R+1),repeat=2):
        n=u*u+v*v+sigma
        if X<n<=2*X:
            rep[n%3]+=1
assert [rep[i] for i in range(3)]==[1796,1204,1264]
pY=F(rep[0],sum(rep.values()))
pU=F(sum(n%3==0 for n in range(floor(X)+1,floor(2*X)+1)),N)
assert (pY*(1-pY)-pU*(1-pU))/4==F(220585,40908816)

local=Counter((u*u+v*v)%3 for u,v in product(range(3),repeat=2))
J=[F(sum(local[(r-s)%3] for s in labels),3*len(labels)) for r in range(3)]
H=[F(4,3),F(5,6),F(5,6)]
D=[j-h for j,h in zip(J,H)]
assert D==[-F(1,12),F(0),F(1,12)]
assert sum(j*d for j,d in zip(J,D))/3==-F(1,108)

