from math import gcd, isqrt
from collections import Counter

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
p=79

def mul(x,y,n):
    return ((x[0]*y[0]+250*x[1]*y[1])%n,
            (x[0]*y[1]+x[1]*y[0])%n)

def power(e,n):
    a,b=(1,0),(39480499,2496966)
    while e:
        if e&1:
            a=mul(a,b,n)
        e//=2
        b=mul(b,b,n)
    return a

def trial(n):
    assert n>1 and all(n%d for d in range(2,isqrt(n)+1))

def cert(n,factors):
    F=1
    for r in factors:
        assert (n-1)%r==0
        assert gcd(pow(2,(n-1)//r,n)-1,n)==1
        F*=r
    assert (n-1)%F==0 and F*F>n and pow(2,n-1,n)==1

l,P=3581,2644031267460419
for r in (l,199,109,1916047993,528041,12644561):
    trial(r)
cert(120183239430019,(528041,12644561))
cert(P,(120183239430019,))
q=p**5
D=q*q-37*q+1
assert D==l*P and gcd(D,10*37*p)==1

def chi(a,r):
    z=pow(a%r,(r-1)//2,r)
    return -1 if z==r-1 else z

assert all(chi(-14,r)==chi(250,r)==-1 for r in (l,P))
t,T=199,109*1916047993
assert gcd(t,T)==gcd(t*T,p)==1
for r,d,fs in ((l,t,(199,)),(P,T,(109,1916047993))):
    assert (r+1)%d==0 and power(2*M*d,r)==(1,0)
    assert all(power(2*M*(d//f),r)!=(1,0) for f in fs)

seed,g=power(2*R,l),power(2*M,l)
x=seed
cnt=Counter()
for _ in range(t):
    y,z=x
    B=(y*y+14)*pow(15,-1,l)%l
    assert (y*y-250*z*z)%l==1
    assert B==(1+150*(z*pow(3,-1,l))**2)%l
    cnt[chi(B,l)]+=1
    x=mul(x,g,l)
assert x==seed and cnt=={1:93,-1:106}

k0=475615042029447126
for j,wanted in ((0,(1,-1)),(1,(-1,-1))):
    k=k0+j*79**10*T
    n=79**11
    Z=power(2*(R+M*k),n)[1]
    assert (1+30*(Z*pow(3,-1,n))**2)%n==54*79**10
    signs=[]
    for r in (l,P):
        Y,Z=power(2*(R+M*k),r)
        signs.append(chi((Y*Y+14)*pow(15,-1,r),r))
    assert tuple(signs)==wanted
    print(k, signs, signs[0]*signs[1])

# Full-depth old-panel witnesses for both b=37 directions.
for C,ts in [
    ((-50,65,-7,9),[(1,0),(1,0),(1,0),(0,6),(0,15),(0,7),(0,3),(0,21)]),
    ((-39,73,1,-2),[(0,0),(0,0),(0,6),(0,2),(0,9),(0,5),(1,0),(0,58)])]:
    for r,(sw,t0) in zip((2,3,7,11,19,23,31,79),ts):
        v=0 if r==79 else q
        a,b,c,d=C
        a,b,c,d=a+v,b-2*v,c+2*v,d+v
        f,g,j=a*a+c*c,a*b+c*d,b*b+d*d
        if sw:
            f,j=j,f
        A,B=(54,-4) if r==79 else (1,q*q)
        F=A*(f+2*g*t0+j*t0*t0)-B*(1+t0*t0)
        G=2*(A*(g+j*t0)-B*t0)
        if r==2:
            assert F%8==0 and G%4==2
        else:
            assert F%r==0 and G%r and chi(A*pow(1+t0*t0,-1,r),r)==1

# Square template C=(-8,6;2,-4), at h=330.
q=p**330
a,b,c,d=q-8,-2*q+6,2*q+2,q-4
f,g,j=a*a+c*c,a*b+c*d,b*b+d*d
assert a*d-b*c==5*(q-2)**2
# Divide the dyadic slope polynomial by 8 and use strong Hensel.
assert (f-q*q)%64==0 and 2*g%32==16 and (j-q*q)%8==0
for r,sw,t0 in [(3,1,0),(7,0,6),(11,0,2),(19,0,5),
                 (23,0,9),(31,0,2)]:
    F,J=(j,f) if sw else (f,j)
    assert chi(1+t0*t0,r)==1
    assert (F+2*g*t0+J*t0*t0-q*q*(1+t0*t0))%r==0
    assert 2*(g+(J-q*q)*t0)%r!=0
for r in (2,3,7,11,19,23,31):
    n=128 if r==2 else (9 if r==3 else r)
    assert power(2*R,n)==power(2*M,n)==(1,0)
x,y=2,34
f,g,j=68,-56,52
assert (x*x+y*y)%p==54 and (f*x*x+2*g*x*y+j*y*y)%p==p-4
assert (x*(g*x+j*y)-y*(f*x+g*y))%p

n,E=4259**2,1209556
assert R%E==40 and M%E==0 and power(E,n)==(1,0)
Z=power(80,n)[1]
assert (2*(500*Z**4+180*Z*Z)+73)%n==4259*4017
print("PASS:", cnt, "all-depth square-template control, e=73")
