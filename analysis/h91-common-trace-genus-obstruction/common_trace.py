from math import isqrt
from fractions import Fraction as Q

RA=118536220448448324881040462661376648365814827955343742729008547426606854213992029455971221942850
MA=197610034105217857451706326510187516317533805946797985624389579928079576190362591495983225792027600
RF=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
MF=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def power(d,unit,n,q):
    def mul(a,b):
        y,w=a
        u,v=b
        return (y*u+d*w*v)%q,(y*v+w*u)%q
    a,b=(1,0),unit
    while n:
        if n&1:
            a=mul(a,b)
        b=mul(b,b)
        n//=2
    return a

def pa(n,q):
    return power(5,(9,4),n,q)

def pf(n,q):
    return power(250,(39480499,2496966),n,q)

def t(z):
    return 500*z**4+180*z*z

def za(q):
    return pa(RA,q)[1]*pow(5,-1,q)%q

def zf(q):
    y,w=pf(RF,q)
    return 2*y*w%q

# Auxiliary 47 gates and the two extra controls.
aps=[4259,167,103,179,7,23,479,419,19,3,31,463,7,887,3,11,67,3,59,7,
     163,431,439,3,19,283,3,907,499,1439,23,1319,3,7,359,3,11,1907,787,7]
dyadic={24,27,28,30,31,38,39,43,44}
ash=[(2,73),(1,1),(1,8)]+[(1,o) for o in (32,34,36,37,40,41,42)]
ash += [(2,o) for o in range(-31,90,4) if o!=73]
assert 9**2-5*4**2==1 and 0<RA<MA and RA%4==2 and MA%4==0
assert pa(RA,100)==pa(MA,100)==(1,0)
assert pa(RA//2,25)==(24,0) and pa(MA//2,25)==(1,0)
assert len(aps)==len(ash)==len(set(ash))==40
for (c,o),p in zip(ash,aps):
    q=p*p
    assert prime(p) and p%4==3 and pa(MA,q)==(1,0)
    v=(c*t(za(q))+o)%q
    assert v and v%p==0
    if (c,o)==(2,73):
        assert p==4259 and v==p*4017

# Frozen 47 gates.
fr=[
    (1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
    (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
    (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
    (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587),
]
assert 39480499**2-250*2496966**2==1 and 2496966%2==0
assert 0<RF<MF and RF%2==MF%2==0 and 39480499%25==24
guards=(3,7,11,19,23,31)
for p in guards:
    assert pf(RF,p*p)==pf(MF,p*p)==(1,0)
for c,o,p in fr:
    q=p*p
    assert prime(p) and p%4==3 and pf(MF,q)==(1,0)
    v=(c*t(zf(q))+o)%q
    assert v and v%p==0
    if (c,o)==(2,73):
        assert p==4259 and v==p*4017

forms={(1,o) for o in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,o) for o in range(-31,90,4)}
assert len(forms)==47
assert {(1,o) for o in dyadic}|(set(ash)-{(1,1),(1,8)})==forms

def val(o,p):
    assert o
    v=0
    while o%p==0:
        o//=p
        v+=1
    return v

def dy(o):
    return val(o,2)+2<=6 and (o//2**val(o,2))%4==3

assert all(dy(o) for o in dyadic)
frozen_odd={(c,o) for c,o,p in fr}
assert len(frozen_odd)==24 and frozen_odd<=forms
for c,o in forms-frozen_odd:
    assert dy(o) or any(val(o,p) in (1,3) for p in guards)

# Shared literal e=73 residue, contrasted with an original guard.
p=4259
q=p*p
ya,wa=pa(RA//2,q)
yf,wf=pf(RF,q)
assert (ya,wa)==(9666660,17503227) and (yf,wf)==(2933104,3450102)
assert 2*ya*wa*pow(5,-1,q)%q==2*yf*wf%q==9824008
assert za(q)==zf(q)==9824008
assert (2*t(za(q))+73)%q==p*4017

def g(v):
    return 1000*v*v+360*v+73

assert g(933)%p==g(3496)%p==0
assert pow(933,(p-1)//2,p)==p-1 and pow(3496,(p-1)//2,p)==1
assert (2000*3496+360)%p and 9824008**2%q==12312006
assert g(12312006)%q==p*4017
assert pa(MA,49)==pf(MF,49)==(1,0)
assert (t(za(49))%49,t(zf(49))%49)==(8,0)

# Rational direct/direct point, with neither half available.
Z,A0,B0=Q(12,155),Q(41,31),Q(49,31)
assert A0*A0==1+125*Z*Z and B0*B0==1+250*Z*Z
for v in (A0,-A0,B0,-B0):
    h=(1+v)/2
    assert h<0 or h.denominator==31

# Finite-branch squareclass vectors over the complex Z-line.
def genus(gens):
    span={0}
    for b in gens:
        span|={a^b for a in span}
    n=len(span)
    union=0
    for b in gens:
        union|=b
    ram=union.bit_count()+int(any(b.bit_count()%2 for b in gens))
    return n,ram,1-n+ram*n//4

assert genus([3,12])==(4,4,1)
assert genus([3,4,8])==(8,5,3)
assert genus([1,2,4,8])==(16,5,5)

def norm(x,y):
    return x*x+y*y

def fp1(w):
    return 20000*w**4+280*w*w,10000*w**4-360*w*w-1

def ap4(z,A):
    return 10*z*z+4*(1-A)/5,20*z*z+(8+2*A)/5

# Exact finite interpolation of the rigidity identities.
for w in range(9):
    V=4*w*w*(1+250*w*w)
    assert norm(*fp1(w))==500*V*V+180*V+1
for z in range(5):
    for A in map(Q,range(3)):
        assert norm(*ap4(z,A))==t(z)+4+Q(4,5)*(A*A-1-125*z*z)

def common(z):
    x,y=20*z*z,10*z*z
    return {0:(x-6*z,y+12*z),5:(x-4*z+2,y+8*z+1),
            17:(x+4,y+1),18:(x+3,y+3),26:(x+5,y-1),29:(x+2,y+5)}

# Clearing denominators leaves numerator degrees at most 16.
for s in range(17):
    h=1-5*s*s
    y,w=Q(1+5*s*s,h),Q(2*s,h)
    z=2*y*w/5
    A=2*y*y-1
    u,v=(-6*y*y-16*y+15)/25,(-8*y*y+12*y+20)/25
    aux=common(z)|{4:ap4(z,A),16:(2*(5*z*u-2*v),2*(5*z*v+2*u))}
    assert all(norm(*xy)==t(z)+o for o,xy in aux.items())

    h=1-250*s*s
    y,w=Q(1+250*s*s,h),Q(2*s,h)
    z=2*y*w
    u=-60*w*w+(9+16*y)/25
    v=80*w*w+(-12+12*y)/25
    a,b=200*w*w+2,-100*w*w+3
    frozen=common(z)|{
        1:fp1(w),13:(u*a-v*b,u*b+v*a),
        16:(1400*w**3*y-40*w*w-4,200*w**3*y+20*w*y+280*w*w)}
    assert all(norm(*xy)==t(z)+o for o,xy in frozen.items())

assert (-6+16+15)%25==(-8-12+20)%25==0
assert (9+16)%25==(-12+12)%25==0
print("both literal CRTs: 47 negatives and e73 =",4259*4017)
print("e73 shared Z mod p^2:",za(4259**2),"literal t mod 49:",8,0)
print("direct rational bridge:",Z,A0,B0)
print("genus:",genus([3,12])[2],genus([3,4,8])[2],genus([1,2,4,8])[2])
