from hashlib import sha256
from itertools import product
from math import comb

SRC = """p=11
a=(1,5,25,125); b=(9,81,1,729); r=(705,-571,-189,55); k=(1740,1722,1688,1362)
adj=((100,-120,20),(-728,648,80),(-18100,-6480,2020))

def conv(u,v,twist=1):
 z=[0]*(len(u)+len(v)-1)
 for i,x in enumerate(u):
  for j,y in enumerate(v):z[i+j]+=x*y*(twist if i%2 and j%2 else 1)
 return z

def residual(y,m,twist=11,full=False):
 n=len(y[0])-1
 yy=[conv(v,v,twist) for v in y]
 f=[sum(r[i]*yy[i][j] for i in range(4))%m for j in range(1,2*n+1)]
 for i in (1,2,3):yy[i][0]-=a[i]*b[i]
 iv=pow(-22560,-1,m)
 A,B,K=[[sum(row[i]*yy[i+1][j] for i in range(3))*iv%m for j in range(2*n+1)] for row in adj]
 H=conv(A,B,twist)
 for j,x in enumerate(K):H[j]-=x
 C=[609%m]
 for j in range(1,2*n+1):
  s=sum(C[i]*C[j-i]*(twist if i%2 and (j-i)%2 else 1) for i in range(1,j))
  C.append((H[j]-s)*pow(1218,-1,m)%m)
 cc=conv(C,C,twist)
 f += [(H[j]-cc[j])%m for j in range(2*n+1,4*n+1)]
 return (f,(A,B,C,K)) if full else f

"""
assert sha256(SRC.encode()).hexdigest()==(
    "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40")
env={}
exec(SRC,env)
p,residual,k=env["p"],env["residual"],env["k"]
seed=(1,1,4,5,3,4,0,0,8,1,4,6,1,5,0,0,
      5,1,2,4,4,9,0,0,9,10,5,5,1,2,0,0)

def F(x,mod):
    y=[[k[i]]+list(x[8*i:8*i+8]) for i in range(4)]
    return tuple(residual(y,mod,twist=1))+((x[0]-1)%mod,)

def frame(A):
    n,m=len(A[0]),len(A)
    R=[list(row)+[int(i==j) for j in range(m)] for i,row in enumerate(A)]
    piv=[]
    for j in range(n):
        i=len(piv)
        t=next((t for t in range(i,m) if R[t][j]%p),None)
        if t is None:
            continue
        R[i],R[t]=R[t],R[i]
        a=pow(R[i][j],-1,p)
        R[i]=[a*x%p for x in R[i]]
        for t,row in enumerate(R):
            if t!=i and row[j]%p:
                R[t]=[(x-row[j]*y)%p for x,y in zip(row,R[i])]
        piv.append(j)
    def solve(b):
        c=[sum(x*y for x,y in zip(row[n:],b))%p for row in R]
        if any(c[len(piv):]):
            return None
        z=[0]*n
        for j,a in zip(piv,c):
            z[j]=a
        return z
    return piv,solve

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def unit(n,j):
    return tuple(int(i==j) for i in range(n))

def add(a,b,c):
    return tuple(x+c*y for x,y in zip(a,b))

