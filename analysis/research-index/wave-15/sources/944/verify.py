from math import isqrt

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
I=(1,0)

def pell(n,q):
    def mul(a,b):
        x,y=a
        u,v=b
        return (x*u+250*y*v)%q,(x*v+y*u)%q
    a,g=I,(39480499,2496966)
    while n:
        if n&1:
            a=mul(a,g)
        g=mul(g,g)
        n//=2
    return a

def T(z):
    return 500*z**4+180*z*z

def D(z):
    return 50*z**4+18*z*z+1

forms=set()
for a in (2,4,6):
    for b in range(-a//2,a//2+1):
        c,r=divmod(31+b*b,a)
        if r==0 and a<=c and c%2==0:
            forms.add((a,b,c))
assert forms=={(2,-1,16),(2,1,16),(4,-1,8),(4,1,8)}

def reduce(a,b,c):
    while True:
        if a>c:
            a,c=c,a
        k=(2*b+a)//(2*a)
        if not k:
            return a,b,c
        c,b=c-2*k*b+k*k*a,b-k*a

# Genuine Pell control outside the protected progression.
Y,Z=39480499,2496966
assert Y*Y-250*Z*Z==1
x,y=43979859840275,3071306584728
assert x*x+y*y==D(Z)
U,V,H=5*(x+y),5*(x-y),9+50*Z*Z
a,b,c=H+U,V,H-U
assert a*c-b*b==31 and a%2==c%2==0
assert reduce(a,b,c)==(2,-1,16)
assert ((U+V)//10,(U-V)//10)==(x,y)
assert (x+3*y)**2+(3*x-y)**2==T(Z)+10

# Literal protected controls.
assert pell(2*R,4)==pell(2*M,4)==I
p=302851
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
assert (T(pell(2*R,p*p)[1])+10)%(p*p)==169568*p
assert pell(2*(R+6721*M),p)==I
assert 39480499+15*2496966>2**26

q=4259**2
assert pell(M,q)==I
for k in (0,6721):
    z=pell(2*(R+k*M),q)[1]
    assert (2*T(z)+73)%q==4017*4259
print("determinant-31 control, native veto, escape, and e=73 verified")
