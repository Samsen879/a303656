"""Scan the original undoubled Pell states and count exact cylinders."""
from fractions import Fraction
from math import gcd,isqrt
from pathlib import Path

raw=Path("sources/2037/protected.py").read_text()
data=dict(l.split(" = ") for l in raw.splitlines() if l.startswith(("E = ","S = ")))
E,S=(int(data[k]) for k in "ES")

def mul(a,b,p):
    x,y=a
    u,v=b
    return (x*u+250*y*v)%p,(x*v+y*u)%p

def power(n,p):
    a=(1,0)
    for c in bin(n)[2:]:
        a=mul(a,a,p)
        if c=="1": a=mul(a,(39480499,2496966),p)
    return a

def W(z):
    return 100*z**4+36*z*z+5

def read(t,p,k):
    m=p**k
    return W(power(E+S*t,m)[1])%m

def scan(p,d):
    a,b=power(S,p)
    x,z=seed=power(E,p)
    roots=[]
    # Advance the literal coordinates; no doubled-root discrete logarithms.
    for t in range(d):
        u=z*z%p
        if (100*u*u+36*u+5)%p==0:
            roots.append(t)
        x,z=(a*x+250*b*z)%p,(a*z+b*x)%p
        assert ((x,z)==seed)==(t==d-1)
    return roots

panels={
    65267:(32633,[8118,24010]),
    20493839:(10246919,[2925984,4478217]),
    5483:(2741,[1790,2695]),
    14551883:(7275941,[1605464,5766729]),
    20298067:(3383011,[2449029,2927352]),
}
slope_wants={5483:[4992,491],14551883:[11384431,3167452],20298067:[19635027,663040]}
levels={}
for p,(d,expected) in panels.items():
    assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
    roots=scan(p,d)
    assert roots==expected
    steps=[]
    levels[p]=[roots]
    dp=power(S*d,p*p)
    for t in roots:
        a=power(E+S*t,p*p)
        dz=(mul(a,dp,p*p)[1]-a[1])//p
        steps.append((400*a[1]**3+72*a[1])*dz%p)
    assert all(steps) and steps==slope_wants.get(p,steps)
    for k in range(1,9):
        lifted=[]
        span=d*p**(k-1)
        for t,step in zip(levels[p][-1],steps):
            c=read(t,p,k+1)//p**k
            # Solve the next digit in the original W coordinate.
            j=(-c*pow(step,-1,p))%p
            assert read(t+j*span,p,k+1)==0
            assert read(t+((j+1)%p)*span,p,k+1)!=0
            lifted.append(t+j*span)
        assert power(S*d*p**k,p**(k+1))==(1,0)
        levels[p].append(lifted)
    print("complete states",p,d,roots,"unit slopes",steps,flush=True)

P,Q=65267,20493839
D,F=panels[P][0],panels[Q][0]
assert [t%P for t in levels[P][1]]==[43679,50618] or {t%P for t in levels[P][1]}=={43679,50618}
assert {t%P for t in levels[Q][0]}=={40061,54236}
assert gcd(D,F*Q)==1

def crt(a,m,b,n):
    return (a*n*pow(n,-1,m)+b*m*pow(m,-1,n))%(m*n)

H=10**18
def cardinality(a,m):
    return max(0,(H+m-1-a)//m)
def tail(p,k):
    return sum(cardinality(t,panels[p][0]*p**k) for t in levels[p][k])
def overlap(k):
    f=F*Q**k
    return sum(cardinality(crt(a,D,b,f),D*f)
               for a in panels[P][1] for b in levels[Q][k])
tails=[[function(k) for k in range(9)] for function in
       (lambda k:tail(P,k),lambda k:tail(Q,k),overlap)]
assert all(x[-1]==0 for x in tails)
z=H-sum((-1)**k*(a+b-c) for k,(a,b,c) in enumerate(zip(*tails)))
assert z==999938518116765191
pa,qa=Fraction(2*P,D*(P+1)),Fraction(2*Q,F*(Q+1))
assert 1-pa-qa+2*qa/D==Fraction(18635283603070306597349,18636429405846950618760)
for t,v in ((146563283902348,0),(16590685308084518545665493,1)):
    assert read(t,P,v+1)%P**v==0 and read(t,P,v+1)
    assert read(t,Q,3)==13841146*Q**2
assert read(1485919140,P,3)==48059*P**2
print("two-prime finite pass count",z)

p,q,r=5483,14551883,20298067
assert [{t%p for t in ls} for ls in (levels[p][1],levels[q][0],levels[r][0])]==[
    {461,2580},{4096,4428},{3611,4913}]
dp,dq,dr=(panels[a][0] for a in (p,q,r))
assert gcd(dq,dr)==p and gcd(dp,dq*dr*q*r)==1
for t,vs in ((0,(0,0,0)),(10699913,(2,0,0)),(2181678795706549024213112,(0,2,0)),
             (3056690062168357681466619,(0,0,2))):
    for a,v in zip((p,q,r),vs):
        h=read(t,a,v+1)
        assert h and h%a**v==0
ap,aq,ar=(Fraction(2*a,panels[a][0]*(a+1)) for a in (p,q,r))
density=1-ap-(1-Fraction(2,dp))*(aq+ar)
assert density==Fraction(69158399219233756839258623243,69208948957387912102907186682)
print("three-prime density",density)
