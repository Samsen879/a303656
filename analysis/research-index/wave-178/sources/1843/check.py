from fractions import Fraction as F
from math import isqrt

E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE=(39480499,2496966)

def pell(e,m=None):
    def mul(a,b):
        x,y=a
        u,v=b
        r,s=x*u+250*y*v,x*v+y*u
        return (r,s) if m is None else (r%m,s%m)
    a,b=(1,0),BASE
    while e:
        if e&1:
            a=mul(a,b)
        b=mul(b,b)
        e//=2
    return a

def W(z):
    return 100*z**4+36*z*z+5

def target(z):
    return 5*W(z)-25

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

def packet(q,c):
    return 36*q*q-20*q*c,5*q*q-c*c

def branch(q,c,d0):
    D,_=packet(q,c)
    d=D*d0
    assert d>0
    if isqrt(d)**2==d:
        return "rational"
    if d%10==0 and isqrt(d//10)**2==d//10:
        return "matched"
    return "distinct"

assert BASE[0]+15*BASE[1]>2**26
assert BASE[0]+16*BASE[1]<2**27
M=2*30**6*3**5*4**2*3*10**10*200
assert M<10**26
assert 55**2<3036<56**2
assert 1+8+194*3<600
assert 10**26*10**194*600**2*(1+5+229*3)<10**229<E and S>0
print("cutoff exponent",229,"gap floor exponent",49,"envelope",M)

assert packet(5,8)==(100,61) and branch(5,8,1)=="rational"
assert packet(5,-1)==(1000,124) and branch(5,-1,1)=="matched"
assert packet(5,9)==(0,44)
assert pell(E,7)==pell(S,7)==(1,0)
assert 61%7==124%7==5 and pow(5,3,7)==6
print("endpoint controls",packet(5,8),packet(5,-1),packet(5,9))

u,z=pell(8)
N=W(z)
a,b=N,pow(2,(N-1)//4,N)
assert (b*b+1)%N==0
while b*b>N:
    a,b=b,a%b
x,y=sorted((b,isqrt(N-b*b)),reverse=True)
assert x*x+y*y==N
c=x-10*z*z
h=1-c
D,C=packet(1,c)
assert h>=0 and D*z*z+C==y*y
assert D==16+20*h and C==4+2*h-h*h
assert h<=10*z*z+1 and y*y>=(16+10*h)*z*z+4+h
print("actual off-orbit endpoint",8,branch(1,c,1),
      "offset digits",len(str(abs(c))))

negative=[
 (1,32,2467,144,3041811),(1,34,563,2,158203),(1,36,443,106,97903),
 (1,37,2143,160,4594592),(1,40,463,16,214832),(1,41,283,2,13301),
 (2,1,487,216,237656),(2,5,307,72,46971),(2,9,163,18,13203),
 (2,13,331,96,109892),(2,17,479,102,114481),(2,25,151,6,2265),
 (2,29,643,12,206403),(2,37,227,23,25651),(2,41,467,74,108811),
 (2,45,787,33,309291),(2,49,1051,276,1105652),(2,53,751,6,56325),
 (2,61,431,8,18533),(2,65,359,36,64261),(2,73,4259,40,1209556),
 (2,81,347,20,60031),(2,85,211,28,44732),(2,89,587,35,171991),
]
for c,d,p,r,n in negative:
    assert prime(p) and p%4==3 and (E//2-r)%n==0 and (S//2)%n==0
    assert pell(n,p*p)==(1,0)
    x,y=pell(r,p*p)
    v=(c*target(2*x*y)+d)%(p*p)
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

# Clearing h**8 leaves numerator degree at most 16.
for i in range(17):
    h=1-250*i*i
    w,y=F(2*i,h),F(1+250*i*i,h)
    z=2*y*w
    u=-60*w*w+(9+16*y)/25
    v=80*w*w+(-12+12*y)/25
    c,d=200*w*w+2,-100*w*w+3
    pts={
        0:(20*z*z-6*z,10*z*z+12*z),
        5:(20*z*z-4*z+2,10*z*z+8*z+1),
        17:(20*z*z+4,10*z*z+1),18:(20*z*z+3,10*z*z+3),
        26:(20*z*z+5,10*z*z-1),29:(20*z*z+2,10*z*z+5),
        1:(20000*w**4+280*w*w,10000*w**4-360*w*w-1),
        16:(1400*w**3*y-40*w*w-4,200*w**3*y+20*w*y+280*w*w),
        13:(u*c-v*d,u*d+v*c),
    }
    assert all(x*x+y*y==target(z)+j for j,(x,y) in pts.items())
print("protected 9/47/e73 checked")
