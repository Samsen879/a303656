from math import isqrt

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def mul(a,b,q):
    y,z=a
    u,v=b
    return (y*u+250*z*v)%q,(y*v+z*u)%q

def pell(n,q):
    a,g=(1,0),(39480499,2496966)
    while n:
        if n&1:
            a=mul(a,g,q)
        g=mul(g,g,q)
        n//=2
    return a

def point(k,q):
    return pell(2*(R+M*k),q)

def P(k,q):
    return ((point(k,q)[0]**2+44)**2-1775)%q

def t(z):
    return 500*z**4+180*z*z

p,T=1319,659
assert p%4==3 and all(
    all(n%d for d in range(2,isqrt(n)+1)) for n in (p,T)
)
assert pell(2*M,p)!=(1,0)
assert pell(2*M*T,p*p)==(1,846*p)
a,g=point(0,p),pell(2*M,p)
roots=[]
for k in range(T):
    y,z=a
    S=(y*y+44)%p
    if (S*S-1775)%p==0:
        assert S==586 and pow(2*S%p,(p-1)//2,p)==p-1
        c=P(k,p*p)//p
        slope=1000*S*y*z*846%p
        j=-c*pow(slope,-1,p)%p
        assert P(k+T*j,p*p)==0
        roots.append((k,c,slope,j))
    a=mul(a,g,p)
assert roots==[(52,977,182,1002),(161,335,1137,241)]
assert pow(7100%p,(p-1)//2,p)==1
assert (t(point(52,p*p)[1])+2)%(p*p)==451*p

k=660370
assert k==52+T*1002
assert T*p*p==1146502499
assert pell(2*M*T*p*p,p**3)==(1,0)
assert P(k,p**3)==157*p*p
assert (t(point(k,p**3)[1])+2)%p**3==761*p*p
assert (1+985**2)%p==761

q=4259**2
assert pell(M,q)==(1,0)
assert (2*t(point(k,q)[1])+73)%q==4259*4017
print("Two chart vetoes, one raw veto, and one even-valuation control verified")
