from math import gcd, isqrt

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
b,B = 399680053537090,2136761495307287
p,D = 20278919,457*2017

def mul(a,b,m):
    x,z=a
    y,w=b
    return (x*y+250*z*w)%m,(x*w+y*z)%m

def pell(k,m):
    a,g=(1,0),(39480499,2496966)
    while k:
        if k&1:
            a=mul(a,g,m)
        g=mul(g,g,m)
        k//=2
    return a

def n(j):
    return E+S*(b+B*j)

def read(j,m):
    z=pell(n(j),m)[1]
    return (100*z**4+36*z*z+5)%m

def F(x):
    return x**4+356*x**3+49286*x*x+356*x+1

assert all(all(r%d for d in range(2,isqrt(r)+1)) for r in (p,457,2017))
assert p==22*D+1 and p%4==3 and 457%4==2017%4==1
assert gcd(B,D*p)==1 and pell(S*D,p)==(1,0)
assert all(pell(S*(D//ell),p)!=(1,0) for ell in (457,2017))
for r,c in ((1621,1224),(161263,99101)):
    assert pell(S*B,r*r)==(1,0) and read(0,r*r)==c*r

m=p*p
s=pow(250,(p+1)//4,p)
s=(s+p*((250-s*s)//p)*pow(2*s,-1,p))%m
assert s*s%m==250
gamma=(39480499+2496966*s)%m
C,G=pow(gamma,2*n(0),m),pow(gamma,2*S*B,m)
eta=10195007
assert pow(G,D,m)==1+p*eta
phases=[53566,341072,534570,822076]
roots={C*pow(G,j,p)%p for j in phases}
assert len(roots)==4 and all(F(x)%p==0 for x in roots)
assert [j for j in phases if j<53567]==[53566]

j,a,k,q=53566,413,302,24
assert gcd(D,2*n(j))==1 and a*j==k+q*D
assert min(h+min(h*j%D,-h*j%D) for h in range(1,716))==715
assert read(j,m)==7686968*p and read(j+1,p)!=0
u=C*pow(G,j,p)%p
slope=4*u**3+1068*u*u+98572*u+356
alpha=(u-p*(F(u)//p)*pow(slope,-1,p))%m
assert F(alpha)%m==0
base=pow(C,a,m)*pow(G,k,m)%m
assert pow(alpha,a,m)*pow(base,-1,m)%m==1+6729172*p
assert q*eta%p==1333140
assert (q+a*5419299)*eta%p==6729172
assert read(j+D*5419299,p**3)==364581*p*p

def comparison(j):
    return (pell(2*S*B*j,m)[0]-pell(2*S*B,m)[0])%m

assert comparison(j)%p!=0
assert comparison(D+1)==255036243047818
assert comparison(D+1)%p==0
print("PASS")
