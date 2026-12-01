from math import gcd,isqrt
E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
G=(39480499,2496966)
def mul(A,B,m):
 x,z=A;y,w=B
 return ((x*y+250*z*w)%m,(x*w+z*y)%m)
def pp(n,m):
 a=(1,0)
 for b in bin(n)[2:]:
  a=mul(a,a,m)
  if b=='1':a=mul(a,G,m)
 return a
def W(z):return 100*z**4+36*z*z+5
def prime(p):return p>1 and all(p%j for j in range(2,isqrt(p)+1))
from math import lcm
def crt(a,b,m,n):
    assert gcd(m,n)==1
    return a + m*((b-a)*pow(m,-1,n)%n)
def val(a,p):
    return next(k for k in range(1,20) if W(pp(E+a*S,p**k)[1])%(p**k)) - 1
def phases(p,d):
    assert prime(p) and p%4==3 and ((p+1)%d==0 or (p-1)%d==0)
    A=pp(S,p)
    z=pp(E,p)
    hits=[]
    for t in range(d):
        if W(z[1])%p==0: hits.append(t)
        z=mul(z,A,p)
    assert z==pp(E,p)
    if prime(d): assert A!=(1,0)
    return hits
def lifts(p,d):
    mod=p*p
    g,h=pp(S*d,mod)
    assert g==1 and h%p==0 and h
    out=[]
    for a in phases(p,d):
        x,z=pp(E+a*S,mod)
        y=(W(z)%mod)//p
        m=((400*z*z+72)*z*x*(h//p))%p
        assert m and val(a,p)>=1
        j=(-y*pow(m,-1,p))%p
        assert val(a+d*j,p)>=2
        out.append((a,y,m,(a+d*j)%p))
    return out
from fractions import Fraction
B,C,D=10079,161263,286163
assert [(a,u) for a,_,_,u in lifts(B,5039)]==[(3043,7390),(3975,1279)]
assert phases(C,10079)==[3013,5656]
assert val(3013,C)==1
assert gcd(5039,811*1621*B*C)==1
assert all((3013-k)%B for k in (7390,1279))
assert Fraction(5039-2,5039)==Fraction(5037,5039)
assert prime(D) and pp(S*143081,D)==(1,0) and val(62821,D)==1
assert gcd(811*1621*143081*D,229*5039*C*B)==1
assert gcd(B,229*5039*C)==1
assert all(r not in (3013,5656) for r in (7390,))
for q,d in ((B,5039),(C,10079),(D,143081)):
    assert pp(S*d*q,q*q)==(1,0)
# Holding these period residues fixes both target valuations uniformly.
period1=811*1621*B*C
assert val(crt(43494,3013,811*1621,B*C),C)==1
period2=811*1621*143081*D
a=crt(43494,62821,811*1621,143081*D)
a=crt(a,3043,period2,229*5039)
a=crt(a,0,period2*229*5039,C)
assert val(a,D)==1
print('PASS: literal periods, two fatal phases, and repaired free digit avoids both fatal prefixes')
