from math import gcd, isqrt, lcm, prod

F = (73,1181,29,5501,53,956353,5301533)
labels = (20748,45220,13260,184756,15708,20020,12540)
T = 3**34884
N1,r = divmod(185*(T*T+1)+306*T,26**2*17)
N2,s = divmod(185*(T*T+1)-306*T,8**2*17)
C1,t = divmod(N1,2956614893)
C2,v = divmod(N2,353*1093*3557)
assert r==s==t==v==0 and gcd(C1,C2)==1
assert all(gcd(c,2*3*5*13*17*37*53*73)==1 for c in (C1,C2))
R = 3**45216*353*1093*3557*2956614893*C1*C2
h = 185**2

b,c = 3**46189,3**11305
A,B = (b*b-c*c)//2,(b*b+c*c)//2
assert A%104==B%153==0
assert R==(A//104)**2+(B//153)**2

def norm(z):
    return z[0]**2+z[1]**2

def conjugate(z):
    return z[0],-z[1]

def mul(z,w):
    a,b=z
    c,d=w
    return a*c-b*d,a*d+b*c

def ggcd(z,w):
    while w!=(0,0):
        a,b=mul(z,conjugate(w))
        n=norm(w)
        u=mul(w,((2*a+n)//(2*n),(2*b+n)//(2*n)))
        z,w=w,(z[0]-u[0],z[1]-u[1])
    return z

def raw(t,sign):
    return 13*(t+sign),4*(t-sign)

def extract(C,t,sign,p,J):
    assert gcd(C,p)==1 and J%p
    x=pow(-sign*t,J,C)
    y,total=1,0
    for _ in range(p):
        total=(total+y)%C
        y=y*x%C
    d=gcd(C,total)
    return d,gcd(C,pow(d,C.bit_length(),C))

def phase(G,t,sign):
    # Reducing t modulo G preserves the Gaussian gcd with G.
    z=raw(t%G,sign)
    g=ggcd(z,(G,0))
    assert norm(g)==G
    assert all(a%G==0 for a in mul(z,conjugate(g)))
    return g

def gaussian_digits(g,p):
    m=p*p
    i=next(j for j in range(p) if (j*j+1)%p==0)
    i+=p*(-((i*i+1)//p)*pow(2*i,-1,p)%p)
    assert (i*i+1)%m==0 and norm(g)%p==1
    a,b=g
    def digit(x):
        x%=m
        teich=pow(x%p,p,m)
        return (x*pow(teich,-1,m)%m-1)//p
    x,y=digit(a+i*b),digit(a-i*b)
    assert (x+y-(norm(g)-1)//p)%p==0
    return x,y,(x+y)%p

def read(d,p):
    m=p*p
    j=F.index(p)+1
    U=(h*d+(R%m)*pow(d,-1,m))*pow(2,-1,m)%m
    return all((v%p==0)==bool((i&j).bit_count()%2) and v!=0
               for i,e in enumerate(labels,1)
               for v in [(U*U-pow(3,e,m))%m])

anchors={}
for p,u,want in ((53,1372393753,[0,10,11,12]),
                 (73,385829,[0,2,5,47])):
    m=p*p
    d=u*(C2%m)%m
    anchors[p]=d
    assert d=={53:1519,73:330}[p]
    bad=[r for r in range(p) if not read(d*(1+p*r)%m,p)]
    assert bad==want
    J=lcm(*range(1,129),8721,8,7,88,889,1049,9151,*F)
    while J%p==0:
        J//=p
    result=[extract(C,T,sign,p,J)
            for C,sign in ((C1,1),(C2,-1))]
    assert result==[(1,1),(1,1)]
    print("literal",p,J.bit_length(),result,bad)

def lift_exact(q,m,period,sign,e):
    # The step at level r multiplies T by 1+q^r*a mod q^(r+1).
    a=(pow(3,period,q*q)-1)//q
    assert pow(3,period,q)==1 and a
    step=period
    for r in range(1,e+1):
        M=q**(r+1)
        t=pow(3,m,M)
        f=(185*(t*t+1)+sign*306*t)%M
        assert f%(M//q)==0
        slope=t*a*(370*t+sign*306)%q
        digit=-(f//(M//q))*pow(slope,-1,q)%q
        m+=step*(digit if r<e else int(digit==0))
        step*=q
    return m

for p,q,m,period,J,k,e,want in (
        (53,30529,1476,3816,1,53,44,10),
        (73,1753,356,876,6,438,67,2)):
    assert all(q%d for d in range(2,isqrt(q)+1))
    assert gcd(C1*C2,q)==1
    sign=1
    t=pow(3,m,q*q)
    x=(-t)%q
    assert pow(x,k,q)==1
    assert all(pow(x,j,q)!=1 for j in range(1,k))
    assert extract(q,t,sign,p,J)==(q,q)
    g=phase(q,t,sign)
    a,b,carry=gaussian_digits(g,p)
    assert gaussian_digits(conjugate(g),p)==(b,a,carry)
    print("oriented control",p,q,g,(a,b,carry))

    m1=lift_exact(q,m,period,sign,e)
    assert (m1-m)%period==0
    t=pow(3,m1,q**(e+1))
    n=norm(raw(t,sign))
    assert n%q**e==0 and n%q**(e+1)!=0
    d,G=extract(q**e,t,sign,p,J)
    assert (d,G)==(q,q**e)
    g=phase(G,t,sign)
    assert gaussian_digits(g,p)[2]==want

    d=anchors[p]
    assert not read(d*(1+p*want)%(p*p),p)
    assert read(d*(1-p*want)%(p*p),p)
    print("exact depth",p,e,m1.bit_length(),want,(-want)%p)
