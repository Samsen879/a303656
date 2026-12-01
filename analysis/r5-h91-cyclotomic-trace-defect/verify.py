from math import gcd

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
r,h = 20278919,457*2017
p,q = 10079,161263
b = 1239686522353104400602152
B = (811*1621)*5039*p*q*q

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

mods=(1621**2,p,q**3)
assert [W(b,m) for m in mods]==[1224*1621,2240,73016*q*q]
assert all(pell(S*B,m)==(1,0) for m in mods)
assert r-1==22*h and gcd(B,h*r)==1
assert pell(S*h,r)==(1,0)
assert all(pell(S*(h//l),r)!=(1,0) for l in (457,2017))

m=r*r
s=pow(250,(r+1)//4,r)
assert s*s%r==250
s=(s+r*((250-s*s)//r)*pow(2*s,-1,r))%m
g=(39480499+2496966*s)%m
assert pow(g,r-1,m)==1+7989732*r

def F(x):
    return x**4+356*x**3+49286*x*x+356*x+1

data=[
    (680425,6713624,2398560,18461416,8693711),
    (911477,1979337,2715625,10815610,11801821),
    (428206,11804481,2715625,7728411,11241814),
    (659258,20060040,2398560,82605,5601000),
]
repairs=[]
assert len({row[1] for row in data})==4
for f,x,trace_factor,k,coef in data:
    assert pow(g,2*(E+S*f),r)==x and F(x)%r==0
    assert pow(x,h,r)==1 and all(pow(x,h//l,r)!=1 for l in (457,2017))
    dF=4*x**3+1068*x*x+98572*x+356
    alpha=(x-r*(F(x)//r)*pow(dF,-1,r))%m
    assert F(alpha)%m==0
    ah=pow(alpha,h,m)
    den=(pow(alpha,457,m)-1)*(pow(alpha,2017,m)-1)
    Phi=(ah-1)*(alpha-1)*pow(den,-1,m)
    assert Phi*pow(alpha,-(456*2016//2),m)%m==r*trace_factor
    t=b+B*((f-b)*pow(B,-1,h)%h)
    target=22*((ah-1)//r)*pow(2*7989732,-1,r)%r
    assert k==(target-E-S*t)*pow(S*B*h,-1,r)%r
    t+=B*h*k
    assert W(t,r**3)==coef*r*r
    repairs.append(t)
assert min(repairs)==132210101314534244969549063350065907
print("PASS")

from math import isqrt
assert all(all(q%d for d in range(2,isqrt(q)+1)) for q in (20278919,457,2017))
r=4259
z=pell(E,r*r)[1]
assert pell(S,r*r)==(1,0)
assert (2*(500*z**4+180*z*z)+73)%(r*r)==4017*r
