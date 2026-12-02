from math import isqrt

def crt(a,m,b,q):
    return a+m*((b-a)*pow(m,-1,q)%q),m*q

def lift(a,p,e,r):
    assert r%p and (a-r*r)%p==0
    m,u=p,pow(2*r,-1,p)
    for _ in range(1,e):
        r+=m*((a-r*r)//m*u%p)
        m*=p
    assert (a-r*r)%m==0
    return r

def fs(n,m,a,b):
    z=0
    while True:
        q,a=divmod(a,m)
        r,b=divmod(b,m)
        z+=q*n*(n-1)//2+r*n
        h=a*n+b
        if h<m:
            return z
        n,b=divmod(h,m)
        m,a=a,m

def indices(T,Q,a,b,low,high):
    assert 0<=high-low<Q-1
    l,h=low%Q,high%Q
    bins=[(l,h)] if l<=h else [(l,Q-1),(0,h)]
    def count(k):
        return sum(fs(k,Q,a,b+Q-l)-fs(k,Q,a,b+Q-1-h) for l,h in bins)
    stack,out=[(0,T,0,count(T))],[]
    while stack:
        l,h,u,v=stack.pop()
        if u==v:
            continue
        if h==l+1:
            assert v==u+1
            out.append(l)
            continue
        k=(l+h)//2
        g=count(k)
        stack.extend([(k,h,g,v),(l,k,u,g)])
    return out

N=3**540+5**270+7986363-3**113-5**200
S=39929
C,rem=divmod(N,441*S)
assert rem==0 and C.bit_length()==832 and C%S
assert S==100**2+173**2 and all(S%d for d in range(2,isqrt(S)+1))
n=S*C
R=isqrt(n)
m,T=3**64,1<<16
step=125*m
lo=R-step*T+1
r5=[i for i in range(125) if (n-i*i)%125 in (25,100)]
assert r5==[1,26,99,124]
starts=[]
for a in r5:
    r,_=crt(3,m,a,125)
    x=lo+(r-lo)%step
    assert x-step<lo<=x and x+step*(T-1)<=R<x+step*T
    starts.append(x)

xmin,xmax=min(starts),max(starts)+step*(T-1)
x0=xmin+m*((xmax-xmin)//(2*m))
K=max((x0-xmin)//m,(xmax-x0)//m)

def certify(n,q):
    assert isqrt(n)==R
    Q=m**5
    u=lift(n-x0*x0,3,320,1)
    a=[u]
    for i in range(1,5):
        target=-2*x0*m if i==1 else -m*m if i==2 else 0
        a.append((target-sum(a[j]*a[i-j] for j in range(1,i)))
                 *pow(2*u,-1,Q)%Q)
    assert all(a[i]%m**i==0 for i in range(1,5))
    v=n-xmax*xmax
    L=isqrt(v)+(isqrt(v)**2!=v)
    H=isqrt(n-xmin*xmin)
    assert L<=H and q*H<Q
    coeff=[(q*b+Q//2)%Q-Q//2 for b in a]
    total,points=0,[]
    for x in starts:
        k0=(x-x0)//m
        for sg in (1,-1):
            c2,c3,c4=[sg*coeff[i]*K**i for i in (2,3,4)]
            left=q*L-max(0,c2)-max(0,c4)-abs(c3)
            right=q*H-min(0,c2)-min(0,c4)+abs(c3)
            js=indices(T,Q,sg*q*a[1]*125,sg*q*(u+a[1]*k0),left,right)
            total+=len(js)
            for j in js:
                k=k0+125*j
                X=x0+m*k
                Y=sg*sum(v*k**i for i,v in enumerate(a))%Q
                if L<=Y<=H:
                    assert (X*X+Y*Y-n)%Q==0
                    points.append((X,Y))
    return total,points,u%m

q=5920509542049825576035194755800606321077218881392315966982375635344
count,pts,u=certify(n,q)
assert count==2473 and not pts and u==lift(n-9,3,64,1)

c,d=-19929,34600
assert c*c+d*d==S*S and c%5 and d%25==0
H=isqrt(n-lo*lo)+1
assert (-c)*lo>d*H and d*lo>(-c)*H
assert 5*((-c)*R+d*H)<3*S*R

def raw(x,y,g):
    return -c*x-g*d*y,g*d*x-c*y

def rotate(x,y,g):
    X,Y=raw(x,y,g)
    assert X%S==Y%S==0
    return X//S,Y//S

def oriented(x,y,g):
    return (100*x+g*173*y)%S==(100*y-g*173*x)%S==0

labels={(g,s):tuple(z*pow(S,-1,m)%m for z in raw(3,s*u,g))
        for g in (1,-1) for s in (1,-1)}
parents={X for X,Y in labels.values()}
assert parents=={
    329927013723984784362743216068,
    341691875716885823595828283028,
}
assert {X%3 for X in parents}=={1,2}
print("literal",count,len(pts),sorted(parents))

# 两个近邻目标分别实现两种源取向。
qpos={
    1:(2366614618940240962608644468503454660208192988206643080130690922731,1464),
   -1:(19802073680158543521977937459525364405545470418997228293770777505373,2071),
}
x=starts[0]+(T-1)*step
A=n-x*x
assert x%S and isqrt(A)**2!=A
for g in (1,-1):
    y=lift(A,3,64,1)
    r5=next(j for j in range(125) if (A-j*j)%125==0)
    y,M=crt(y,m,r5,125)
    rs=lift(A,S,2,g*173*x*pow(100,-1,S)%S)
    y,M=crt(y,M,rs,S*S)
    y+=M*((isqrt(A)-y)//M+1)
    npos=x*x+y*y
    assert npos>n and isqrt(npos)==R and (npos-n)%M==0
    total,pts,up=certify(npos,qpos[g][0])
    assert (total,pts,up)==(qpos[g][1],[(x,y)],u)
    for s in (1,-1):
        sig=g*s
        assert oriented(x,s*y,sig) and not oriented(x,s*y,-sig)
        X,Y=rotate(x,s*y,sig)
        assert (X%m,Y%m)==labels[sig,s]
        assert 0<5*X<3*R and sig*Y>0 and Y%5==0 and Y%25
        assert oriented(X,Y,-sig) and not oriented(X,Y,sig)
        assert rotate(X,Y,-sig)==(x,s*y)
        assert X*X+Y*Y==npos and X*X+Y*Y!=n
    print("positive",g,total,len(pts))
