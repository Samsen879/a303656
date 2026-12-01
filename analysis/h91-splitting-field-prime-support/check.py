from math import gcd, isqrt, prod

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

def F(x):
    return x**4+356*x**3+49286*x*x+356*x+1

def dF(x):
    return 4*x**3+1068*x*x+98572*x+356

def lift(x,f,df):
    m=p
    for _ in range(4):
        assert f(x)%m==0
        x+=m*(-(f(x)//m)*pow(df(x),-1,p)%p)
        m*=p
    assert f(x)%m==0
    return x

for r,c,labels,chi in [(p,22,(457,2017),1),
                        (64523831,70,(457,2017),1),
                        (3969943,88,(197,229),-1)]:
    h=prod(labels)
    assert all(all(x%d for d in range(2,isqrt(x)+1)) for x in (r,*labels))
    assert r%4==3 and all(l%4==1 for l in labels) and gcd(B,r*h)==1
    assert r==c*h+chi and pow(250,(r-1)//2,r)==chi%r
    assert pell(S*h,r)==(1,0)
    assert all(pell(S*(h//l),r)!=(1,0) for l in labels)
    x,z=pell(S*h,r*r)
    assert x==1 and z%r==0 and z!=0
assert pow(-11%3969943,(3969943-1)//2,3969943)==3969942

r=64523831
d=pow(-11%r,(r+1)//4,r)
s=pow(250,(r+1)//4,r)
assert d*d%r==(-11)%r and s*s%r==250
for sign,expected in [(1,(1,r-1)),(-1,(1,1))]:
    A=(-9+2*sign*d)*pow(50,-1,r)%r
    B0=(-44+10*sign*d)%r
    assert tuple(pow(x,(r-1)//2,r) for x in (A,B0))==expected
a=(-89+20*d)%r
assert pow((a*a-1)%r,(r-1)//2,r)==r-1
C=pow(39480499+2496966*s,2*(E+S*b),r)
roots=[36521107,15576775]
assert all(F(x)%r==0 for x in roots)
assert [pow(x*pow(C,-1,r),D,r) for x in roots]==[34091365,56945431]

m=p**5
s=lift(pow(250,(p+1)//4,p),lambda x:x*x-250,lambda x:2*x)
g=39480499+2496966*s
n=E+S*(b+B*53566)
y=pow(g,2*n,m)
phases=[53566,341072,534570,822076]
roots={pow(g,2*(E+S*(b+B*j)),p) for j in phases}
assert roots=={20060040,6713624,1979337,11804481}
assert all(F(x)%p==0 for x in roots)
assert sum(j<53567 for j in phases)==1
factors=[(pow(y,e,m)*pow(lift(x,F,dF),-1,m)-1)%m
         for e in (1,-1) for x in roots]
assert sum(z%p==0 for z in factors)==2
assert all(z%(p*p)!=0 for z in factors)
z=pell(n,m)[1]
W=(100*z**4+36*z*z+5)%m
assert gcd(D,2*n)==1 and W%(p*p)==7686968*p
assert prod(pow(z,2,m) for z in factors)%m==pow(10000*W,4,m)==11067004*p**4
print("PASS")
