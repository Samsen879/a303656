from math import gcd
import sys

E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g=gcd(E,S)
d,rem=divmod(S,657*275*g)
assert (g,rem,d.bit_length(),gcd(d,330))==(600836544,0,755,1)
if "--emit" in sys.argv:
    print(d,g)
    raise SystemExit

p=8566145281
M=p*p
ps=(2,3,5,7,11,29,37)
assert p-1==256*81*5*7*11*29*37
assert pow(19,p-1,p)==1 and all(gcd(pow(19,(p-1)//q,p)-1,p)==1 for q in ps)
def lift(z,f,df):
    assert f(z)%p==0
    return (z-p*(f(z)//p)*pow(df(z),-1,p))%M
def tr(z,m):
    return (z+pow(z,-1,m))%m
lam=(3+lift(2397345321,lambda z:z*z-10,lambda z:2*z))**2%M
assert gcd(tr(pow(lam,15*g*d,M),M)-1,M)==p
f=lambda z: (((z+356)*z+49286)*z+356)*z+1
df=lambda z: ((4*z+1068)*z+98572)*z+356
u,v=(lift(z,f,df) for z in (4706502153,1680348962))
assert f(u)%M==f(v)%M==0 and (tr(u,p)+tr(v,p)+356)%p==0
d0=1073
O=pow(lam,10*E,M)
G0=pow(lam,-40320,M)
H=-pow(lam,-20160,M)%M
om=pow(O,3*d0,p)
x,y=pow(u,4032,M),pow(v,63360,M)
x,y=(z if pow(z,3*d0,p)==om else pow(z,-1,M) for z in (x,y))
assert pow(x,3*d0,p)==pow(y,3*d0,p)==pow(H,3*d0,p)==om
assert pow(x,9,p)==pow(G0,9*69,p) and pow(y,9,p)==pow(G0,9*44,p)
assert pow(G0,9*d0,p)==1 and all(pow(G0,9*d0//q,p)!=1 for q in (3,29,37))
for h,r,trace,nxt in ((29,-1,1198884842,1329264973),(37,-4,4518005632,2258200142)):
    z=pow(x,r,M)*pow(y,2,M)%M
    rho=z*pow(H,-1,M)%M
    assert d0//gcd(d0,138*r+175)==h
    assert pow(rho,3,p)!=1 and pow(rho,3*h,M)==1+p*nxt
    assert tr(pow(z,3*h,p),p)==tr(pow(H,3*h,p),p)==trace
    other=d0//h
    assert tr(pow(z,3*other,p),p)!=tr(pow(H,3*other,p),p)
print("PASS both native controls")
