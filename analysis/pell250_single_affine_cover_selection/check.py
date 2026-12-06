from fractions import Fraction as Q
from math import isqrt

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
I=(1,0)
beta=(39480499,2496966)

def pell(n,q):
    def mul(a,b):
        y,z=a
        u,v=b
        return (y*u+250*z*v)%q,(y*v+z*u)%q
    a,g=I,beta
    while n:
        if n&1: a=mul(a,g)
        g=mul(g,g)
        n//=2
    return a

def t(z):
    return 500*z**4+180*z*z

def sq(n):
    return n>=0 and isqrt(n)**2==n

unfilled=(2,4,8,9,10,20,25)
assert [h for h in unfilled if sq(81-5*h)]==[9]
assert [h for h in unfilled if sq(5*h)]==[20]
assert [h for h in unfilled if (125*h-9)%16 in {0,1,4,9}]==[2,10]
assert not any(sq(-25*(81-5*h)) for h in unfilled)
assert not any(sq(125*h-89) for h in unfilled)

for h,w in ((2,Q(3,2)),(10,Q(7,2))):
    a=10
    c=44-Q(a*a,4)-Q(25*(81-5*h),a*a)
    b=44-c-Q(a*a,2)
    assert w*w==1+c and w*w+b==-5
    assert (w*w+b)**2+(a*w)**2==125*h

cover={}
for h in unfilled:
    delta=81-5*h
    if delta%4==0:
        n=25*delta//4
        cover[h]=sorted({
            44-v*v-n//(v*v) for v in range(1,isqrt(abs(n))+1)
            if n%(v*v)==0
        })
assert cover=={9:[-182,10],25:[30,318]}
assert all(c%4==2 for C in cover.values() for c in C)
assert pell(2*R,16)==pell(2*M,16)==I

forms={(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,e) for e in range(-31,90,4)}
rows=((1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
 (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
 (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
 (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587))
fixed=(3,7,11,19,23,31)
assert beta[0]**2-250*beta[1]**2==1 and beta[1]%2==0
assert all(pell(R,p*p)==pell(M,p*p)==I for p in fixed)
assert pell(2*R,4)==pell(2*M,4)==I and t(4)%64==0

def vp(e,p):
    j=0
    while e%p==0:
        e//=p
        j+=1
    return j

assigned={(c,e) for c,e,_ in rows}
assert len(forms)==47 and len(assigned)==24 and assigned<=forms
for c,e,p in rows:
    assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    q=p*p
    assert pell(M,q)==I
    v=(c*t(pell(2*R,q)[1])+e)%q
    assert v and v%p==0
    if e==73: assert v==4259*4017
for c,e in forms-assigned:
    j=vp(e,2)
    assert (j<=4 and e//2**j%4==3) or any(vp(e,p) in (1,3) for p in fixed)
print("Dyadic survivors: 2, 10; integral shifts:",cover)
print("All 47 original negative gates verified")
