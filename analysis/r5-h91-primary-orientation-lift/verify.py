from math import gcd, isqrt

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
p,D = 66587,13*197
L,T = 811*1621,10079*161263
B,b,b1 = L*T,399680053537090,164173111501573816375449

def mul(a,b,m):
    x,z=a
    y,w=b
    return (x*y+250*z*w)%m,(x*w+y*z)%m

def pell(n,m):
    a,g=(1,0),(39480499,2496966)
    while n:
        if n&1:
            a=mul(a,g,m)
        g=mul(g,g,m)
        n//=2
    return a

def W(t,m):
    z=pell(E+S*t,m)[1]
    return (100*z**4+36*z*z+5)%m

assert all(all(n%d for d in range(2,isqrt(n)+1)) for n in (p,13,197))
assert p-1==2*13**2*197 and gcd(p*D,B)==1 and B%2
assert (b1-b)%(L*D*p)==0 and b1%T==0
assert pell(S*D*p,p*p)==(1,0)
assert pell(S*B,161263**2)==(1,0) and W(b1,161263)==55800
assert pell(S*B,1621**2)==(1,0) and W(b1,1621**2)==1224*1621

s=pow(250,(p+1)//4,p)
assert s*s%p==250
g=(39480499+2496966*s)%p
G=pow(g,2*S*B,p)
assert pow(G,D,p)==1 and pow(G,197,p)!=1
def C(j):
    return pow(g,2*(E+S*(b1+B*j)),p)
def tr(x):
    return (x+pow(x,-1,p))*pow(2,-1,p)%p
def reads(x):
    return tuple(pow(x,(p-1)//q,p) for q in (2,13,197))

a,ai=1753,34528
assert a*ai%p==1 and tr(a)==51434
assert (51434+14975+178)%p==0 and (51434*14975-12321)%p==0
assert pow((14975**2-1)%p,(p-1)//2,p)==p-1
assert reads(a)==(1,34406,22588)
assert reads(ai)==(1,50247,3847)
assert reads(C(134))==(1,34406,3847)
assert reads(C(127))==reads(a)
assert (tr(pow(a,5460,p))-tr(pow(C(134),5460,p)))%p==17626
assert C(1900)==a and 1900%197==127

t,step=b1+B*1900,B*D
assert W(t,p*p)==54292*p
assert W(t+step,p*p)==((54292+19477)%p)*p
assert tuple(x%p for x in pell(S*step,p*p))==(1,0)
assert pell(S*step*p,p*p)==(1,0)
assert -54292*pow(19477,-1,p)%p==66509
assert W(t+step*66509,p**3)==13712*p*p

r=4259
z=pell(E,r*r)[1]
assert pell(S,r*r)==(1,0)
assert (2*(500*z**4+180*z*z)+73)%(r*r)==4017*r
print("PASS")
