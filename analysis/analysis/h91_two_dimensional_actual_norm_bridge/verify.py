from fractions import Fraction as F
from math import gcd, isqrt

E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE=(39480499,2496966)

def W(z):
    return 100*z**4+36*z*z+5

def target(z):
    return 5*W(z)-25

def mul(a,b,m):
    x,y=a
    z,w=b
    return (x*z+250*y*w)%m,(x*w+y*z)%m

def pell(n,m):
    a,b=(1,0),BASE
    while n:
        if n&1:
            a=mul(a,b,m)
        b=mul(b,b,m)
        n//=2
    return a

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

def short(n,k,d):
    a,b=(n,0),(k,1)

    def dot(a,b):
        return a[0]*b[0]+d*a[1]*b[1]

    while True:
        A,B=dot(a,a),dot(b,b)
        if B<A:
            a,b=b,a
            continue
        c=dot(a,b)
        if 2*abs(c)<=A:
            assert 3*A*A<=4*d*n*n
            return a
        j=(2*c+A)//(2*A)
        b=(b[0]-j*a[0],b[1]-j*a[1])

def lift_real(z,x,y):
    value=W(z)
    assert x*x+y*y==value and value%11
    g=gcd(x,y)
    n=value//g**2
    if n==1:
        return g,0
    A=50*z*z+9
    k=A*(x//g)*pow(2*(y//g),-1,n)%n
    assert k*k%n==11%n and gcd(k,n)==1 and n%3
    r,s=short(n,k,11)
    v=r*r-11*s*s
    assert abs(v) in (n,2*n)
    if abs(v)==2*n:
        assert (r-s)%2==0
        r,s=(11*s-3*r)//2,(r-3*s)//2
    assert r*r-11*s*s==n
    return abs(g*r),abs(g*s)

def lift_gauss(z,r,s):
    assert r*r-11*s*s==W(z)
    g=gcd(r,s)
    n=W(z)//g**2
    if n==1:
        return g,0
    A=50*z*z+9
    b=A*(s//g)*pow(2*(r//g),-1,n)%n
    assert b*b%n==n-1
    x,y=short(n,b,1)
    assert x*x+y*y==n
    return abs(g*x),abs(g*y)

v,z=1,0
for i in range(1,9):
    v,z=15*v+56*z,4*v+15*z
    assert v*v-14*z*z==1
    r,s=lift_real(z,10*z*z-1,2*v)
    x,y=lift_gauss(z,r,s)
    assert (x-2*y)**2+(2*x+y)**2==5*W(z)
    if i==1:
        assert (z,r,s,x,y)==(4,375,102,159,30)
        print("auxiliary positive",z,(r,s),(x,y))
assert lift_real(1188,843217,14088230)==(14213192,506825)
assert lift_gauss(1188,14213192,506825)==(14088230,843217)

def crt(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n)

def read(t,m):
    return W(pell(E+S*t,m)[1])%m

p,q,l=5483,65267,1439
D=89447053
M=D*p**3*q**3
N=719*l
assert gcd(M,N)==1 and pell(S*N,l*l)==(1,0)
t=crt(10434382478035207,M,712015,N)
assert t==1765720549910198828847096254504906274492
vals=[read(t,p**3),read(t,q**3),read(t,l*l)]
assert vals==[53873413888,139443940495415,389969]
assert vals[0]%p**2==vals[1]%q**2==vals[2]%l==0
assert all(prime(j) and j%4==3 for j in (p,q,l))
assert pow(11,(l-1)//2,l)==l-1
print("frozen negative",t,vals)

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

# Clearing h**8 gives numerator degree at most 16.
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
