from math import isqrt

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def pell(n,q):
    def mul(a,b):
        y,z=a
        u,v=b
        return (y*u+250*z*v)%q,(y*v+z*u)%q
    a,g=(1,0),(39480499,2496966)
    while n:
        if n&1:
            a=mul(a,g)
        g=mul(g,g)
        n//=2
    return a

def S(Y): return Y*Y+44
def P(h,Y): return S(Y)**2-25*(81-5*h)
def quartic(h,Y,a): return 4*P(h,Y)-(a*a-2*S(Y))**2

for h,p,a,j in ((2,71,1,26),(10,31,3,12)):
    assert pell(2*R,p)==pell(2*M,p)==(1,0)
    assert (quartic(h,1,a)-j*j)%p==0 and j%p
    assert quartic(h,1,2)%32==4
assert pell(2*R,16)==pell(2*M,16)==(1,0)

for h,Y,a,j in ((2,1,10,30),(10,1,10,70)):
    assert quartic(h,Y,a)==j*j
    X,V=-a*a,a*j
    assert V*V==X*(X*X+4*S(Y)*X+100*(81-5*h))
    assert (S(Y)-a*a//2)**2+(j//2)**2==P(h,Y)

for h,Y,x,y in (
    (2,20001,310562285,252156905),
    (10,9601,88885555,24420715),
):
    a=P(h,Y)
    assert a==x*x+y*y and Y%16==1
    assert a%121==0 and a%1331
    assert pow(2*S(Y)%11,5,11)==10

p=302851
q=p*p
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
Y,Z=pell(2*R,q)
assert (Y,Z)==(86278532626,73456975370)
assert P(10,Y)%q==299281*p
assert (500*Z**4+180*Z*Z+10)%q==169568*p

q=4259**2
assert pell(M,q)==(1,0)
Z=pell(2*R,q)[1]
assert (2*(500*Z**4+180*Z*Z)+73)%q==4259*4017
print("Genus-one controls, strict chart veto at 11, and protected +10 veto verified")
