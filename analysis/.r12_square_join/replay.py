from math import gcd, lcm, isqrt

def cert(N,a,b,h):
    g = gcd(a,b)
    assert a*a+b*b==N*h*h and gcd(g,h)==1 and N%(g*g)==0
    q = N//(g*g)
    r = (-(a//g)*pow(b//g,-1,q))%q if q>1 else 0
    assert (r*r+1)%q==0
    return g,q,r

def sat(x,Q):
    d = gcd(x,Q)
    while (t:=gcd(d*d,Q))!=d:
        d = t
    return d

def join(N,c1,c2):
    g1,q1,r1 = c1
    g2,q2,r2 = c2
    C,Q = gcd(q1,q2),lcm(q1,q2)
    g = gcd(g1,g2)
    assert g*g*Q==N
    b1,b2 = sat(q1//C,Q),sat(q2//C,Q)
    plus = sat(gcd(C,r1-r2),Q)
    minus = sat(gcd(C,r1+r2),Q)
    blocks = []
    r,m = 0,1
    for B,z in ((b1,r1),(b2,r2),(Q//(b1*b2),r1)):
        a,b = gcd(B,plus),gcd(B,minus)
        for v in (a,b,B//(a*b)):
            if v>1:
                assert (z*z+1)%v==0 and gcd(m,v)==1
                r += m*((z-r)*pow(m,-1,v)%v)
                m *= v
                blocks.append(v)
    assert m==Q and (r*r+1)%Q==0
    return g,Q,r,sorted(blocks)

def mul(u,v):
    a,b = u
    c,d = v
    return a*c-b*d,a*d+b*c

def ggcd(u,v):
    while v!=(0,0):
        a,b = u
        c,d = v
        n = c*c+d*d
        t = ((2*(a*c+b*d)+n)//(2*n),(2*(b*c-a*d)+n)//(2*n))
        x,y = mul(t,v)
        u,v = v,(a-x,b-y)
    return u

N = 65**2
g,Q,r,B = join(N,cert(N,105,1100,17),cert(N,-468,1001,17))
assert (g,Q,B)==(1,4225,[25,169])
a,b = ggcd((Q,0),(-r,1))
assert a*a+b*b==N and gcd(a,b)==1
assert cert(25,-7,24,5)[:2]==(1,25)

N = 65**3
V = (4,7)
def rot(z): return mul(z,(8,15))
c1 = cert(N,*rot(mul(mul(V,V),V)),17)
c2 = cert(N,*rot(mul((65,0),mul((2,-1),(3,2)))),17)
assert c1[:2]==(1,65**3) and c2[:2]==(65,65)
assert join(N,c1,c2)[3]==[125,2197]
assert join(N,c1,cert(N,*rot(mul((65,0),V)),17))[3]==[65**3]

def lift(D,H,Q,g,r):
    e = 1 if D==21 else 2
    def xy(v):
        a,b = v
        return (a,b) if e==1 else (2*a+b,b)
    def dot(u,v):
        a,b = xy(u)
        c,d = xy(v)
        return a*c+D*b*d
    rho = r%Q if e==1 else (1+r)*pow(2,-1,Q)%Q
    u,v = (Q,0),(-rho,1)
    while True:
        if dot(v,v)<dot(u,u):
            u,v = v,u
        A,B = dot(u,u),dot(u,v)
        if 2*abs(B)<=A:
            break
        t = (2*B+A)//(2*A)
        v = tuple(x-t*y for x,y in zip(v,u))
    if A!=Q*e*e:
        return None
    x,y = xy(u)
    for sign in (1,-1):
        a,b = sign*g*x,sign*g*y
        if (a-e*H)%(2*D*e)==0 and b%(2*e)==0:
            S,J = (H-a//e)//(2*D),b//(2*e)
            if S>0:
                return S,J

for D,g,a,b in ((21,29,2,5),(555,3677,14,59)):
    X0,H0 = 8-D,8+D
    Q = X0*X0+16*D
    r = -X0*pow(4,-1,Q)%Q
    assert g*H0%(2*D)==1 and g==a*a+b*b
    assert lift(D,1+2*D*Q,Q,1,r) is None
    assert lift(D,g*H0,Q,g,r)==(g,2*g)
    x,y = 2*(a+b),2*(b-a)
    assert x*x+y*y+D*g==g*H0 and x*a+y*b==2*g

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
def pell(n,q):
    def mul(u,v):
        a,b = u
        c,d = v
        return (a*c+250*b*d)%q,(a*d+b*c)%q
    a,b = (1,0),(39480499,2496966)
    while n:
        if n&1:
            a = mul(a,b)
        b = mul(b,b)
        n //= 2
    return a

assert pell(R,15540)==(1,9324) and pell(M,15540)==(1,0)
k = 14809874775616
for p,D,C,t,x,n in ((79,555,30,68,829,1261),
                     (10374487,21,150,7974568,37,25)):
    assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
    q = p**3
    y,w = pell(R+M*k,q)
    u = 2*y*w*pow(3,-1,q)%q
    assert (3+3*C*u*u)%q==p*p*t and 0<t<p
    assert (pow(p,-1,2*D),pow(p*p,-1,4*D))==(x,n)
    assert x*x%(4*D)==n!=1

q = 4259**2
assert pell(M,q)==(1,0)
y,w = pell(R,q)
Z = 2*y*w%q
assert (2*(500*Z**4+180*Z*Z)+73)%q==4259*4017
print("PASS: square join, both maximal orders, literal ray shifts, e=73")
