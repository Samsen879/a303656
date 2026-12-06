from collections import Counter
from itertools import product
from math import lcm, isqrt, gcd

def order(b,p,e):
    assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
    mod = p**e
    value,n = b%mod,1
    while value!=1:
        value=value*b%mod
        n+=1
    return n

def bounds(I,r,m):
    return tuple((u-r+m-1)//m for u in I)

def extend(z,m,r,p):
    return z+m*((r-z)*pow(m,-1,p)%p)

def floors(n,m,a,b):
    total=0
    while True:
        qa,a=divmod(a,m)
        qb,b=divmod(b,m)
        total+=qa*n*(n-1)//2+qb*n
        n,b=divmod(a*n+b,m)
        if not n:
            return total
        m,a=a,m

def affine(I,J,eqs):
    N,r=1,0
    for mod,a,b,c in eqs:
        d=gcd(b,mod)
        if d>1:
            r=extend(r,N,c*pow(a,-1,d),d)
            N*=d
    M,A,B=1,0,0
    for mod,a,b,c in eqs:
        d=gcd(b,mod)
        q=mod//d
        if q>1:
            inv=pow(b//d,-1,q)
            assert (c-a*r)%d==0
            A=extend(A,M,(-a*N//d)*inv,q)
            B=extend(B,M,((c-a*r)//d)*inv,q)
            M*=q
    lo,hi=bounds(I,r,N)
    c,d=J
    w=A*lo+B
    return (floors(hi-lo,M,-A,d-1-w)-
            floors(hi-lo,M,-A,c-1-w))

def vcap(n,p,e):
    k=0
    while k<e and n%p==0:
        n//=p
        k+=1
    return k

def equality(p,j,a,X,Y,g,h,I,J):
    w=min(vcap(g-1,p,j),vcap(h-1,p,j))
    assert w>=1
    if (a-X-Y)%p**w:
        return
    if w==j:
        yield None
        return
    slope=Y*((h-1)//p**w)%p
    if not slope:
        for P,t,s,m,beta,alpha,c in equality(p,j,a,Y,X,h,g,J,I):
            yield P,s,t,m,alpha,beta,c
        return
    k=max(0,(j+1)//2-w)
    P=p**k
    base=p**(w+k)
    mod=p**j
    M=mod//base
    gx,rx=divmod(pow(g,P,mod)-1,base)
    hy,ry=divmod(pow(h,P,mod)-1,base)
    assert rx==ry==0
    for u in range(I[0],min(I[1],I[0]+P)):
        s=u%P
        t=0
        for digit in range(k):
            d=p**(w+digit)
            r=(a-X*pow(g,s,p*d)-Y*pow(h,t,p*d))%(p*d)
            assert r%d==0
            t+=p**digit*(r//d*pow(slope,-1,p)%p)
        lo,hi=bounds(J,t,P)
        if lo==hi:
            continue
        U,V=X*pow(g,s,mod)%mod,Y*pow(h,t,mod)%mod
        r=(a-U-V)%mod
        assert r%base==0
        yield P,s,t,M,U*gx%M,V*hy%M,r//base

def joined(I,J,branch):
    sx=sy=0
    P=1
    for Q,s,t,m,a,b,c in branch:
        if Q>1:
            sx,sy=extend(sx,P,s,Q),extend(sy,P,t,Q)
            P*=Q
    D,E=bounds(I,sx,P),bounds(J,sy,P)
    if D[0]==D[1] or E[0]==E[1]:
        return 0
    eqs=[(m,a*(P//Q)%m,b*(P//Q)%m,
          (c-a*((sx-s)//Q)-b*((sy-t)//Q))%m)
         for Q,s,t,m,a,b,c in branch]
    return affine(D,E,eqs)

def engine(I,J,rows):
    periods=[(order(9,p,1),order(25,p,1)) for p,e,a in rows]
    Tx,Ty=map(lcm,*periods)
    total=(I[1]-I[0])*(J[1]-J[0])
    U=[bounds(I,i,Tx) for i in range(Tx)]
    V=[bounds(J,j,Ty) for j in range(Ty)]
    active={}
    for (p,e,a),(dx,dy) in zip(rows,periods):
        q=p**e
        X=[pow(9,i,q) for i in range(Tx)]
        Y=[pow(25,j,q) for j in range(Ty)]
        g,h=pow(9,Tx,q),pow(25,Ty,q)
        for i,j in product(range(dx),range(dy)):
            if (a-X[i]-Y[j])%p:
                continue
            for x,y in product(range(i,Tx,dx),range(j,Ty,dy)):
                active.setdefault((x,y),[]).append((p,e,a,X[x],Y[y],g,h))
    combinations=0
    for (x,y),group in active.items():
        S,T=U[x],V[y]
        size=(S[1]-S[0])*(T[1]-T[0])
        if not size:
            continue
        choices=[]
        for p,e,a,X,Y,g,h in group:
            js=((2,1),) if e==2 else ((2,1),(3,-1),(4,1))
            choices.append([(sign,b) for j,sign in js
                            for b in equality(p,j,a,X,Y,g,h,S,T)])
        n=0
        for terms in product(*choices):
            sign=1
            branch=[]
            for z,b in terms:
                sign*=z
                if b is not None:
                    branch.append(b)
            n+=sign*joined(S,T,branch)
            combinations+=1
        total+=n-size
    return total,(Tx,Ty),len(active),combinations

def literal(I,J,rows):
    table=[(p,e,a,[pow(9,i,p**e) for i in range(*I)],
                   [pow(25,j,p**e) for j in range(*J)]) for p,e,a in rows]
    n=0
    hist=Counter()
    for i,j in product(range(I[1]-I[0]),range(J[1]-J[0])):
        vs=[vcap((a-x[i]-y[j])%(p**e),p,e)
            for p,e,a,x,y in table]
        if all(not (v%2 and v<e) for v,(p,e,a) in zip(vs[1:],rows[1:])):
            hist[vs[0]]+=1
            n+=not (vs[0]%2 and vs[0]<rows[0][1])
    return n,sorted(hist.items())

cases=(((17,2314),(29,1197),2,2042078,12903660,3679,4174),
       ((0,601),(13,470),4,209028,1561342860,16219,428))
for I,J,e11,n,m0,branches,odd in cases:
    rows=[(7,4,2),(11,e11,2),(19,2,2)]
    L=lcm(*(order(b,p,e) for p,e,a in rows for b in (9,25)))
    m=4*L
    assert m==m0 and max(I+J)<L
    assert 9**5<25**4 and 5<9
    assert all(pow(9,m,p**e)==pow(25,m,p**e)==1 and a==2
               for p,e,a in rows)
    assert engine(I,J,rows)==(n,(45,45),529,branches)
    n0,hist=literal(I,J,rows)
    assert n0==n and dict(hist)[3]==odd
    print("Depths",4,e11,2,"m",m,"survived",n,"terms",branches,
          "row-7 shells",hist)

for e in (3,4):
    q=7**e
    sol=[next(t for t in range(7**(e-1))
              if (pow(9,45*s,q)+pow(25,45*t,q)-2)%q==0)
         for s in range(3)]
    delta=(sol[2]-2*sol[1]+sol[0])%7**(e-1)
    assert (sol,delta)=={3:([0,34,33],14),4:([0,132,82],161)}[e]
    print("Carry",e,sol,delta)
for s in range(49):
    t=(27*s+7*s*s)%49
    assert (pow(9,45*s,343)+pow(25,45*t,343)-2)%343==0
vals=[(2-pow(9,45,2401)-pow(25,45*t,2401))%2401 for t in (0,6,34,132)]
assert vals==[742,2205,1715,0]
assert [vcap(r,7,4) for r in vals]==[1,2,3,4]

S,T=(2,25),(1,30)
for dx,dy in ((45,315),(315,315),(15435,15435)):
    g,h=pow(9,dx,2401),pow(25,dy,2401)
    out=[]
    for j in (2,3,4):
        E=list(equality(7,j,2,1,1,g,h,S,T))
        n=sum(joined(S,T,[] if b is None else [b]) for b in E)
        assert n==sum((pow(g,s,7**j)+pow(h,t,7**j)-2)%7**j==0
                      for s,t in product(range(*S),range(*T)))
        out.append((len(E),n))
    print("Repeat steps",dx,dy,out)
