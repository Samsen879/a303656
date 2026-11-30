from fractions import Fraction as F
from math import gcd, isqrt

def lift(A,p,E,y=1):
    assert y%p and (A-y*y)%p==0
    q,z=p,pow(2*y,-1,p)
    for _ in range(1,E):
        y+=q*((A-y*y)//q*z%p)
        q*=p
    assert (A-y*y)%q==0
    return y

def fs(n,m,a,b):
    tot=0
    while True:
        q,a=divmod(a,m)
        r,b=divmod(b,m)
        tot+=q*n*(n-1)//2+r*n
        y=a*n+b
        if y<m:
            return tot
        n,b=divmod(y,m)
        m,a=a,m

def shadow(T,Q,A,B,q,L,H,errors,emit):
    low=q*L-sum(max(0,u) for u in errors)
    high=q*H-sum(min(0,u) for u in errors)
    assert 0<=high-low<Q-1
    l,h=low%Q,high%Q
    bins=[(l,h)] if l<=h else [(l,Q-1),(0,h)]

    def count(t):
        return sum(fs(t,Q,A,B+Q-l)-fs(t,Q,A,B+Q-1-h) for l,h in bins)

    total=count(T)
    if not emit:
        return total,[]
    stack,out=[(0,T,0,total)],[]
    while stack:
        l,h,c,d=stack.pop()
        if c==d:
            continue
        if h==l+1:
            assert d==c+1
            out.append(l)
            continue
        mid=(l+h)//2
        f=count(mid)
        stack.extend([(mid,h,f,d),(l,mid,c,f)])
    assert len(out)==total
    return total,out

def cf(a,b):
    p0,p1,q0,q1=0,1,1,0
    while b:
        k,r=divmod(a,b)
        p0,p1,q0,q1=p1,k*p1+p0,q1,k*q1+q0
        yield p1,q1
        a,b=b,r

def model(n,x,d,depth):
    Q=3**depth
    u=lift(n-x*x,3,depth)
    B=-x*d*pow(u,-1,Q)%Q
    V=-(d*d+B*B)*pow(2*u,-1,Q)%Q
    D=-B*V*pow(u,-1,Q)%Q
    return Q,u,B,V,D

def bounds(n,x,z):
    assert 0<x<=z<=isqrt(n)
    a=n-z*z
    r=isqrt(a)
    return r+(r*r!=a),isqrt(n-x*x)

N=3**540+5**270+7986363-3**113-5**200
C,rem=divmod(N,441*39929)
assert rem==0 and C.bit_length()==832
n=39929*C
R=isqrt(n)
e=71
m=3**e
d,T=125*m,1<<20
r5=[a for a in range(125) if (n-a*a)%125 in (25,100)]
assert r5==[1,26,99,124]
lo=R-d*T+1
K=125*T-1
Q=m**4
H=isqrt(n-lo*lo)
A2=37514918447003637194
A3=K*A2
assert A2*A3*H<Q
assert F(A2*A3*H+1,Q)+F(K*K,A2)+F(K**3,A3)<F(1,700)

def starts(a3):
    out=[]
    for a5 in r5:
        a=a3+m*((a5-a3)*pow(m,-1,125)%125)
        x=R-(R-a)%d-(T-1)*d
        assert lo<=x<lo+d and x+(T-1)*d<=R<x+T*d
        assert x%m==a3 and x%125==a5
        out.append(x)
    return out

def quad_count(n,x):
    Q,u,B,V,_=model(n,x,d,3*e)
    L,H=bounds(n,x,x+(T-1)*d)
    w,q,c=min((q*(H-L)+abs(q*V-p*Q)*(T-1)**2,q,q*V-p*Q)
              for p,q in cf(V,Q) if q*H<Q and gcd(q,Q)==1)
    assert w+1<Q
    return sum(shadow(T,Q,s*q*B,s*q*u,q,L,H,
                      [s*c*(T-1)**2],False)[0] for s in (1,-1))

def cubic(n,X,q):
    x=min(X)
    z=max(X)+(T-1)*d
    K=(z-x)//m
    assert K<125*T
    L,H=bounds(n,x,z)
    Q,u,B,V,D=model(n,x,m,4*e)
    assert B%m==V%(m*m)==D%(m**3)==0 and q*H<Q
    c=(q*V+Q//2)%Q-Q//2
    f=(q*D+Q//2)%Q-Q//2
    assert q*(H-L)+abs(c)*K*K+abs(f)*K**3+1<Q
    total=0
    modular,exact=[],[]
    for x0 in X:
        k0=(x0-x)//m
        for s in (1,-1):
            count,js=shadow(T,Q,s*q*B*125,s*q*(u+B*k0),q,L,H,
                            [s*c*K*K,s*f*K**3],True)
            total+=count
            for j in js:
                k=k0+125*j
                X1=x+m*k
                Y=s*(u+B*k+V*k*k+D*k**3)%Q
                if L<=Y<=H:
                    gap=X1*X1+Y*Y-n
                    assert gap%Q==0
                    modular.append((X1,Y))
                    if gap==0:
                        exact.append((X1,Y))
    return total,modular,exact

data=[
    (3,36339135795477065842686192491736939821021792642,33452,4118),
    (6,183194883871978092483909645377870638537640922512,29870,4875),
    (9,23727279433233450056051427265652400878104580266,69833,3174),
]
for a3,q,n2,n3 in data:
    X=starts(a3)
    assert sum(quad_count(n,x) for x in X)==n2
    count,modular,exact=cubic(n,X,q)
    assert count==n3 and not modular and not exact
    print("literal",a3,n2,n3)

# 保留原窗口和进程，另造实际整数目标。
X=starts(3)
x=X[0]+(T-1)*d
A=n-x*x
y=next(j for j in range(isqrt(A)+1,isqrt(A)+376)
       if j%3 and (j*j-A)%125==0)
npos=x*x+y*y
assert npos>n and isqrt(npos)==R and npos%125==n%125
assert y%5==0 and y%25
_,modular,exact=cubic(npos,X,47991682577756983723292349964041254229839760128)
assert exact==modular==[(x,y)]
print("positive",len(exact))
