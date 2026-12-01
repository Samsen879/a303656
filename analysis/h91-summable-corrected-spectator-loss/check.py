from fractions import Fraction as Q
from math import gcd, isqrt

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400

def mul(A, B, m):
    x,z = A
    y,w = B
    return (x*y+250*z*w)%m, (x*w+z*y)%m
def pell(n,m):
    a,b = (1,0),(39480499,2496966)
    while n:
        if n&1: a=mul(a,b,m)
        b=mul(b,b,m)
        n//=2
    return a
def W(z):
    return 100*z**4+36*z*z+5
def w(t,m):
    return W(pell(E+S*t,m)[1])%m
def row(r,d,hits):
    assert r%4==3 and all(r%j for j in range(2,isqrt(r)+1))
    A,G=pell(E,r),pell(S,r)
    R=A
    got=[]
    for t in range(d):
        if W(R[1])%r==0: got.append(t)
        R=mul(R,G,r)
        assert (R==A)==(t==d-1)
    assert got==hits
    x,z=pell(S*d,r*r)
    assert x==1 and z%r==0 and z
    for t in hits:
        x,z=pell(E+S*t,r)
        assert (400*z**3+72*z)*x%r
def target(r,d,t,c):
    assert pell(S*d*r,r*r)==(1,0) and w(t,r*r)==c*r

L=811*1621
assert pell(S*L,1621**2)==(1,0) and w(43494,1621**2)==1224*1621
r,s=3547,13003
row(r,197,[88,166])
row(s,197,[90,164])
assert (r-1,s-1)==(18*197,66*197)
assert all(pow(250,(p-1)//2,p)==1 for p in (r,s))
target(161263,10079,3013,99101)
assert gcd(L,10079*161263)==gcd(L*10079*161263,197*r*s)==1
a,b=Q(2*r,197*(r+1)),Q(2*s,197*(s+1))
assert b/(1-a)>b>0 and (1-a)*(1-b/(1-a))==1-a-b

r,s=10079,161263
row(r,5039,[3043,3975])
row(s,r,[3013,5656])
target(286163,143081,62821,109361)
ms=(L,143081*286163,229*5039)
assert all(gcd(x,y)==1 for i,x in enumerate(ms) for y in ms[i+1:])
assert all(gcd(m,r*s)==1 for m in ms)
assert pell(S*229*5039,5039**2)==(1,0)
assert w(3043,r*r)==4026*r and w(3043+5039*1385,r*r)==0
assert (3043+5039*1385)%r==7390 not in (3013,5656)
print("PASS")
