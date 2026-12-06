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

def packets(a,q,c):
    D=100*q*q-a*a
    b=36*q*q-2*a*c
    C=5*q*q-c*c
    delta=b*b-4*D*C
    assert 25*delta==4*q*q*((50*c-9*a)**2-44*D)
    return D,b,C,delta

def square(n):
    return n>=0 and isqrt(n)**2==n

def lane(d):
    if square(d):
        return "split"
    if d%10==0 and square(d//10):
        return "matched"
    return "distinct"

def cf_unit(d):
    A=isqrt(d)
    assert A*A!=d
    P,Q,a=0,1,A
    h0,h1,k0,k1=0,1,1,0
    for n in range(1,8*d+1):
        h0,h1=h1,a*h1+h0
        k0,k1=k1,a*k1+k0
        if h1*h1-d*k1*k1==1:
            return n,h1,k1
        P=a*Q-P
        Q=(d-P*P)//Q
        assert 0<=P<=A and 1<=Q<=d and (d-P*P)%Q==0
        a=(A+P)//Q
        assert a<=2*A
    raise AssertionError("Pell period bound")

assert BASE[0]+15*BASE[1]>2**26
assert BASE[0]+16*BASE[1]<2**27
M=2*30**6*3**5*4**2*3*10**10*200
assert M<10**26
assert 10**26*10**192*700**2*(1+5+228*3)<10**228<E
assert 1+8+(96+130)*3<700 and S>0
assert 18*3+8*1000<26*1000
assert cf_unit(51)==(2,50,7)
assert cf_unit(510)==(6,271,12)
print("envelope",M,"frozen cutoff exponent",228)

U,z=pell(8)
N=W(z)
a,b=N,pow(2,(N-1)//4,N)
assert (b*b+1)%N==0
while b*b>N:
    a,b=b,a%b
x,y=b,isqrt(N-b*b)
assert x*x+y*y==N
for a,q,kind in ((6,1,"split"),(90,11,"matched"),
                 (7,1,"distinct"),(257,37,"distinct")):
    c=q*x-a*z*z
    assert abs(c)<10**130 and abs(a)<10*q
    D,b,C,delta=packets(a,q,c)
    assert lane(D)==kind
    assert D*z**4+b*z*z+C==q*q*y*y
    X=2*D*z*z+b
    assert X*X-D*(2*q*y)**2==delta
    print("actual off-orbit control",8,a,q,D,kind,len(str(abs(c))))
D,b,C,delta=packets(-250,30,-23)
assert delta==0 and lane(D)==lane(10*D)=="distinct"
print("zero norm branch",D,b,C,delta)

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
