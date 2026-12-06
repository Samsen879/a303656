from math import gcd, isqrt

def mul(z,w):
    a,b=z
    c,d=w
    return a*c-b*d,a*d+b*c

def conj(z): return z[0],-z[1]
def norm(z): return sum(t*t for t in z)

def orbit(z):
    return {(s*a,t*b) for a,b in (z,z[::-1])
            for s in (1,-1) for t in (1,-1)}

def crt(a,m,b,q):
    return a+m*((b-a)*pow(m,-1,q)%q)

def lift(n,p,e,r):
    assert r%p and (n-r*r)%p==0
    m,iv=p,pow(2*r,-1,p)
    for _ in range(1,e):
        r+=m*((n-r*r)//m*iv%p)
        m*=p
    assert (n-r*r)%m==0
    return r

def block(z,w):
    D=norm(z)
    assert D==norm(w) and D%2 and gcd(*z)==gcd(*w)==1
    u,v=mul(w,conj(z))
    g=gcd(D,u,v)
    d=D//g
    a,b=u//g,v//g
    assert a*a+b*b==d*d and gcd(d,a,b)==1 and gcd(g,d)==1
    if a%2==0:
        a,b=b,a
    x,y=(d+a)//2,(d-a)//2
    s,t=isqrt(x),isqrt(y)
    assert x+y==d and s*s==x and t*t==y
    return g,d,(s,t)

N=3**540+5**270+7986363-3**113-5**200
S=39929
C,rem=divmod(N,441*S)
assert rem==0 and C.bit_length()==832
assert gcd(C,2*3*5*7*S)==1 and isqrt(C)**2!=C
assert S==100**2+173**2 and all(S%d for d in range(2,isqrt(S)+1))
n=S*C
R=isqrt(n)
W=125*3**64*(1<<16)
L=R-W+1
assert L>0 and 992**2*C<25*L*L

panel=[(3,64),(5,3),(7,8),(S,2)]
U=1
for p,e in panel:
    U*=p**e

def near(seed):
    # 另造有实际本原坐标的近尺度目标，匹配字面模数据。
    goal=C*pow(seed,-1,U)%U
    a,b,M=0,0,1
    for p,e in panel:
        q=p**e
        if p==S:
            i=lift(-1,S,e,173*pow(100,-1,S)%S)
            x=(1+goal)*pow(2,-1,q)%q
            y=(1-goal)*pow(2*i,-1,q)%q
        else:
            x=next(x for x in range(p)
                   if any((goal-x*x-y*y)%p==0 for y in range(1,p)))
            r=next(y for y in range(1,p) if (goal-x*x-y*y)%p==0)
            y=lift(goal-x*x,p,e,r)
        assert (x*x+y*y-goal)%q==0
        a,b=crt(a,M,x,q),crt(b,M,y,q)
        M*=q
    for q in (2,13,17):
        a,b=crt(a,M,1,q),crt(b,M,0,q)
        M*=q
    k=isqrt(C//(25*seed))
    x=a+M*((3*k-a)//M)
    y=b+M*((4*k-b)//M)
    while gcd(x,y)!=1:
        y+=M
    assert gcd(norm((x,y)),2*13*17*S)==1
    assert seed*norm((x,y))%U==C%U
    return x,y

w=near(1)
D=norm(w)
assert D!=C and abs(D-C)<C//10**20
points={mul(pi,z) for pi in ((100,173),(100,-173)) for z in orbit(w)}
assert len(points)==16 and all(norm(z)==S*D for z in points)
assert max(max(map(abs,z)) for z in points)<isqrt(S*D)-W+1
print("matched angular control",len(points))

w=near(221)
z,z1=mul((5,14),w),mul((10,11),w)
D=norm(z)
assert D==221*norm(w) and D%U==C%U and D!=C
assert abs(D-C)<C//10**20 and z1 not in orbit(z)
g,d,xy=block(z,z1)
assert d==13 and g==D//13 and norm(xy)==13 and C%d==9
g1,d1,xy1=block(z,conj(z1))
assert (g1,d1)==(d,g) and norm(xy1)==g
assert block(z,z[::-1])[1] in (1,D)

a,b=mul(z1,conj(z))
assert (a//g,b//g,d)==(12,-5,13)
assert any(v%13 for v in mul((12,-5),(100,173)))
print("quotient factor",d,"saturated",gcd(g,d),"literal remainder",C%d)
