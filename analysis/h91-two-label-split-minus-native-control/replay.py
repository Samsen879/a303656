from math import gcd, isqrt

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g = gcd(E,S)
C = S//(657*g)
assert g==600836544 and S==657*g*C and gcd(C,657)==1

def D(n,t,m):
    x,y=2,t
    for b in bin(n)[2:]:
        z=(x*y-t)%m
        if b=="1": x,y=z,(y*y-2)%m
        else: x,y=(x*x-2)%m,z
    return x

def T(n,m,half=False):
    a=78960998
    return D(n,a if half else a*a-2,m)

def F(t): return t*t+356*t+49284

p=67763063787851521
qs=(29,137,293,1187)
r0=29*137*293*1187
r2=11*43*r0
r1=5*r2
ps=(2,3,5,11,43,*qs)
assert all(all(q%d for d in range(2,isqrt(q)+1)) for q in ps)
assert p-1==256*81*r1 and C%r1==0 and gcd(p,C)==1
# An element of order p-1 in the unit group proves p prime.
assert pow(14,p-1,p)==1
assert all(pow(14,(p-1)//q,p)!=1 for q in ps)

t1,t2=39045915238913418,28717148548937747
s,w=21627409097765295,1668422469232009
def ch(a): return pow(a%p,(p-1)//2,p)
assert ch(10)==ch(23)==ch(-11)==1
assert s*s%p==5 and w*w%p==759
assert ch(3+2*s)==ch(3-2*s)==ch(w-22)==ch(-w-22)==1
assert t1!=t2 and all(F(t)%p==0 and ch(t-2)==ch(t+2)==1
                      for t in (t1,t2))
for t,r,pp in ((T(g,p),r0,qs),(t1,r1,(5,11,43,*qs)),
               (t2,r2,(11,43,*qs))):
    assert D(9*r,t,p)==2
    assert all(D(9*r//q,t,p)!=2 for q in (3,*pp))

P=p*p
assert T(3*g*C,P,True)==1+p*35172907743747521
assert T(3*g*r0,P,True)==1+p*37471149270967435
assert F(T(E,p))%p==23928454705157372
for t,r,k in ((t1,r1,30467127093683503),(t2,r2,18826243829447505)):
    a=(t-p*((F(t)//p)*pow(2*t+356,-1,p)%p))%P
    assert F(a)%P==0 and (D(3*r,a,P)+1)%P==p*k

z=T(g*C,p)
assert E//g%9==4 and (2-z-z*z)%p==D(C,t2,p)
assert D(C,t1,p)!=D(C,t2,p)
v=25*11*43
u=C//v
assert u*v==C and gcd(u,v)==1
target=D((E//g)%(9*v),T(g*u,p),p)
assert ((D(u,t1,p)-target)*(D(u,t2,p)-target))%p==42228749115178320
print("split-minus two-label overlap and frozen rejection verified")
