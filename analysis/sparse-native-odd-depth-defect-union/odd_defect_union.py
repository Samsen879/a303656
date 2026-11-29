from itertools import product
from math import lcm, isqrt

def order(b,p,e):
    assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
    q=p**e
    x,n=b%q,1
    while x!=1:
        x=x*b%q
        n+=1
    return n

def bounds(I,r,m):
    return tuple((v-r+m-1)//m for v in I)

def put(x,m,r,p):
    return x+m*((r-x)*pow(m,-1,p)%p)

def floors(n,m,a,b):
    out=0
    while True:
        q,a=divmod(a,m)
        r,b=divmod(b,m)
        out+=q*n*(n-1)//2+r*n
        n,b=divmod(a*n+b,m)
        if not n:
            return out
        m,a=a,m

def compile_rows(eqs):
    r,N=0,1
    live=[]
    for p,a,b,c in eqs:
        a,b,c=a%p,b%p,c%p
        if not (a or b):
            if c:
                return None
        elif not b:
            r=put(r,N,c*pow(a,-1,p),p)
            N*=p
        else:
            live.append((p,a,b,c))
    A,B,M=0,0,1
    for p,a,b,c in live:
        inv=pow(b,-1,p)
        A=put(A,M,-a*N*inv,p)
        B=put(B,M,(c-a*r)*inv,p)
        M*=p
    return r,N,A,B,M

def count(l,h,J,A,B,M):
    c,d=J
    w=A*l+B
    return floors(h-l,M,-A,d-1-w)-floors(h-l,M,-A,c-1-w)

def points(plan,I,J,stats):
    if plan is None:
        return
    r,N,A,B,M=plan
    l,h=bounds(I,r,N)
    stats[2]+=1
    stack=[(l,h,count(l,h,J,A,B,M))]
    while stack:
        l,h,n=stack.pop()
        if not n:
            continue
        if h==l+1:
            phase=(A*l+B)%M
            u,v=bounds(J,phase,M)
            assert v-u==n
            for j in range(u,v):
                yield r+N*l,phase+M*j
        else:
            mid=(l+h)//2
            k=count(l,mid,J,A,B,M)
            stats[2]+=1
            stack.append((mid,h,n-k))
            stack.append((l,mid,k))

def prefix_cuts(p,a,b,c,I,J):
    a,b,c=a%p,b%p,c%p
    if not (a or b):
        if not c:
            yield 0,1,0,1
        return
    if not a:
        yield 0,1,c*pow(b,-1,p)%p,p
        return
    if not b:
        yield c*pow(a,-1,p)%p,p,0,1
        return
    if I[1]-I[0]<=J[1]-J[0]:
        inv=pow(b,-1,p)
        for i in range(I[0],min(I[1],I[0]+p)):
            yield i%p,p,(c-a*i)*inv%p,p
    else:
        inv=pow(a,-1,p)
        for j in range(J[0],min(J[1],J[0]+p)):
            yield (c-b*j)*inv%p,p,j%p,p

def loweq(row):
    p,e,a,X,Y,g,h=row
    assert (a-X-Y)%p==0 and (g-1)%p==(h-1)%p==0
    return p,X*((g-1)//p),Y*((h-1)//p),(a-X-Y)//p

def defects(row,I,J,eqs,stats):
    p,e,a,X,Y,g,h=row
    q=p**4
    for s,Px,t,Py in prefix_cuts(*loweq(row),I,J):
        S,T=bounds(I,s,Px),bounds(J,t,Py)
        if S[0]==S[1] or T[0]==T[1]:
            continue
        U,V=X*pow(g,s,q)%q,Y*pow(h,t,q)%q
        gx,rx=divmod(pow(g,Px,q)-1,p*p)
        hy,ry=divmod(pow(h,Py,q)-1,p*p)
        c,rc=divmod((a-U-V)%q,p*p)
        assert rx==ry==rc==0
        a2,b2=U*gx%(p*p),V*hy%(p*p)
        branch=[(r,d*Px,f*Py,gamma-d*s-f*t)
                for r,d,f,gamma in eqs]
        branch.append((p,a2,b2,c))
        stats[1]+=1
        for x,y in points(compile_rows(branch),S,T,stats):
            stats[3]+=1
            z=(a2*x+b2*y-c)%(p*p)
            assert z%p==0
            if z:
                stats[4]+=1
                yield s+Px*x,t+Py*y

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
    # Baseline jobs, sheets, reporting queries, E3 points,
    # raw defects, distinct defects, peak cell defects.
    stats=[0]*7
    sheets={}
    for (x,y),group in active.items():
        I0,J0=U[x],V[y]
        size=(I0[1]-I0[0])*(J0[1]-J0[0])
        if not size:
            continue
        eqs=[loweq(row) for row in group]
        plan=compile_rows(eqs)
        stats[0]+=1
        if plan is None:
            total-=size
            continue
        r,N,A,B,M=plan
        l,h=bounds(I0,r,N)
        base=count(l,h,J0,A,B,M)
        total+=base-size
        if not base:
            continue
        bad=set()
        for k,row in enumerate(group):
            if row[1]==4:
                before=stats[1]
                bad.update(defects(row,I0,J0,eqs[:k]+eqs[k+1:],stats))
                sheets[row[0]]=sheets.get(row[0],0)+stats[1]-before
        stats[5]+=len(bad)
        stats[6]=max(stats[6],len(bad))
        total-=len(bad)
    return total,(Tx,Ty),len(active),stats,sorted(sheets.items())

def oracle(I,J,rows):
    table=[(p,e,a,[pow(9,i,p**e) for i in range(*I)],
                   [pow(25,j,p**e) for j in range(*J)]) for p,e,a in rows]
    n=base=marked=both=0
    for i,j in product(range(I[1]-I[0]),range(J[1]-J[0])):
        hits=0
        for p,e,a,x,y in table:
            d=(a-x[i]-y[j])%(p**e)
            if d%p==0 and d%(p*p):
                break
            if e==4 and d%(p**3)==0 and d:
                hits+=1
        else:
            base+=1
            n+=hits==0
            marked+=hits
            both+=hits>=2
    return n,base,marked,both

S=45*7**2*11**2*19
cases=(
    ((17,2314),(29,1197),2,(2042078,2046252,4174,0),
     [529,1568,8023,4849,4174,4174,28]),
    ((0,601),(13,470),4,(209028,209681,654,1),
     [529,1680,2981,742,654,653,6]),
    ((0,123),(S-45,S+207),4,(23546,23621,76,1),
     [529,510,555,84,76,75,2]),
)
for I,J,e11,expected,counts in cases:
    rows=[(7,4,2),(11,e11,2),(19,2,2)]
    L=lcm(*(order(b,p,e) for p,e,a in rows for b in (9,25)))
    m=4*L
    assert max(I+J)<L and 9**5<25**4 and 5<9
    assert all(pow(9,m,p**e)==pow(25,m,p**e)==1 and a==2
               for p,e,a in rows)
    a=engine(I,J,rows)
    b=oracle(I,J,rows)
    assert b==expected and a[:4]==(b[0],(45,45),529,counts)
    assert a[3][4]==b[2] and a[3][5]==b[1]-b[0]
    print("m",m,"join",a,"oracle",b)

assert order(9,11,1)==order(9,11,2)==5
assert (order(25,11,1),order(25,11,2))==(5,55)
for i,j,expected in ((396,129,[1029,9317,51]),(0,S,[1029,13310,0])):
    z=[(2-pow(9,i,p**e)-pow(25,j,p**e))%p**e
       for p,e in ((7,4),(11,4),(19,2))]
    assert z==expected
    assert all(v and v%p**3==0 for v,p in zip(z,(7,11)))
    assert z[2]%19 or z[2]==0
    print("Shared odd-three",i,j,z)
