"""Exact arithmetic controls for the Wave 124 analytic audit."""
from collections import Counter
from fractions import Fraction as F
from json import loads
from pathlib import Path
from math import gcd

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def exponent(base,modulus):
    power, e = 1%modulus,0
    seen={}
    while power not in seen:
        seen[power]=e
        e+=1
        power=base*power%modulus
    seq=tuple(seen)
    return seq[:seen[power]], seq[seen[power]:]

def powers(base,bound):
    p=1
    while p<=bound:
        yield p
        p*=base

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))/len(a)

X=F(65537,2)
q=840
labels=[a+b for a in powers(3,2*X) for b in powers(5,2*X)]
labels=[s for s in labels if s<=2*X]
assert len(labels)==76 and len(set(labels))==75
ds=divisors(q)
primitive={}
for d in ds:
    p3,k3=exponent(3,d)
    p5,k5=exponent(5,d)
    nu_counts=Counter((a*a+b*b)%d for a in range(d) for b in range(d))
    nu=[F(nu_counts[i],d) for i in range(d)]
    w=Counter()
    for s in labels:
        length=max(0,2*X-s)-max(0,X-s)
        w[s%d]+=length/X
    phase=Counter((a+b)%d for a in k3 for b in k5)
    p=[F(phase[i],len(k3)*len(k5)) for i in range(d)]
    assert sum(v*v for v in p)<=F(1,len(k3))
    assert sum(v*v for v in p)<=F(1,len(k5))
    j=[sum(v*nu[(t-i)%d] for i,v in w.items()) for t in range(d)]
    h=[sum(v*nu[(t-i)%d] for i,v in enumerate(p) if v) for t in range(d)]
    full=(dot(j,h),dot(h,h))
    primitive[d]=tuple(value-sum(primitive[f][i] for f in primitive if d%f==0)
                       for i,value in enumerate(full))
assert full==tuple(sum(primitive[d][i] for d in ds) for i in range(2))

target=(F(612338569,7864440),F(107,96))
cuts=[]
for u in range(1,81):
    low=[d for d in ds if max(len(exponent(3,d)[1]),len(exponent(5,d)[1]))<=u]
    moment=tuple(sum(primitive[d][i] for d in low) for i in range(2))
    if moment==target:
        cuts.append(u)
assert cuts
assert tuple(full[i]-target[i] for i in range(2))==(F(789828229,6502908825),F(2131,1190700))
print("1592 actual 76-occurrence (75 distinct) mixed conductor decomposition; matching order cutoffs",cuts)

# Joint whole-modulus labels can differ from marginal CRT products.
def label_law(modulus):
    a=exponent(3,modulus)[1]
    b=exponent(5,modulus)[1]
    counts=Counter((x+y)%modulus for x in a for y in b)
    return [F(counts[i],len(a)*len(b)) for i in range(modulus)]
assert any(z!=label_law(7)[i%7]*label_law(13)[i%13] for i,z in enumerate(label_law(91)))

# Parallel constant derivations: sharpened independent raw and mixed ledger.
# Geometric expectations on complete divisor boxes are capped by infinite moments.
m1=F(1,2)+F(1,4)
m2=F(4,4)+F(6,16)+2*F(1,2)*F(1,4)
assert (m1,m2)==(F(3,4),F(13,8))
raw_low=24*13*(16+8*m1+45)
raw_high_box=2*24*16*2*13
raw_rough=24*16*2*13
assert raw_low<130000 and raw_high_box+raw_rough+130000<160000
assert 384*2*53<41000
assert 4*32*(32+16*m1+21)==8320
assert 4*(8+F(3,2))*2*53<4100
assert 8320+4096<12500
assert 4*32*(53**2+32*53*m1+256*m2)<900000
assert 4*(32+2)*2*53==14416

# Stop powers are compared by exponents, with no expansion of Q or X.
w=3*2**364
u=2**448
c=2**1279
assert 16*40000+F(8,5)*(w+w*(w+1)//2)<2*w*w
assert 2*w*w<2**733
assert 217*144>0
# Use log(2)<7/10 (Taylor lower bound on exp(7/10)).
assert sum(F(7,10)**i/f for i,f in enumerate((1,1,2,6,24)))>2
budget=F(18480,c)+F(160000*u,c)*(1+2*1279*F(7,10))
budget+=F(25000*w*u,c)+F(50000,u)*(5+2*448*F(7,10))
assert budget<F(1,2**421)
logD=10*2**257
assert 100+logD-2**1275< -421
assert 7+4*w*w-2**1279< -421
assert 6+6*w*w-2**1280< -421
assert budget+3*F(1,2**421)<F(1,2**400)
assert 2*w*w+217-2**1280< -60

rows=loads(Path("sources/1592/slice-totals.json").read_text())
assert [(r["slice"],r["addresses"]) for r in rows]==[(i,3220063) for i in range(216)]
v=[int(r["score"]) for r in rows]
assert [r for r,x in enumerate(v) if x==max(v)]==[71,179]
den=3220063*10**15
eps=F(1,10**18)
rho=F(243,250)
B=217*(F(11,10)*216)**2
e=3107461996*eps
old_rhs=(27*B*144*(F(315*372,w)+F(1,2**400)))**8*w**5
assert (e-eps)**24<old_rhs<e**24
per_slice=[F(x,den)+eps+e*(rho if i%2 else 1) for i,x in enumerate(v)]
round_up=lambda x:-(-x.numerator*10**18//x.denominator)
assert tuple(map(round_up,(max(per_slice[::2]),max(per_slice[1::2]),sum(per_slice)/216+eps))) == (
    225004953862798,226889986320740,224205091256709)
print("1592 exact raw/mixed constants, retained error budget and all 216 class scores")
