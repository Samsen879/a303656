"""Independent exact parity and native physical controls for Wave 284."""
from array import array
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt


def kernel(q):
    sq=Counter(x*x%q for x in range(q))
    out=Counter()
    for x,a in sq.items():
        for y,b in sq.items():
            out[(x+y)%q]+=a*b
    return [F(out[t],q) for t in range(q)]


def cycle(base,q,parity=False):
    seen={}
    x=1%q
    e=0
    while True:
        a=(x,e%2) if parity else x
        if a in seen:
            return tuple(seen)[seen[a]:]
        seen[a]=len(seen)
        x=x*base%q
        e+=1


def law(seq,twist=False):
    out=Counter()
    for v in seq:
        x,p=v if twist else (v,0)
        out[x]+=F((-1)**p,len(seq))
    return out


def conv(a,b,q):
    out=Counter()
    for x,u in a.items():
        for y,v in b.items():
            out[(x+y)%q]+=u*v
    return out


def eval_at(a,K,n):
    q=len(K)
    return sum(v*K[(n-s)%q] for s,v in a.items())


def diff(a,b):
    return {x:a.get(x,0)-b.get(x,0) for x in a.keys()|b.keys()}


def nrm(a):
    return sum(v*v for v in a.values())


def chi(x):
    return (0,1,-1,-1,1)[x%5]


def bweight(y,epsilon):
    return F(5,6)+F(y%5==0,6)-epsilon*F(chi(y),6)


K5=kernel(5)
assert K5==[F(9,5)]+[F(4,5)]*4
for e in (1,-1):
    assert [bweight(y,e) for y in range(5)].count(F(2,3))==2
    assert sum(bweight(y,e) for y in range(5))/5==F(13,15)
    pairing=[sum(bweight(y,e)*K5[(y-s)%5] for y in range(5))/5 for s in range(5)]
    assert pairing==[F(43,50)+F(s==0,30)-e*F(chi(s),30) for s in range(5)]
    assert [pairing[(3**c+1)%5]-(F(43,50)-F(e*(-1)**c,30))
            for c in range(4)]==[F(e,15),F(-e,15),F(1+e,30),F(0)]
print("exact mod-5 Haar pairing and all eight zero-column coefficients")

# The multiplier comparison is to the old analytic envelope, not the
# literal difference on the unlifted clock.
d,L=11,5
assert law([pow(3,c,d) for c in range(L)])==law(cycle(3,d))
tp=law([(pow(3,c,d),c%2) for c in range(L)],True)
ap=law(cycle(3,d,True),True)
assert all(x==0 for x in ap.values()) and nrm(diff(tp,ap))==F(1,5)
assert cycle(3,1,True)==((0,0),(0,1))
assert nrm(diff(law([(0,0),(0,1),(0,0)],True),law(cycle(3,1,True),True)))==F(1,9)
print("countercontrols: mod-11 complete old cycle with twisted square error 1/5; conductor 1 can be nonzero")

H=F(171573,10**6)
def h(v):
    return max(min(v/4,H),1-1/v)

for q in (1,2,3,7,8,9,11,24,27,56,99,216,216*7):
    A=cycle(3,q)
    B=cycle(5,q)
    A2=cycle(3,q,True)
    assert len(A2)<=2*len(A)
    oldA=law(A)
    oldB=law(B)
    oldA2=law(A2,True)
    e=0
    m=q
    while m%3==0:
        e+=1
        m//=3
    for L3,L5 in product((4,5,7,10,16),(1,3,5)):
        finiteA=law([(pow(3,c,q),c%2) for c in range(L3)],True)
        finiteB=law([pow(5,j,q) for j in range(L5)])
        D3=h(F(len(A),L3-e))/L3+F(e+e*e,L3*L3)
        D5=h(F(len(B),L5))/L5
        assert nrm(diff(finiteA,oldA2))<=8*D3
        assert nrm(diff(finiteB,oldB))<=D5
        residual=diff(conv(finiteA,finiteB,q),conv(oldA2,oldB,q))
        assert nrm(residual)<=9*(D3+D5)
print("exact whole-clock, lifted-axis and signed convolution controls")

D=216
q=5*D
KD=kernel(D)
KQ=[KD[n%D]*K5[n%5] for n in range(q)]
assert sum(KQ)==q
# Cross-check marginal transport from the true full cycle at 5D, not
# merely a cycle formed at D with an assumed independent parity.
assert law(cycle(3,D,True),True)==law([(x%D,c) for x,c in cycle(3,q,True)],True)
assert law(cycle(3,D))==law([x%D for x in cycle(3,q)])
assert law(cycle(5,D))==law([x%D for x in cycle(5,q)])
assert all(x%5==0 for x in cycle(5,q))
hq=conv(law(cycle(3,q)),law(cycle(5,q)),q)
hd=conv(law(cycle(3,D)),law(cycle(5,D)),D)
ht=conv(law(cycle(3,D,True),True),law(cycle(5,D)),D)
NORM=F(1,D)


