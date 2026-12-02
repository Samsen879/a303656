from collections import Counter
from fractions import Fraction as F
from itertools import product
from json import loads
from math import factorial, isqrt
from pathlib import Path

P=F(226886965867679,10**18)
old=F(226891950647694,10**18)
delta=old-P
assert delta==F(4984780015,10**18)
data=loads(Path("sources/pr-1529/audited-slices.json").read_text())
assert all(r["addresses"]==3220063 for r in data) and len(data)==216
peak=max(int(r["score"]) for r in data)
assert [r["slice"] for r in data if int(r["score"])==peak]==[71,179]
Btrue=F(peak,3220063*10**15)
assert P-F(1,10**18)<Btrue<=P
k7=F(5599846886281208898725427468173385767431556053,
     5417061162504744415522843213079608981933593750)
assert k7*(1+F(926977884,10**12))*F(1575,1095)*F(2268000,3220063)<F(11,10)
B=(F(11,10)*216)**2
eta=delta**3/(432*217*B*144*2**235)
eps=eta/8
assert 2**(-1) == F(1,2)
assert F(1,2**361)<=eps
assert F(30240*518,2**512)<eps
tail=217*B*F(45360*382,2**141)
assert tail<delta**3/432 and 6*eps<eta

# Lower exponential sums support the logarithm upper bounds used analytically.
def e_lo(t, n=16):
    return sum(t**i/factorial(i) for i in range(n+1))
assert e_lo(F(11,10))>3 and e_lo(F(3,4))>2
assert e_lo(F(5,2))>10 and e_lo(F(9,4))>9
assert 1+2*F(11,10)<F(13,4)
assert 2*F(11,10)+F(1,2**376)<F(9,4)
assert 2**100>10**30
assert 47088//216-1 >= 1 and F(47088,1)<=217*(F(47088,216)-1)
assert 9*((1+F(1,3))**4-1)<45
assert 9*((1+F(1,3))**2-1)<9
assert 12*4*(288*(1+F(2,9))+F(1,9))<18480
assert 2*4*10*F(3,2)<=120 and 2*4*4+1==33
print("EXACT_BUDGET",delta,"ceilings and both strict stop margins verified")

# Mixed term on independent rational endpoints, including one fractional window.
pi0=F(3141592653589793,10**15)
pi1=pi0+F(1,10**15)

def powers(a,Y):
    m=1
    while m<=Y:
        yield m
        m*=a

def cycle(a,q):
    v=[]
    m=1%q
    while m not in v:
        v.append(m)
        m=m*a%q
    return v[v.index(m):]

def lattices(X,q):
    n0=int(X)
    n1=int(2*X)
    rmax=isqrt(n1)
    rho=Counter((a*a+b*b)%q for a,b in product(range(q),repeat=2))
    P=Counter((a+b)%q for a,b in product(cycle(3,q),cycle(5,q)))
    H=[sum(F(v*rho[(i-a)%q],sum(P.values())*q) for a,v in P.items()) for i in range(q)]
    assert sum(H)==q
    labels=[s+t for s,t in product(powers(3,2*X),powers(5,2*X)) if s+t<=2*X]
    R={(a,b):a*a+b*b for a,b in product(range(-rmax,rmax+1),repeat=2)
       if a*a+b*b<=2*X}
    gs=Counter(R.values())
    def inner(s):
        return sum(H[a]*rho[(a-s)%q] for a in range(q))/(q*q)
    mixed=sum((max(0,2*X-s)-max(0,X-s))*inner(s) for s in labels)/X
    exact=sum(H[n%q]*sum(gs[n-s] for s in labels) for n in range(n0+1,n1+1))/X
    # Use sqrt(2X) <= rmax+1 only in the finite control. The proof uses sqrt(2X).
    err=q*(10*(rmax+1)+4*q)/X*sum(inner(s) for s in labels)
    assert max(abs(exact-pi0*mixed),abs(exact-pi1*mixed))<=err
    A=sum(H[n%q]**2 for n in range(n0+1,n1+1))/X
    norm=sum(t*t for t in H)/q
    assert A<=(1+q/X)*norm
    # Exact individual closed disks per coset, including radius zero.
    for Y in (0,1,F(5,2),X,2*X):
        rr=isqrt(int(Y))
        seen=Counter((a%q,b%q) for (a,b),z in R.items() if z<=Y)
        for a,b in product(range(q),repeat=2):
            diff=max(abs(seen[a,b]-pp*Y/q**2) for pp in (pi0,pi1))
            assert diff<=5*F(rr+1,q)+2
    return len(labels),norm,mixed,exact,A
for X,q in ((F(128),24),(F(51,2),18),(F(101,3),27)):
    out=lattices(X,q)
    print("ACTUAL_MIXED",X,q,*out)
assert lattices(F(128),24)==(22,F(155,144),F(15613,768),F(99355,1536),F(20075,18432))
