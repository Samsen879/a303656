"""Independent low-tail, finite window, and spectral-antichain controls."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, groupby
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
SPECTRAL = ROOT / "sources/2488/frontier.cpp"


def log_bounds(x):
    x = F(x)
    e = x.numerator.bit_length()-x.denominator.bit_length()
    if x < F(2)**e:
        e -= 1
    assert e >= 0

    def series(y):
        t = (y-1)/(y+1)
        s = 2*sum(t**k/k for k in range(1,49,2))
        return s,s+2*t**49/(49*(1-t*t))

    lo,hi=series(x/F(2)**e)
    l,u=series(F(2))
    return lo+e*l,hi+e*u


def least_factors(n):
    table=list(range(n+1))
    for p in range(2,isqrt(n)+1):
        if table[p]==p:
            for j in range(p*p,n+1,p):
                if table[j]==j:
                    table[j]=p
    return table


factors=least_factors(35801)


def valuation(n,p):
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e


def order_at_prime(b,p):
    k = seq = p-1
    while seq>1:
        q=factors[seq]
        while seq%q==0:
            seq//=q
        while k%q==0 and pow(b,k//q,p)==1:
            k//=q
    return k


def lift(b,p):
    k=order_at_prime(b,p)
    v=1
    while pow(b,k,p**(v+1))==1:
        v+=1
    return k,v


Z,H3,H5=2**48,3900**2,2300**2
P=[p for p in range(7,35802,4) if factors[p]==p]
assert len(P)==1913
clocks={b:{p:lift(b,p) for p in P} for b in (3,5)}
assert [(p,k,e) for p,(k,e) in clocks[3].items() if e>1]==[(11,5,2)]
assert [(p,k,e) for p,(k,e) in clocks[5].items() if e>1]==[(20771,10385,2)]
assert pow(3,5,121)==1 and pow(3,5,1331)!=1
assert all(k>=3 for k,e in clocks[3].values())
for n,w in enumerate((1,2,2,4,8,16,32),start=1):
    q=2**n
    assert pow(3,w,q)==1 and (w==1 or pow(3,w//2,q)!=1)
for v in range(1,9):
    assert pow(5,2*3**(v-1),3**v)==1
    assert pow(5,3**(v-1),3**v)!=1
    assert v==1 or pow(5,2*3**(v-2),3**v)!=1
for v in (1,2,3):
    assert F(41,25)<F(4,2**v)*(F(6,5)*v*F(69,100)+F(8,5))


def first_missing(p):
    e=1
    while p**e<=Z:
        e+=1
    return e


for p in [5,17,*P]:
    for b,h in ((3,H3),(5,H5)):
        if p==b:
            continue
        k,v=clocks[b][p] if p in P else lift(b,p)
        n=first_missing(p)
        assert k*p**max(0,n-v)>h
assert 2**(first_missing(2)-2)>max(H3,H5)
assert 2*3**(first_missing(3)-1)>H5
assert (first_missing(5)-1,first_missing(17)-1)==(20,11)
assert (first_missing(2)-1,first_missing(3)-1)==(48,30)

grid=10**48
def rounded_sum(xs):
    return F(sum((grid*x).__ceil__() for x in xs),grid)


def row(p,n,weight,logp):
    r=F(1,p*p)
    a=F(6,5)*logp
    return weight*r**n*((a*n+F(8,5))/(1-r)+a*r/(1-r)**2)


def cofactor(p):
    k,v=clocks[3][p]
    return F(p**v,k)

lead = rounded_sum(cofactor(p)/(1-F(1,p*p)) for p in P)
remainder = rounded_sum(cofactor(p)*F(1,p*p)/(1-F(1,p*p))**2 for p in P)
assert lead<12426 and remainder<F(1,4)
# Uniform-in-Z geometric estimate when N=floor(log_p Z)+1.
odd=(F(6,5)*12426,F(74,5)*12426+F(66,20))
r=F(1,4)
two=(F(4)*F(6,5)/(1-r),
     F(4)*((F(6,5)*F(7,10)+F(8,5))/(1-r)+F(6,5)*F(7,10)*r/(1-r)**2))
three=(F(0),F(3,2)*F(41,25)*F(9,8))
assert two==(F(32,5),F(1088,75)) and three==(F(0),F(1107,400))
g=tuple(F(9,2)*o+6*d+3*t for o,d,t in zip(odd,two,three))
v=tuple(24*o+36*d+16*t for o,d,t in zip(odd,two,three))
assert g==(F(335694,5),F(331072717,400))
assert v==(F(1790496,5),F(110359023,25))
assert all(x<y for x,y in zip(g,(67200,828000)))
assert all(x<y for x,y in zip(v,(360000,4500000)))

odd_here=rounded_sum(row(p,first_missing(p),cofactor(p),F(11)) for p in P)
two_here=row(2,first_missing(2),F(4),F(7,10))
three_here=three[1]/3**(2*first_missing(3))
cg=Z*Z*(F(9,2)*odd_here+6*two_here+3*three_here)
cv=Z*Z*(24*odd_here+36*two_here+16*three_here)
assert cg<45446 and cv<242608

def cycle(b,m):
    x,seen=1,{}
    while x not in seen:
        seen[x]=len(seen)
        x=x*b%m
    return tuple(seen)[seen[x]:]


def collision(m):
    a,b=cycle(3,m),cycle(5,m)
    s=Counter((x+y)%m for x in a for y in b)
    return F(sum(x*x for x in s.values()),(len(a)*len(b))**2)


assert (collision(15),collision(63),collision(77))==(F(1,8),F(1,36),F(403,27000))
assert lcm(len(cycle(3,7)),len(cycle(3,11)))==30
print("actual orders",len(P),"11 depths 1,2,3:",*(len(cycle(3,11**n)) for n in (1,2,3)),
      "retained 2,3,5,17",*(first_missing(p)-1 for p in (2,3,5,17)))
print("global marked Gaussian/correlation affine coefficients",g,v)
print("direct Z^2 Gaussian and pi^2 Z^2 correlation ceilings",cg.__ceil__(),cv.__ceil__())
print("native collision controls",*(collision(m) for m in (15,63,77)))

lo2,hi2=log_bounds(2)
lo,hi=48*lo2,48*hi2
assert 32<33<lo<hi<34
assert F(2,840*33)+F(5,Z)<F(1,10000)
assert F(1,1152)-F(1,840*33)>0
assert F(10001,10000)+35*(F(1,2**24)+F(60,2**32))<F(1001,1000)
assert F(891,1850)*(2-lo)+F(89,375)*lo<0
assert F(15,37)*F(8*10**9,8*10**9-1)*(F(297,250)+F(86,125*22))*F(10003,10000)<F(1,2)
C=F(693147,10**6)*2**50
c=F(99,100)*C
K=F(167,500)*H3**2+F(49,100)*H5**2
slack=C/2-F(1001,1000)*Z-K-230*hi2
assert slack>17*10**12 and c>=2**49 and c>2*hi+140 and c*c>9*Z
assert F(621,1000)*c>Z and 2**37>4*60011+400
assert K/((Z-1)*lo)<F(1,100)
assert K/(Z*lo)<F(47,500)
assert isqrt(2**96)==Z and 2**24<2**28<Z<2**50
assert F(1914)*F(3,8)+4<1000
for b,floor,pad in ((3,F(91,100),4),(5,F(621,1000),2)):
    assert (floor*c+pad)*log_bounds(b)[1]+2*hi2<c
d7=(1+F(20*37**2,9*2**49))*(32+F(240,2**49))*F(50,27)*F(50,157)**2
assert d7<F(61,10)
t=F(41600,45074619)
assert 10*(1+F(1,10**18))*F(1,2**220)*(1/t**2+128/t)<F(1,10**18)
assert 2*128**2*F(1,2**357)+F(2,2**256)<F(1,10**18)
tags=tuple((v**32).bit_length()-1 for v in ((Z-1)//2,H3,H5))
assert all(a<=b for a,b in zip(tags,(1887,960,904)))
for X in map(F,("101","401/4","403/4","1000003/8","1189/8","10401/2")):
    N=(2*X).__floor__()-X.__floor__()
    labels=[3**u+5**v for u in range(4) for v in range(3)]
    assert labels.count(28)==2 and abs(X-N)<=F(1,2)
    for s in labels:
        assert (2*X-s).__floor__()-(X-s).__floor__()==N
print("lattice slack floor",int(slack),"Euler inflation upper millionths",
      (10**6*K/((Z-1)*lo)).__ceil__(),"terminal mass upper millionths",
      (10**6*K/(Z*lo)).__ceil__(),"reservoir tags",tags,"real shifted floors pass")

# Independent exact support census via divisor products and graph degrees.
E,S=map(int,re.findall(r'const Z [ES]\("([0-9]+)"',SPECTRAL.read_text()))
g=gcd(E,S)
C=S//(657*g)
d=C//275
assert g==600836544 and S==657*g*C and C==275*d and gcd(d,330)==1
primes={p for p in range(2,17924) if factors[p]==p and d%p==0}
assert len(primes)==89 and prod(primes)==d and sorted(primes)[:3]==[13,17,29]
assert 8640*d-1>2**767 and 180*d>17923*2**746
H=5215595*d
assert 6*15*g*d==10368*H and gcd(275,6)==1
assert [24*log_bounds(223)[1]/lo2+4<192,
        96*log_bounds(223)[1]/lo2+4<960,
        60*log_bounds(223)[1]/lo2+4<480,
        24*log_bounds(221)[0]/hi2-4>180] == [True]*4
all_sets=[]
for branch,cap in ((1,1365),(2,273),(0,546)):
    assert cap<13*17*29
    singles={p for p in primes if p<=cap}
    edges={tuple(sorted((p,q))) for p,q in combinations(singles,2) if p*q<=cap}
    deg=Counter(v for edge in edges for v in edge)
    cov={1,*singles,*(p*q for p,q in edges)}
    frontier={p for p in singles if p not in deg}|{p*q for p,q in edges}
    assert all(any(q%p==0 for q in frontier) for p in cov)
    for h in frontier:
        assert [v for v in cov if v%h==0]==[h]
    all_sets.append(cov)
    print("spectral branch",branch,cap,len(cov),len(frontier))
    receipt=ROOT / f"receipts/2488-frontier-{branch}.txt"
    if receipt.is_file():
        data=[tuple(map(int,line.split())) for line in receipt.read_text().splitlines()[1:]]
        assert {x[0] for x in data}==frontier
        assert len(data)==len(frontier) and all(bits<=2**18 and test==1 for _,bits,test in data)
x,y,z=all_sets
r1073={u for u in range(1,1074) if 1073%u==0}
r6409={u for u in range(1,6410) if 6409%u==0}
assert all(d%u==0 for u in r1073|r6409)
sizes=tuple(map(len,(x|r1073,y|r1073,z|r6409)))
assert sizes==(102,41,64)
D=2**89
assert 2*D*D-(D-64)*(2*D-143)==271*D-9152
assert d not in x|y|z|r1073|r6409
print("actual spectral factorization, 89 primes, merged sets",sizes,"all-top omitted")
