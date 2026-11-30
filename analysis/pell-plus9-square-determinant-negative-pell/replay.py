from math import isqrt, lcm

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
p = 79
Cp = (-8,6,2,-4)
Cm = (0,10,-2,4)

def power(e,n):
    def mul(a,b):
        x,y=a
        u,v=b
        return ((x*u+250*y*v)%n,(x*v+y*u)%n)
    a,b=(1,0),(39480499,2496966)
    while e:
        if e&1:
            a=mul(a,b)
        e//=2
        b=mul(b,b)
    return a

def G(C,q):
    a,b,c,d=C
    return q+a,-2*q+b,2*q+c,q+d

def norm(C,x,y):
    a,b,c,d=C
    return (a*x+b*y)**2+(c*x+d*y)**2

# Three vectors recover a binary quadratic form.
# The norm difference is affine in q, and the determinant is quadratic.
for C in (Cp,Cm):
    for q in (0,1,2):
        a,b,c,d=G(C,q)
        assert a*d-b*c==5*(q-2)**2
        for x,y in ((1,0),(0,1),(1,1)):
            W=-x+2*y
            V=4*x-3*y if C==Cp else -5*y
            F=norm(G(C,q),x,y)-5*q*q*(x*x+y*y)
            assert F==4*(V*V-(2*q-1)*W*W)
            assert 5*(x*x+y*y)==V*V+4*V*W+5*W*W

# Old protected rows at h=330, invariant mod 1980.
q=p**330
a,b,c,d=G(Cp,q)
f,g,j=a*a+c*c,a*b+c*d,b*b+d*d
assert (f-q*q)%64==0 and 2*g%32==16 and (j-q*q)%8==0
periods=[next(i for i in range(1,n) if pow(p,i,n)==1)
         for n in (64,3,7,11,19,23,31)]
assert lcm(*periods)==1980
assert power(2*R,128)==power(2*M,128)==(1,0)
for l,swap,t in [(3,1,0),(7,0,6),(11,0,2),(19,0,5),
                 (23,0,9),(31,0,2)]:
    mod=9 if l==3 else l
    assert power(2*R,mod)==power(2*M,mod)==(1,0)
    F,J=(j,f) if swap else (f,j)
    assert pow(1+t*t,(l-1)//2,l)==1
    assert (F+2*g*t+J*t*t-q*q*(1+t*t))%l==0
    assert 2*(g+(J-q*q)*t)%l!=0

# Nonsingular root at 79 for A/q^2=54 and the frozen digit slope.
assert power(2*M,p*p)==(1,34*p)
Y,Z=power(2*R,p)
assert (Y,Z*pow(3,-1,p)%p)==(20,34)
assert 20*34*20*34%p==13
x,y=2,34
assert (x*x+y*y)%p==54 and norm(Cp,x,y)%p==p-4
assert (x*(-56*x+52*y)-y*(68*x-56*y))%p

# Minus chart at 5. For even h, q=1 mod 5 and z=(1,0) lifts.
a,b,c,d=G(Cm,1)
assert pow(p,2,5)==1 and (a*a+c*c)%5==1
assert 4*(a*b+c*d)%5!=0

l=863
for ell in (l,431):
    assert all(ell%d for d in range(2,isqrt(ell)+1))
assert l%4==3 and pow(p,431,l)==l-1 and pow(p,2,l)!=1
assert (2*pow(p,10,l)-1)%l==0
H,T=637890,853380
assert H%1980==330 and H%862==10 and T==lcm(1980,862)
assert (2*pow(p,H,l)-1)%l==0 and (2*pow(p,330,l)-1)%l!=0

n,E=4259**2,1209556
assert R%E==40 and M%E==0 and power(E,n)==(1,0)
Z=power(80,n)[1]
assert (2*(500*Z**4+180*Z*Z)+73)%n==4259*4017
print("PASS: two integral Pell charts, infinite support cut, e=73")