def quo(v,q):
    assert all(a%q==0 for a in v)
    return tuple(a//q for a in v)

def digit(x,L):
    q=p**L
    f=F(x,p*q)
    c=quo(f,q)
    cols=[tuple((b-a)%(p*q)//q for a,b in zip(f,F(add(x,unit(32,j),q),p*q)))
          for j in range(32)]
    return cols,c

cols,_=digit(seed,1)
Jseed=list(zip(*cols))
piv,_=frame(Jseed)
rows,_=frame(cols)
free=[j for j in range(32) if j not in piv]
out=[i for i in range(33) if i not in rows]
assert len(piv)==25 and free==list(range(25,32))
assert out==[14,15,26,27,28,29,30,31]
_,regular=frame([[Jseed[i][j] for j in piv] for i in rows])
hX=(76,82,115,23,13,44,0)

def graph(h,L):
    x=list(seed)
    for j,t in zip(free,h):
        x[j]=t%p**L
    for d in range(1,L):
        q=p**d
        f=F(x,p*q)
        assert all(f[i]%q==0 for i in rows)
        step=regular([-f[i]//q for i in rows])
        for j,b in zip(piv,step):
            x[j]=(x[j]+q*b)%p**L
    f=F(x,p**L)
    assert all(f[i]==0 for i in rows)
    return tuple(f[i] for i in out),tuple(x)

def nodes(n,d):
    return [v for v in product(range(d+1),repeat=n) if sum(v)<=d]

def affine(mat,b,n=7):
    piv,solve=frame(mat)
    x=solve(b)
    if x is None:
        return None,None
    K=[add(solve([-row[j] for row in mat]),unit(n,j),1)
       for j in range(n) if j not in piv]
    return x,K

def lin(x,K,u):
    return tuple(a+dot(col,u) for a,col in zip(x,zip(*K)))

def packet(fun,N):
    table={e:fun(e) for e in N}
    ans={}
    for e in N:
        vals=[0]*len(table[e])
        for f in product(*(range(k+1) for k in e)):
            w=(-1)**(sum(e)-sum(f))
            for a,b in zip(e,f):
                w*=comb(a,b)
            for i,v in enumerate(table[f]):
                vals[i]+=w*v
        v=tuple(a%p for a in vals)
        if any(v):
            ans[e]=v
    return ans

def nvalue(P,v,n):
    ans=[0]*n
    for e,co in P.items():
        w=1
        for i,k in zip(v,e):
            w*=comb(i,k) if i>=k else 0
        for i,a in enumerate(co):
            ans[i]+=w*a
    return tuple(ans)

def fieldq(P,j,d,l):
    c=0
    b=[0]*d
    A=[[0]*d for _ in range(d)]
    M=[[0]*(d+1) for _ in range(l)]
    for e,v in P.items():
        a=v[j]
        if not a:
            continue
        u,y=e[:d],e[d:]
        if sum(y):
            assert sum(y)==1 and sum(u)<=1
            M[y.index(1)][0 if not sum(u) else 1+u.index(1)]=a
        elif sum(u)==0:
            c=a
        elif sum(u)==1:
            b[u.index(1)]+=a
        elif sum(u)==2:
            if 2 in u:
                i=u.index(2)
                b[i]-=6*a
                A[i][i]+=6*a
            else:
                i,k=[i for i,e0 in enumerate(u) if e0]
                A[i][k]+=6*a
                A[k][i]+=6*a
        else:
            raise AssertionError((e,a))
    return (c,[x%p for x in b],[[x%p for x in r] for r in A]),M

def iszero(q):
    c,b,A=q
    return not c and not any(b) and not any(map(any,A))

def qval(q,u):
    c,b,A=q
    return (c+dot(b,u)+dot(u,[dot(row,u) for row in A]))%p

def mval(M,u):
    return tuple((m[0]+dot(m[1:],u))%p for m in M)

def pull(q,w,K):
    c,b,A=q
    Aw=[dot(a,w) for a in A]
    AK=[[dot(a,k) for a in A] for k in K]
    return ((c+dot(b,w)+dot(w,Aw))%p,
            [(dot(b,k)+2*dot(Aw,k))%p for k in K],
            [[dot(k,v)%p for v in AK] for k in K])

E=(3,4,9,1,0,0)
basis=[(9,4,9,5,1,0),(8,0,3,6,0,1),(9,5,1,0,0,0),
       (10,3,0,1,0,0),(4,4,1,0,0,0),(2,4,0,1,0,0)]
Z=(0,)*7

def z_at(side,rank,s,r):
    t,a=(r,(8,7)[side]) if rank==2 else (0,r)
    b=a+8 if side==0 else 2-2*a
    y=lin(E,basis,(s,t,a,b,0,0) if side==0 else (s,t,0,0,a,b))
    return (-dot((2,6,4,9,0,7),y),)+y

def fg(z,L,*digits):
    h=add(hX,z,p)
    for j,v in enumerate(digits,2):
        h=add(h,v,p**j)
    return graph(h,L)

def squarecut(q):
    c,b,A=q
    j=next(i for i in range(len(b)) if A[i][i])
    d,B=A[j][j],A[j]
    di=pow(d,-1,p)
    assert all(A[i][k]==di*B[i]*B[k]%p
               for i,k in product(range(len(b)),repeat=2))
    t=b[j]*di%p
    assert all(v==t*u%p for u,v in zip(B,b)) and c==3*t*t*d%p
    return B,-6*t*d

def fifth(side,rank,s,r):
    z=z_at(side,rank,s,r)
    f,_=fg(z,4)
    c4=quo(f,p**3)
    hs=(2,3) if rank==2 else (0,2,3)
    ds=[quo(tuple((a-b)%p**4 for a,b in zip(fg(z,4,unit(7,j))[0],f)),p**3)
        for j in range(7)]
    J0=list(zip(*ds))
    ix=[i for i in range(8) if i not in hs]
    assert all(not any(J0[i]) and c4[i]==0 for i in ix)
    J=[J0[i] for i in hs]
    assert len(frame(J)[0])==rank
    w0,K=affine(J,[-c4[i] for i in hs])
    l=len(K)
    def eval5(u):
        f,_=fg(z,5,lin(w0,K,u))
        return quo(tuple(f[i] for i in ix),p**4)
    P=packet(eval5,nodes(l,2))
    Q={i:fieldq(P,j,l,0)[0] for j,i in enumerate(ix)}
    star=(8,6)[side]
    veto=(-4*r*(r-star)**3)%p if rank==2 else 0
    for i in (4,5,6,7):
        c,b,A=Q[i]
        assert c==(veto if i==4 else 0) and not any(b) and not any(map(any,A))
    if veto:
        return None
    if rank==2:
        b,c=squarecut(Q[1])
    else:
        c,b,A=Q[1]
        assert any(b) and not any(map(any,A))
        c=-c
    x,L=affine([b],[c],l)
    if rank==2:
        q14=pull(Q[0],x,L)
        if r==0:
            c,b,A=q14
            assert any(b) and not any(map(any,A))
            y,D=affine([b],[-c],len(L))
            x,L=lin(x,L,y),[lin((0,)*l,L,v) for v in D]
        else:
            assert r==star and iszero(q14)
    return z,hs,J,lin(w0,K,x),[lin(Z,K,v) for v in L],K

def sixth(rec):
    z,hs,J,w0,W,K=rec
    d,l=len(W),len(K)
    _,solve=frame(J)
    def head5(u):
        f,_=fg(z,5,lin(w0,W,u))
        return quo(tuple(f[i] for i in hs),p**4)
    V={e:solve([-a for a in v]) for e,v in packet(head5,nodes(d,2)).items()}
    def chart(u,y,level,T=Z,S=Z):
        w=lin(w0,W,u)
        v=lin(nvalue(V,u,7),K,y)
        return fg(z,level,w,v,T,S)
    ix=[i for i in range(8) if i not in hs]
    def val(q):
        f,_=chart(q[:d],q[d:],6)
        return quo(tuple(f[i] for i in ix),p**5)
    ns=[u+(0,)*l for u in nodes(d,3)]
    ns += [u+unit(l,i) for u in nodes(d,1) for i in range(l)]
    P=packet(val,ns)
    Q={i:fieldq(P,j,d,l) for j,i in enumerate(ix)}
    for i in (5,6,7):
        assert iszero(Q[i][0]) and not any(map(any,Q[i][1]))
    return Q,chart

def veto(x):
    cols,c=digit(x,5)
    assert frame(list(zip(*cols)))[1]([-v for v in c]) is None

def matched(rec,chart,u,y,u_bad,y_bad,tag):
    _,hs,J,*_=rec
    f,_=chart(u,y,6)
    c6=quo(f,p**5)
    T,_=affine(J,[-c6[i] for i in hs])
    assert T is not None
    f,x6=chart(u,y,6,T,tuple(range(1,8)))
    assert not any(f) and not any(F(x6,p**6))
    _,bad=chart(u_bad,y_bad,5)
    assert tuple(v%p**2 for v in x6)==tuple(v%p**2 for v in bad)
    veto(bad)
    print(tag,"p6 root",x6)
    print(tag,"same p2 parent, rejected p5 root",bad)

expected=({2:1,4:2,5:2,6:1,9:2},{0:2,4:2,8:2,9:1})
fifth_n=sixth_n=total=0
sq={v*v%p for v in range(p)}
for side,rank in product((0,1),(2,3)):
    for s,r in product(range(p),repeat=2):
        if rank==3 and r==(8,7)[side]:
            continue
        rec=fifth(side,rank,s,r)
        if rec is None:
            continue
        fifth_n+=1
        Q,chart=sixth(rec)
        d,l=len(rec[-2]),len(rec[-1])
        q15,m15=Q[1]
        q28,m28=Q[4]
        assert not any(map(any,m28))
        if rank==3:
            assert d==3 and l==4 and all(not any(row[1:]) for row in m15)
            slope=tuple(row[0] for row in m15)
            assert any(slope)
            c,b,A=q28
            assert not any(b[:2])
            assert all(not A[i][j] for i,j in product(range(d),repeat=2)
                       if (i,j)!=(2,2))
            roots=[r0 for r0 in range(p) if qval(q28,(0,0,r0))==0]
            assert len(roots)==expected[side].get(r,0)
            good=len(roots)*p**5
            if s==0 and r==(2,0)[side]:
                u=(0,0,roots[0])
                y,_=affine([slope],[-qval(q15,u)],l)
                j=next(i for i,b in enumerate(slope) if b)
                matched(rec,chart,u,y,u,add(y,unit(l,j),1),("rank3",side))
        elif r==0:
            assert d==3 and l==5 and not any(map(any,m15))
            assert not any(map(any,q15[2]+q28[2]))
            assert affine([q15[1],q28[1]],[-q15[0],-q28[0]],d)[0] is None
            good=0
            if s==0:
                _,bad=chart((0,)*d,(0,)*l,5)
                veto(bad)
                print("rank2 t=0",side,"rejected p5 root",bad)
        else:
            assert r==(8,6)[side] and d==4 and l==5
            assert not any(map(any,m15)) and iszero(q28)
            c,b,A=q15
            x,L=affine(A,[-6*v for v in b],d)
            assert x is not None and len(L)==2 and qval(q15,x)==0
            det=next(t for i in range(d) for j in range(i)
                     if (t:=(A[i][i]*A[j][j]-A[i][j]**2)%p))
            assert (-det)%p not in sq
            q14,m14=Q[0]
            assert iszero(pull(q14,x,L))
            assert not any(mval(m14,x))
            assert all(not dot(row[1:],k)%p for row in m14 for k in L)
            good=p**7
            if s==0:
                xbad=next(add(x,unit(d,i),1) for i in range(d)
                          if qval(q15,add(x,unit(d,i),1)))
                y=(0,)*l
                matched(rec,chart,x,y,xbad,y,("rank2 star",side))
        sixth_n+=bool(good)
        total+=good*p**(14-rank)
assert (fifth_n,sixth_n)==(264,121)
assert total==165*p**16+22*p**19
print("fifth-capable parents, sixth-capable parents",fifth_n,sixth_n)
print("extendible p5 roots, p6 roots",total//p**7,total)
