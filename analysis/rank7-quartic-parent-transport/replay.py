from fractions import Fraction as F
from math import comb, isqrt

def lift(a,e):
    r,q=1,3
    assert a%3==1
    for _ in range(1,e):
        r+=q*((a-r*r)//q*2%3)
        q*=3
    assert (a-r*r)%q==0
    return r

def coeff(n,x,d,Q,r,y):
    assert (x*x+y*y-n)%Q==0
    v=[y]
    inv=pow(2*y,-1,Q)
    for i in range(1,r+1):
        target=-2*x*d if i==1 else -d*d if i==2 else 0
        v.append((target-sum(v[j]*v[i-j] for j in range(1,i)))*inv%Q)
    return v

def fs(n,m,a,b):
    s=0
    while True:
        q,a=divmod(a,m)
        r,b=divmod(b,m)
        s+=q*n*(n-1)//2+r*n
        u=a*n+b
        if u<m:
            return s
        n,b=divmod(u,m)
        m,a=a,m

def affine(T,Q,a,b,lo,hi,emit):
    assert 0<=hi-lo<Q-1
    l,h=lo%Q,hi%Q
    intervals=[(l,h)] if l<=h else [(l,Q-1),(0,h)]
    def prefix(k):
        return sum(fs(k,Q,a,b+Q-l)-fs(k,Q,a,b+Q-1-h)
                   for l,h in intervals)
    total=prefix(T)
    out=[]
    if emit:
        todo=[(0,T,0,total)]
        while todo:
            l,h,u,v=todo.pop()
            if u==v:
                continue
            if h==l+1:
                assert v==u+1
                out.append(l)
                continue
            mid=(l+h)//2
            c=prefix(mid)
            todo.extend([(mid,h,c,v),(l,mid,u,c)])
        assert len(out)==total
    return total,out

for Q in (7,19,64):
    for a,b in ((-5,6),(0,-1),(93,159)):
        assert affine(38,Q,a,b,-3,1,True)[1]==[
            j for j in range(38) if (a*j+b+3)%Q<=4]

N=3**540+5**270+7986363-3**113-5**200
C,rem=divmod(N,441*39929)
assert rem==0 and C.bit_length()==832
n=39929*C
R=isqrt(n)
e,T=64,1<<16
m=3**e
step=125*m
left=R-step*T+1
a5=[a for a in range(125) if (n-a*a)%125 in (25,100)]
assert a5==[1,26,99,124]

S=[]
for a in a5:
    c=3+m*((a-3)*pow(m,-1,125)%125)
    x=left+(c-left)%step
    assert x-step<left<=x and x+step*(T-1)<=R<x+step*T
    assert x%m==3 and x%125==a
    S.append(x)

child=3**7
for x in S:
    inv=pow(125,-1,child)
    k=(x-3)//m
    counts=[(T-1-((j-k)*inv%child))//child+1 for j in range(child)]
    assert (min(counts),max(counts),sum(counts))==(29,30,T)

def ceilroot(a):
    r=isqrt(a)
    return r+(r*r!=a)

xmin,xmax=min(S),max(S)+step*(T-1)
x0=xmin+m*((xmax-xmin)//(2*m))
K=max((x0-xmin)//m,(xmax-x0)//m)
K0=125*T//2
assert K<=K0

H0=isqrt(n-left*left)
Q=m**5
A2=isqrt(isqrt((4*Q)//(3*H0*K0)))
A3,A4=K0*A2,K0*K0*A2
z=A2*A3*A4
assert z*H0<Q
assert F(z*H0+1,Q)+F(K0*K0,A2)+F(2*K0**3,A3)+F(K0**4,A4)<F(1,80)

def check(n,r,q,emit=False,transport=False):
    Q=m**(r+1)
    u=lift(n-x0*x0,(r+1)*e)
    b=coeff(n,x0,m,Q,r,u)
    assert all(b[i]%m**i==0 for i in range(1,r+1))
    if transport:
        for h in range(child):
            v=[(child**i*sum(comb(j,i)*b[j]*h**(j-i)
                              for j in range(i,r+1)))%Q
               for i in range(r+1)]
            assert v[0]%3==1
            assert v==coeff(n,x0+m*h,m*child,Q,r,v[0])

    L,H=ceilroot(n-xmax*xmax),isqrt(n-xmin*xmin)
    assert L<=H and q*H<Q
    w=[(q*z+Q//2)%Q-Q//2 for z in b[2:]]
    limit=q*(H-L)+sum((2 if i%2 else 1)*abs(z)*K**i
                     for i,z in enumerate(w,2))
    assert limit+1<Q

    counts,modular,hits=[],[],[]
    for x in S:
        k0=(x-x0)//m
        row=[]
        for s in (1,-1):
            even=[s*z*K**i for i,z in enumerate(w,2) if i%2==0]
            odd=sum(abs(z)*K**i for i,z in enumerate(w,2) if i%2)
            low=q*L-sum(max(0,z) for z in even)-odd
            high=q*H-sum(min(0,z) for z in even)+odd
            count,js=affine(T,Q,s*q*b[1]*125,
                            s*q*(b[0]+b[1]*k0),low,high,emit)
            row.append(count)
            for j in js:
                k=k0+125*j
                X=x0+m*k
                Y=s*sum(z*k**i for i,z in enumerate(b))%Q
                if L<=Y<=H:
                    gap=X*X+Y*Y-n
                    assert gap%Q==0
                    modular.append((X,Y))
                    if gap==0:
                        hits.append((X,Y))
        counts.append(row)
    return counts,modular,hits

rows,_,_=check(n,3,3122062313365210187902401466197848426)
assert rows==[[831,830],[832,830],[833,832],[834,833]]
rows,mods,hits=check(
    n,4,5920509542049825576035194755800606321077218881392315966982375635344,
    True,True)
assert rows==[[309,309],[309,308],[308,309],[310,311]] and not mods and not hits
print("literal",child,4*T,6655,2473,len(mods))

# 保留父单元和实窗口，另造右端真解。
X=S[0]+(T-1)*step
A=n-X*X
Y=next(y for y in range(isqrt(A)+1,isqrt(A)+376)
       if y%3 and (y*y-A)%125==0)
npos=X*X+Y*Y
assert npos>n and isqrt(npos)==R and (npos-n)%125==0
assert Y%5==0 and Y%25
rows,mods,hits=check(
    npos,4,24203976073268224937509917089812999134413941898218862041013243801331,
    True)
assert sum(map(sum,rows))==2359 and mods==hits==[(X,Y)]
print("positive",len(hits))
