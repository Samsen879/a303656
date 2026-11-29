from collections import defaultdict, Counter
from fractions import Fraction as F
from itertools import product
from math import lcm, isqrt, prod

def order(g,p):
    assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    n=(p-1)//2
    t,d=n,2
    while d*d<=t:
        if t%d==0:
            while t%d==0:
                t//=d
            while n%d==0 and pow(g,n//d,p)==1:
                n//=d
        d+=1
    if t>1:
        while n%t==0 and pow(g,n//t,p)==1:
            n//=t
    return n

def period(p,kx,ky,e):
    out=[]
    for b,k in ((9,kx),(25,ky)):
        o=order(pow(b,k,p),p)
        if e==2 and pow(b,k*o,p*p)!=1:
            o*=p
        out.append(o)
    return tuple(out)

def bounds(I,r,m):
    return tuple((t-r+m-1)//m for t in I)

def floor_sum(n,m,a,b):
    ans=0
    while True:
        qa,a=divmod(a,m)
        qb,b=divmod(b,m)
        ans+=qa*n*(n-1)//2+qb*n
        n,b=divmod(a*n+b,m)
        if not n:
            return ans
        m,a=a,m

def crt(z,m,r,p):
    return z+m*((r-z)*pow(m,-1,p)%p)

def lattice(I,J,lines):
    N,M=1,1
    r,A,B=0,0,0
    for p,a,b,c in lines:
        if b:
            inv=pow(b,-1,p)
            A,B=crt(A,M,-a*inv,p),crt(B,M,c*inv,p)
            M*=p
        else:
            r=crt(r,N,c*pow(a,-1,p),p)
            N*=p
    lo,hi=bounds(I,r,N)
    w=A*(r+N*lo)+B
    c,d=J
    return (floor_sum(hi-lo,M,-A*N,d-1-w)-
            floor_sum(hi-lo,M,-A*N,c-1-w))

rows=((23,114),(67,54),(5107,2),(24151,2))
kx,ky=35,19425
T=(759,253)
omega=lcm(*(o for p,a in rows for o in period(p,1,1,2)))
m=4*kx*ky*omega
assert m==110445084112107045262500
for p,a in rows:
    assert pow(9,m,p*p)==pow(25,m,p*p)==1
    assert (a-2)%p or a==2
assert [period(p,kx,ky,1) for p,a in rows]==[
    (11,11),(11,11),(69,1),(3,23)]
L=tuple(lcm(*(period(p,kx,ky,2)[i] for p,a in rows))
        for i in (0,1))
assert L==(6272166150921,2090722050307)
assert 9**5<25**4 and 5<9

def slopes(p,X,Y):
    return ((pow(9,kx*X,p*p)-1)//p,
            (pow(25,ky*Y,p*p)-1)//p)

def line(p,a,x,y,dx,dy):
    assert (a-x-y)%p==0
    return p,x*dx%p,y*dy%p,((a-x-y)//p)%p

U=[(p,a,[pow(9,kx*i,p*p) for i in range(T[0])],
         [pow(25,ky*j,p*p) for j in range(T[1])]) for p,a in rows]

def sparse(I,J):
    assert 0<=I[0]<I[1]<=omega and 0<=J[0]<J[1]<=omega
    ix=[bounds(I,i,T[0]) for i in range(T[0])]
    jy=[bounds(J,j,T[1]) for j in range(T[1])]
    base=(I[1]-I[0])*(J[1]-J[0])
    p,a,x,y=U[0]
    assert slopes(p,*T)==(0,0)
    dx,dy=slopes(p,11,11)
    base_hits=0
    for i,j in product(range(11),repeat=2):
        if (a-x[i]-y[j])%p==0:
            S,V=bounds(I,i,11),bounds(J,j,11)
            n=(S[1]-S[0])*(V[1]-V[0])
            base+=lattice(S,V,[line(p,a,x[i],y[j],dx,dy)])-n
            base_hits+=1
    active=defaultdict(list)
    for p,a,x,y in U[1:]:
        X,Y=period(p,kx,ky,1)
        dx,dy=slopes(p,*T)
        assert dx and dy
        for i,j in product(range(X),range(Y)):
            if (a-x[i]-y[j])%p:
                continue
            for u,v in product(range(i,T[0],X),range(j,T[1],Y)):
                active[u,v].append(line(p,a,x[u],y[v],dx,dy))
    ans,uniform=base,F(base)
    seen=Counter()
    cap=0
    p,a,x,y=U[0]
    for (i,j),eqs in active.items():
        z=(a-x[i]-y[j])%(p*p)
        if z and z%p==0:
            continue
        S,V=ix[i],jy[j]
        nx,ny=S[1]-S[0],V[1]-V[0]
        n=nx*ny
        if not n:
            continue
        seen[len(eqs)]+=1
        ans+=lattice(S,V,eqs)-n
        M=prod(q for q,b,c,d in eqs)
        uniform+=F(n,M)-n
        rx,ry=nx%M,ny%M
        cap+=min(rx,M-rx,ry,M-ry)
    assert abs(ans-uniform)<=cap
    return ans,base,uniform,len(active),base_hits,sorted(seen.items()),cap

def literal(I,J):
    table=[(p,a,[pow(9,kx*i,p*p) for i in range(*I)],
                [pow(25,ky*j,p*p) for j in range(*J)]) for p,a in rows]
    n=0
    for i,j in product(range(I[1]-I[0]),range(J[1]-J[0])):
        for p,a,x,y in table:
            d=(a-x[i]-y[j])%(p*p)
            if d and d%p==0:
                break
        else:
            n+=1
    return n

cases=(((0,1518),(0,1012),1373272,1463352,11348316340983720,22706),
       ((0,1518),(253,1265),1373265,1463352,11348316340983720,22706),
       ((37,1890),(29,706),1121903,1195106,9271067989007588,26028))
for I,J,n,b,w,cap in cases:
    got=sparse(I,J)
    assert got==(n,b,F(w,8263723519),11613,6,
                 [(1,11060),(2,289),(3,4)],cap)
    assert literal(I,J)==n
    print(I,J,"survived",n,"pinned",b,"uniform",got[2],"cap",cap)
assert F(cases[0][4],8263723519)==F(20558544095985,22997942553377)*1518*1012

# Exercise signed endpoints and a mix of one-axis and two-axis equations.
for I,J in product(((-4,4),(0,5),(8,9)),repeat=2):
    E=[(3,1,0,2),(5,2,3,1),(7,1,2,4)]
    for k in range(4):
        n=sum(all((a*s+b*t-c)%p==0 for p,a,b,c in E[:k])
              for s,t in product(range(*I),range(*J)))
        assert lattice(I,J,E[:k])==n

H=9**7+25**7
X=[9**i for i in range(16) if 9**i<H]
Y=[25**j for j in range(16) if 25**j<H]
A=[i for i,x in enumerate(X) if 2*x<H]
B=[j for j,y in enumerate(Y) if 2*y<H]
pieces=[set(product(A,B))]
for i in range(len(A),len(X)):
    pieces.append({(i,j) for j,y in enumerate(Y) if y<H-X[i]})
for j in range(len(B),len(Y)):
    pieces.append({(i,j) for i,x in enumerate(X) if x<H-Y[j]})
actual={(i,j) for i,x in enumerate(X) for j,y in enumerate(Y) if x+y<H}
assert set.union(*pieces)==actual
assert list(map(len,pieces))==[70,7,7] and len(actual)==84
assert (7,7) not in actual
print("Strict sublevel",H,list(map(len,pieces)))
