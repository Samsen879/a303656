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
A, B, C = (5039,229), 10079, 161263
p,d = A
assert prime(p) and prime(d)
step = pp(S*d,p*p)
assert pp(S,p)!=(1,0) and pp(S*d,p)==(1,0)
assert step[0]==1 and step[1]%p==0 and step[1]
assert not phases(p,d)
assert lifts(B,5039)[0][-1]==7390
assert phases(C,10079)==[3013,5656]
assert 7390 not in phases(C,10079)
ladder = 811*1621
reference = pp(E+3043*S,p*p)
for t, has_read, desired in [
    (104123142233293159804, True, (2,0)),
    (1387935965718397115227, True, (1,1)),
    (1413378384843020981536, False, (0,1)),
]:
    assert t%ladder==43494
    assert (pp(E+t*S,p*p)==reference)==has_read
    assert (val(t,B),val(t,C))==desired
print('PASS: original order and lift, actual three-row failure and all three proper frozen pairs')