def profiles(L3,L5):
    labels=[3**c+5**d for c,d in product(range(L3),range(L5))]
    A=law([pow(3,c,D) for c in range(L3)])
    At=law([(pow(3,c,D),c%2) for c in range(L3)],True)
    B=law([pow(5,d,D) for d in range(L5)])
    return (labels,law([s%q for s in labels]),conv(A,B,D),conv(At,B,D))


def cell(L3,L5,n,epsilon,tables):
    labels,JQ,JD,JT=tables
    e0=F(0)
    for c in range(L3):
        c0=(epsilon,-epsilon,F(1+epsilon,2),0)[c%4]
        e0+=F(c0,15*L3*L5)*KD[(n-(3**c+1))%D]
    delta=eval_at(diff(JD,hd),KD,n)
    parity=epsilon*eval_at(diff(JT,ht),KD,n)
    old_targets=[n+D*j for j in range(5)]
    haar=sum(bweight(x,epsilon)*(eval_at(JQ,KQ,x)-eval_at(hq,KQ,x))
             for x in old_targets)/5
    assert haar==F(43,50)*delta-F(1,30)*parity+e0
    return parity,e0,haar

for (L3,L5,rows) in ((5,4,((F(2,15),F(-1,225)),(F(-7,30),F(0)))),
                     (12,8,((F(-1,12),F(-1,360)),(F(1,72),F(1,1080))))):
    tables=profiles(L3,L5)
    for n in range(D):
        # Vary the chooser sign over low cells, then also test the other sign.
        for e in ((-1)**n,-(-1)**n):
            got=cell(L3,L5,n,e,tables)
            if n<2 and e==(-1)**n:
                assert got[:2]==rows[n]
                print("native Haar control",L3,L5,n,*got)

X=F(5000003,4)
L3,L5=12,8
# Compare rational powers rather than approximate logarithms.
for b,L in ((3,L3),(5,L5)):
    assert (4*b**(L-1))**100<=X**99<(4*b**L)**100
    assert (4*b**L)**100<=(2*X)**99<(4*b**(L+1))**100
x1,x2=X//1,2*X//1
N=x2-x1
assert N==1250001 and q*q<=X
tables=profiles(L3,L5)
labels=tables[0]
assert len(labels)==96 and labels.count(28)==2
R=array('H',[0])*(x2+1)
for u in range(isqrt(x2//2)+1):
    u2=u*u
    for v in range(u,isqrt(x2-u2)+1):
        R[u2+v*v]+=1 if u==v==0 else 4 if u==0 or u==v else 8

# Compute progression prefix totals on the square-value variable for
# both shifted endpoints; separately sum each actual target row directly.
pref={}
for n in (0,1):
    for a in (n+D*j for j in range(5)):
        for ell in labels:
            r=(a-ell)%q
            if r not in pref:
                values=[0]
                for v in range(r,x2+1,q):
                    values.append(values[-1]+R[v])
                pref[r]=values

def count_at(a,Y):
    return (Y-a)//q

def count_disk(r,Y):
    idx=max(0,(Y-r)//q+1)
    return pref[r][idx]

def atans(u):
    lo=sum((-1)**j*u**(2*j+1)/(2*j+1) for j in range(48))
    return lo,lo+u**97/97

lo1,hi1=atans(F(1,5))
lo2,hi2=atans(F(1,239))
pi_lo,pi_hi=16*lo1-4*hi2,16*hi1-4*lo2
want=(
    ([1157,1157,1157,1158,1158],F(1407133,72),F(33179,5),F(-43,600),-134733),
    ([1158,1157,1157,1157,1158],F(76477,6),F(35879,9),F(67,5400),-901491),
)
for n,(cnt,A,B,scaled,low) in enumerate(want):
    e=(-1)**n
    K,M=F(0),F(0)
    counts=[]
    for a in sorted((n+D*j for j in range(5)),key=lambda v:v%5):
        u=count_at(a,x2)-count_at(a,x1)
        counts.append(u)
        direct=range(a+q*((x1-a)//q+1),x2+1,q)
        assert len(direct)==u
        for ell in labels:
            r=(a-ell)%q
            via_endpoints=count_disk(r,x2-ell)-count_disk(r,x1-ell)
            assert via_endpoints==sum(R[v-ell] for v in direct)
            K+=bweight(a,e)*F(via_endpoints,len(labels))
        M+=bweight(a,e)*u*eval_at(hq,KQ,a)
    parity,e0,haar=cell(L3,L5,n,e,tables)
    assert (counts,K,M,haar)==(cnt,A,B,scaled),(n,counts,K,M,haar)
    l=(K/pi_hi-M-X*haar*NORM)*10**12/N
    r=(K/pi_lo-M-X*haar*NORM)*10**12/N
    assert low<l<r<low+1
    print("physical row",n,counts,K,M,parity,e0,scaled,(low,low+1))


Z=37*2**59
assert 5**27<=Z<5**28 and 4*5**27>59000**2
assert F(529265118439,675)-755123149==F(19556992864,675)>28973322
print("retained depth 27; s=65 subtraction arithmetic only")

