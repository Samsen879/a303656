from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, lcm, prod


def convergents(a,b):
    up,p=0,1
    vq,q=1,0
    while b:
        x,r=divmod(a,b)
        a,b=b,r
        up,p=p,up+x*p
        vq,q=q,vq+x*q
        yield p,q


def witness():
    C,r=divmod(3**540-3**113+7986363+25**135-25**100,441*39929)
    assert r==0 and C.bit_length()==832
    c=2370
    N=C-c*c
    root=pow(2,(N-1)//4,N)
    assert (root*root+1)%N==0
    a,b=N,N-root
    while b*b>N:
        a,b=b,a%b
    a,b=sorted((b,isqrt(N-b*b)),reverse=True)
    assert a*a+b*b+c*c==C and a>b>c
    return a,b,c,C


def stopping(a,b,c):
    table=[]
    for p,q in convergents(a,b):
        e=abs(q*a-p*b)
        cut=min(q-1,(b-1)//(e+2*c*q))
        table.append((cut,p,q,e))
    cut,p,q,e=max(table)
    assert cut==2806474385268927406009174775046566925121225297437467744383806
    assert gcd(p,q)==1 and q>cut and cut*(e+2*c*q)<b
    assert all(d**(steps-1)<=cut<d**steps for d,steps in ((221,26),(39929,14)))

    def flip(v,i,j,h,k):
        x,y=v[i],v[j]
        N=h*h+k*k
        s,t=Fraction(h*x+k*y,N),Fraction(h*y-k*x,N)
        assert s.denominator==t.denominator==1
        out=list(v)
        out[i],out[j]=int(h*s+k*t),int(h*t-k*s)
        assert sum(z*z for z in out)==sum(z*z for z in v)
        return tuple(out)

    w=flip((a,b,c),0,2,14,5)
    z=flip(w,0,1,4,-1)
    assert c<min(map(abs,z))<min(map(abs,w))
    assert min(map(abs,w)).bit_length()==min(map(abs,z)).bit_length()==415
    small=flip((12,21,1),1,2,3,2)
    assert small==(12,9,-19)
    assert flip((12,19,9),0,2,2,-1)==(0,19,15)
    print("1719: best bound among convergents",cut,"certificate q bit width",q.bit_length(),"chain denominator",3757)


def displacement(a,b,c,C):
    def dot(u,v):
        return sum(x*y for x,y in zip(u,v))

    def projected(u):
        return a*u[0]+b*u[1],c*u[0],c*u[1]

    U,V=(1,0),(0,1)
    while True:
        X,Y=projected(U),projected(V)
        n,m=dot(X,X),dot(Y,Y)
        if n>m:
            U,V=V,U
            continue
        M=dot(X,Y)
        if 2*abs(M)<=n:
            break
        k=round(Fraction(M,n))
        V=tuple(v-k*u for u,v in zip(U,V))
    u,v=U
    assert abs(U[0]*V[1]-U[1]*V[0])==1 and gcd(u,v)==1
    L=a*u+b*v
    S=u*u+v*v
    Q=L*L+c*c*S
    assert Q==n and Q.bit_length()==427

    B=1<<275
    H=isqrt(c*c+2*B)
    candidates=[(p,q) for p,q in convergents(a,b)
                if q>H and b-H*abs(q*a-p*b)>q*B]
    assert candidates and all(gcd(p,q)==1 for p,q in candidates)
    assert abs(L)<B and S-2*abs(L)>c*c
    if L<0:
        u,v,L=-u,-v,-L
    w=(isqrt(Q)-L)//c
    assert (c*w+L)**2<=Q<(c*(w+1)+L)**2
    vec=(u,v,w)
    D=dot(vec,vec)
    mat=[[Fraction(2*x*y,D)-int(i==j) for j,y in enumerate(vec)] for i,x in enumerate(vec)]
    assert all(dot(mat[i],mat[j])==int(i==j) for i in range(3) for j in range(3))
    out=[dot(r,(a,b,c)) for r in mat]
    assert dot(out,out)==C and 0<abs(out[2])<1
    assert all(z.denominator>1 for z in out)
    assert gcd(D,C)==1
    m=lcm(*(v.denominator for row in mat for v in row))
    assert m.bit_length()==397
    print("1721: embedded shortest form bits",Q.bit_length(),"rational matrix denominator bits",m.bit_length(),"certificate denominators",[q for p,q in candidates])


def budgets():
    def order(a,p):
        value=a%p
        k=1
        while value!=1:
            value=value*a%p
            k+=1
        return k

    def factors(n):
        out={}
        d=2
        while d*d<=n:
            while n%d==0:
                n//=d
                out[d]=out.get(d,1)*d
            d+=1
        if n>1:
            out[n]=n
        return out

    def row(q):
        return lcm(order(9,q),order(25,q))

    def run(panel,seeds):
        rows={q:row(q) for q in panel}
        kept=set(seeds)
        frontier=list(seeds)
        while frontier:
            q=frontier.pop()
            next_rows={r for r in panel if rows[q]%r==0}-kept
            frontier.extend(next_rows)
            kept.update(next_rows)
        rows={q:rows[q] for q in kept}
        J=prod(rows[q] for q in seeds)
        reserve=J
        front={}
        trace=[]
        removed=0
        for q in sorted(set(rows).union(*(set(factors(m)) for m in rows.values())),reverse=True):
            before=prod(front.values())*reserve
            if q not in seeds:
                assert q in front
            for r,power in factors(rows.get(q,1)).items():
                front[r]=max(power,front.get(r,1))
            pre=prod(front.values())
            assert pre<=J*max(rows,default=1)
            front.pop(q,None)
            after=prod(front.values())
            if q in seeds:
                reserve//=rows[q]
                assert after*reserve<=before
            else:
                removed+=1
                assert 2*after*reserve<=before
            trace.append((q,rows.get(q,1),pre,after))
        assert removed<=J.bit_length()-1
        return trace,rows

    panel=(7,11,43,947)
    trace,rows=run(panel,{947})
    assert trace==[(947,473,473,473),(43,21,9933,231),(11,5,1155,105),(7,3,105,15),(5,1,15,3),(3,1,3,1)]
    rates=[pow(a,order(a,947),947**2) for a in (9,25)]
    assert all(x!=1 for x in rates)
    conflicts={tuple(sorted(pair)) for r in rows.values() for pair in combinations(factors(r),2)}
    assert conflicts=={(3,7),(11,43)}
    cover={3,11}
    assert all(set(edge)&cover for edge in conflicts)
    forest=[(q,r) for q,m in rows.items() for r in factors(m) if q!=947 and q not in cover and r not in cover]
    assert forest==[(43,7)]
    read_product=43*7
    assert read_product**2==90601

    panels=(7,11,19,23,31,43,47,59,67,71,83,127,431,683,947)
    exercised=0
    for upper in range(1,len(panels)+1):
        for k in range(1,1+min(3,upper)):
            for choice in combinations(panels[:upper],k):
                run(panels[:upper],set(choice))
                exercised+=1
    assert exercised==2500
    print("1720: artificial 947 lift residues",rates,"frontier peak square",9933**2,"forest peak",90601,"artificial panels",exercised)


if __name__=="__main__":
    a,b,c,C=witness()
    stopping(a,b,c)
    displacement(a,b,c,C)
    budgets()

