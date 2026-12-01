from math import gcd, isqrt

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
b,B = 399680053537090,2136761495307287
p,r,D = 20278919,64523831,457*2017

def square_root(x,m):
    u=pow(x%m,(m+1)//4,m)
    return u if u*u%m==x%m else None

def F(x):
    return x**4+356*x**3+49286*x*x+356*x+1

def gamma(m):
    return (39480499+2496966*square_root(250,m))%m

def C(j,m):
    return pow(gamma(m),2*(E+S*(b+B*j)),m)

def tr(x,m):
    return (x+pow(x,-1,m))*pow(2,-1,m)%m

for m,c in [(p,22),(r,70)]:
    assert all(all(x%d for d in range(2,isqrt(x)+1))
               for x in (m,457,2017))
    assert m==c*D+1 and gcd(B,m*D)==1
    G=pow(gamma(m),2*S*B,m)
    assert pow(G,D,m)==1
    assert all(pow(G,D//l,m)!=1 for l in (457,2017))

x,z=1,0
for _ in range(5):
    x,z=19*x+60*z,6*x+19*z
assert (x,z)==(39480499,5*2496966)

d=square_root(-11,r)
assert square_root((-89+20*d)**2-1,r) is None
a=(-89-20*d)%r
v=square_root(a*a-1,r)
roots=[(a+v)%r,(a-v)%r]
assert roots==[36521107,15576775]
assert all(F(x)%r==0 for x in roots)
chars=[pow(x,(r-1)//5,r) for x in roots]
assert chars==[43965463,49143264]
assert all(pow(x,r+1,r)!=1 for x in chars)
assert pow(gamma(r),(r-1)//5,r)==1

a,ai,d,di=20060040,6713624,1979337,11804481
assert all(F(x)%p==0 for x in (a,ai,d,di))
assert a*ai%p==d*di%p==1 and tr(a,p)!=tr(d,p)
h=(p-1)//457
s,t=tr(pow(a*d,h,p),p),tr(pow(a*di,h,p),p)
def defect(j):
    z=tr(pow(C(j,p),2*h,p),p)
    return (z*z-2*s*t*z+s*s+t*t-1)%p
assert (s,t)==(1235545,12309354)
assert defect(0)==8176452 and defect(97)==0
assert 53566%457==97 and C(53566,p)==ai
print("PASS")
