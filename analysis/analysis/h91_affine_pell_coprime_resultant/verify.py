from fractions import Fraction as F
from math import isqrt, prod

E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE=(39480499,2496966)

def W(z):
    return 100*z**4+36*z*z+5

def target(z):
    return 5*W(z)-25

def pm(a,b,p):
    x,y=a
    z,w=b
    return (x*z+250*y*w)%p,(x*w+y*z)%p

def power(b,n,p):
    a=(1,0)
    while n:
        if n&1:
            a=pm(a,b,p)
        b=pm(b,b,p)
        n//=2
    return a

def pell(n,p):
    return power(BASE,n,p)

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

# Arithmetic modulo f(T), represented by (constant, linear).
def mul(a,b):
    u,v=a
    x,y=b
    return u*x-49284*v*y,u*y+v*x-356*v*y

def common(m):
    C0,C1=(2,0),(0,1)
    for _ in range(1,m):
        a,b=mul((0,1),C1)
        C0,C1=C1,(a-C0[0],b-C0[1])
    a,b=mul(C1,C1)
    a,b=a+356*C1[0]+49284,b+356*C1[1]
    return a,b,a*a-356*a*b+49284*b*b

data={
    2:(-3834443760,-10153120,{2:8,3:1,5:7,113:1,433:1,2017823:1}),
    3:(12214357309440,582317345280,
       {2:20,3:3,5:7,11:2,23:1,37:2,1700375449:1}),
}
assert BASE[0]**2-250*BASE[1]**2==1
assert 88**2+11*89**2==25*3*5*11*23
assert W(pell(E,5)[1])%5==4 and pell(S,5)==(1,0)
for m,(a,b,fac) in data.items():
    assert common(m)==(a,b,prod(p**v for p,v in fac.items()))
    assert all(prime(p) for p in fac)
    for p in fac.keys()-{2,5,2017823,1700375449}:
        assert pell(2*E,p)==pell(2*S,p)==(1,0)
        assert 50000%p
    print(m,a,b,fac)

p=2017823
a,b,_=data[2]
tau=-a*pow(b,-1,p)%p
u=tau*pow(2,-1,p)%p
v2=(u*u-1)*pow(250,-1,p)%p
assert (tau,v2)==(1904005,1977580)
assert pow(v2,(p-1)//2,p)==p-1

p=1700375449
a,b,_=data[3]
tau=-a*pow(b,-1,p)%p
u=tau*pow(2,-1,p)%p
v=1616970926
assert tau==423501935 and (u*u-250*v*v)%p==1
T=70848977
g=pell(2*S,p)
assert T==2473*28649 and prime(2473) and prime(28649)
assert power(g,T,p)==(1,0)
assert all(power(g,T//q,p)!=(1,0) for q in (2473,28649))
x,y=pell(2*E,p)
bad=[power(pm((x,-y),(u,w),p),T,p) for w in (v,-v)]
assert bad==[(0,1009834613),(0,690540836)]
print('large-prime tests:',v2,bad)

for p,e,m,expected in [(11,3,3,[55,55]),(23,6,3,[230,230]),
                      (113,19,2,[7910,9831])]:
    residues=[W(pell(k,p*p)[1])%(p*p) for k in (e,m*e)]
    assert residues==expected and all(r%p==0 and r for r in residues)
    print('off-orbit control:',p,e,m,residues)

negative=[
 (1,32,2467,144,3041811),(1,34,563,2,158203),(1,36,443,106,97903),
 (1,37,2143,160,4594592),(1,40,463,16,214832),(1,41,283,2,13301),
 (2,1,487,216,237656),(2,5,307,72,46971),(2,9,163,18,13203),
 (2,13,331,96,109892),(2,17,479,102,114481),(2,25,151,6,2265),
 (2,29,643,12,206403),(2,37,227,23,25651),(2,41,467,74,108811),
 (2,45,787,33,309291),(2,49,1051,276,1105652),(2,53,751,6,56325),
 (2,61,431,8,18533),(2,65,359,36,64261),(2,73,4259,40,1209556),
 (2,81,347,20,60031),(2,85,211,28,44732),(2,89,587,35,171991)]
for c,d,p,r,n in negative:
    assert prime(p) and p%4==3 and (E//2-r)%n==0 and (S//2)%n==0
    assert pell(n,p*p)==(1,0)
    a,b=pell(r,p*p)
    v=(c*target(2*a*b)+d)%(p*p)
    assert v%p==0 and v

small=(3,7,11,19,23,31)
for p in small:
    assert pell(E//2,p*p)==pell(S//2,p*p)==(1,0)
forms={(1,d) for d in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,d) for d in range(-31,90,4)}

def val(d,p):
    k=0
    while d%p==0:
        d//=p
        k+=1
    return k

for c,d in forms-{(c,d) for c,d,*_ in negative}:
    k=val(d,2)
    assert (d//2**k%4==3 and k+2<=6) or any(
        val(d,p)%2 and val(d,p)<4 for p in small)
assert len(forms)==47 and E%4==S%4==0
assert BASE[0]%25==24 and BASE[1]%2==0
assert (2*target(pell(E,4259**2)[1])+73)%4259**2==4259*4017

# Clearing h**8 leaves numerator degree <=16 in each norm identity.
for i in range(17):
    h=1-250*i*i
    w,y=F(2*i,h),F(1+250*i*i,h)
    z=2*y*w
    u=-60*w*w+(9+16*y)/25
    v=80*w*w+(-12+12*y)/25
    c,d=200*w*w+2,-100*w*w+3
    points={
        0:(20*z*z-6*z,10*z*z+12*z),
        5:(20*z*z-4*z+2,10*z*z+8*z+1),
        17:(20*z*z+4,10*z*z+1),18:(20*z*z+3,10*z*z+3),
        26:(20*z*z+5,10*z*z-1),29:(20*z*z+2,10*z*z+5),
        1:(20000*w**4+280*w*w,10000*w**4-360*w*w-1),
        16:(1400*w**3*y-40*w*w-4,200*w**3*y+20*w*y+280*w*w),
        13:(u*c-v*d,u*d+v*c),
    }
    assert all(a*a+b*b==target(z)+j for j,(a,b) in points.items())
print('protected 9/47/e73 checked')
