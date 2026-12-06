from math import gcd, isqrt

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g = gcd(E,S)
B = S//g
s,d,p = 657,1503,189377
assert g==600836544 and B%d==B%s==0 and gcd(s,B//s)==1
assert all(p%i for i in range(2,isqrt(p)+1))
Ep = E+181*(S//d)
k = Ep//g
assert gcd(Ep,S)==g and (E//g%d,k%d)==(436,296)

def D(n,t,m):
    a,b=2,t
    for bit in bin(n)[2:]:
        x=(a*b-t)%m
        if bit=="1": a,b=x,(b*b-2)%m
        else: a,b=(a*a-2)%m,x
    return a%m

def F(x): return x*x+356*x+49284
t1=4*39480499**2-2
t=D(g,t1,p)
assert t==13004
assert [D(i,t,p) for i in (d,d//3,d//167)]==[2,189376,185049]
assert F(D(E,t1,p))%p==167593
q=D(Ep,t1,p*p)
assert q==12875444128 and q%p==80652
assert F(q)%(p*p)==10000*85173*p%(p*p)

C=B//s
c=pow(k,-1,C)+C                     # comparison row (s*c,s*g)
n=(c*k-1)//C
assert c*k-1==n*C and n%s==380 and gcd(n,s)==1
assert gcd(s*c,B)==s and (s*c*Ep-s*g)%S==0
r,w=(c*k-1)%d,(c*k+1)%d
assert (c%d,r,w)==(1147,1336,1338)
assert [D(i,t,p) for i in (9*r,3*r,s*w)]==[2,189376,120029]
X,Y=D(c%d,q%p,p),t
assert (X,Y)==(155468,13004)
assert [(D(i,X,p)-D(i,Y,p))%p for i in (1,3,9)]==[142464,148561,0]

print('P9 changed-origin control passed')
