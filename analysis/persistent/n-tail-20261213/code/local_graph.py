# OPENBLAS_NUM_THREADS=1 python3 -I -B code/local_graph.py
"""Primitive graph, minimal local displacement, balanced prime powers."""
from sympy import Matrix, Rational as Z, eye,diag,zeros
from itertools import product,combinations
from math import prod
from collections import Counter,defaultdict
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fold_gap import vp
from random import Random
rng=Random(1001)
C=Counter()
def val(x,p):
    if not x:return 10**7
    a=Z(x)
    return vp(int(a.p),p)-vp(int(a.q),p)

def mod(x,p):
    if not x:return 0
    a=Z(x)
    assert int(a.q)%p
    return int(a.p)*pow(int(a.q),-1,p)%p

def reduce(M,p):return M.applyfunc(lambda x:mod(x,p))
def pivs(B,p):
    A=[[int(v)%p for v in w] for w in B.tolist()]
    n=len(A)
    ix=[]
    for j in range(B.cols):
        t=len(ix)
        i=next((i for i in range(t,n) if A[i][j]),None)
        if i is None:continue
        A[t],A[i]=A[i],A[t]
        s=pow(A[t][j],-1,p)
        A[t]=[s*x%p for x in A[t]]
        for i in range(t+1,n):
            if A[i][j]:
                a=A[i][j]
                A[i]=[(x-a*b)%p for x,b in zip(A[i],A[t])]
        ix.append(j)
    return ix
def rk(A,p):return len(pivs(A,p))

def graph(A,p):
    # pivot columns over the valuation ring until the reduction is primitive
    G=eye(A.rows).col_join(A)
    for j in range(G.cols):
        z,a,b=min((val(G[u,v],p),u,v) for u in range(G.rows) for v in range(j,G.cols))
        assert z<=0
        G.col_swap(j,b)
        G[:,j]=G[:,j]/G[a,j]
        for i in range(G.cols):
            if i!=j:G[:,i]-=G[a,i]*G[:,j]
    assert G[A.rows:,:]==A*G[:A.rows,:]
    assert rk(reduce(G,p),p)==A.rows
    return G

def candidates(p,n):
    for i in range(n):yield tuple(int(i==j) for j in range(n))
    local_rng=Random(p+1000*n)
    for i in range(100):yield tuple(local_rng.randrange(p) for j in range(n))
    yield from product(range(p),repeat=n)

def local(A,x,p,brute=False):
    n=A.rows
    G=graph(A,p)
    g=reduce(G,p)
    u=g[:n,:];v=g[n:,:]
    bad=sorted({i%p for i in x})
    tests=[u]+[v-b*u for b in bad]
    r=n-min(rk(T,p) for T in tests)
    W=zeros(n,0)
    for j in range(n-r):
        for z in candidates(p,n):
            B=W.row_join(Matrix(z))
            if all(rk(T*B,p)>j for T in tests):
                W=B;break
        assert W.cols==j+1
    U=(G*W)[:n,:];V=(G*W)[n:,:]
    for j in range(n-r,n):
        for i in range(n):
            B=U.row_join(eye(n)[:,i])
            if rk(reduce(B,p),p)>j:break
        for z in candidates(p,n):
            D=V.row_join(Matrix(z))
            if all(rk(reduce(D-b*B,p),p)>j for b in bad):
                U=B;V=D;break
        assert U.cols==j+1
    S=V*U.inv()
    assert all(val(z,p)>=0 for z in S)
    assert (A-S).rank()==r
    assert all(val((b*eye(n)-S).det(),p)==0 for b in bad)
    if brute:
        best=n
        for z in product(range(p),repeat=n*n):
            T=Matrix(n,n,z)
            if any(rk(T-b*eye(n),p)<n for b in bad):continue
            best=min(best,rk(v-T*u,p))
        assert r==best
        C['brute']+=1
    C['graphs']+=1;C['nonintegral']+=any(val(z,p)<0 for z in A)
    return r,S

def tree(x,p,r):
    N=max([val(a-b,p) for a,b in combinations(x,2)]+[0])
    assert N<50
    h=0
    for t in range(1,N+1):
        groups=Counter(y%(p**t) for y in x)
        h+=sum(sum(j//r for j in range(m)) for m in groups.values())
    order=sorted(range(len(x)),key=lambda i:[x[i]//p**t%p for t in range(N)])
    c=[order.index(i)%r for i in range(len(x))]
    return h,c

def vand(x,c):
    return Matrix([[y**j if c[i]==a else 0 for a in sorted(set(c)) for j in range(c.count(a))] for i,y in enumerate(x)])

def allcolor(x,c,p):
    return sum(val(x[i]-x[j],p) for i,j in combinations(range(len(x)),2) if c[i]==c[j])

def costs(x,Q,p):
    A=Q.inv()*diag(*x)*Q
    r,S=local(A,x,p,len(x)==2 or len(x)==3 and p==2)
    n=len(x)
    for m in range(1,n+1):
        for I in combinations(range(n),m):
            b,_=tree([x[i] for i in I],p,r)
            for J in combinations(range(n),m):
                w=Q.extract(I,J).det()
                if w:
                    assert val(w,p)>=b
                    C['minors']+=1
                    C['positive']+=b>0
    return A-S

def factors(M):
    B=Matrix.hstack(*M.columnspace())
    I=B.T.rref()[1]
    V=B[list(I),:].inv()*M[list(I),:]
    assert B*V==M
    return B,V

def simultaneous(A,x,ps,solutions):
    rank=max(z.rank() for z in solutions)
    data=[]
    for p,B in zip(ps,solutions):
        U,V=factors(B)
        U=U.row_join(zeros(U.rows,rank-U.cols))
        V=V.col_join(zeros(rank-V.rows,V.cols))
        data.append(list(U)+list(V))
    d=prod(p**max(0,-min(val(z,p) for z in a)) for p,a in zip(ps,data))
    m=[p**(1+2*vp(d,p)) for p in ps];M=prod(m)
    h=[sum(mod(d*data[i][j],b)*(M//b)*pow(M//b,-1,b) for i,b in enumerate(m))%M for j in range(len(data[0]))]
    n=A.rows;U=Matrix(n,rank,h[:n*rank])/d;V=Matrix(rank,n,h[n*rank:])/d
    S=A-U*V
    assert (A-S).rank()==rank
    for p in ps:
        assert all(val(z,p)>=0 for z in S)
        assert all(val((u*eye(n)-S).det(),p)==0 for u in x)
    C['crt']+=1

for n in (2,3,4):
    for j in range(10):
        x=rng.sample(range(1,150,2),n)
        while True:
            Q=Matrix(n,n,[rng.randrange(-6,7) for i in range(n*n)])
            if Q.det():break
        A=Q.inv()*diag(*x)*Q
        ps=(2,3,5)
        if any(z%p==0 for p in ps for z in x):
            x=[30*z+1 for z in x]
            A=Q.inv()*diag(*x)*Q
        simultaneous(A,x,ps,[costs(x,Q,p) for p in ps])
for p in (2,3,5,7):
    for n in (3,4,5,6):
        x=[1+p*(z+p*i) for i,z in enumerate(rng.sample(range(10),n))]
        if len(set(x))!=n:x=[1+p*(i*i+p**3*i) for i in range(n)]
        for r in (1,2,3):
            h,c=tree(x,p,r)
            assert h==allcolor(x,c,p)
            assert h==min(allcolor(x,list(d),p) for d in product(range(r),repeat=n))
            Q=vand(x,c)
            assert val(Q.det(),p)==h
            A=Q.inv()*diag(*x)*Q
            assert local(A,x,p)[0]<=r
            C['trees']+=1
def join(x,prs):
    n=len(x); Q=eye(n);D=1
    local_data=[]
    for p,r in prs:
        h,c=tree(x,p,r);W=vand(x,c)
        D*=p**h
        L=W.inv()
        for i in range(n):
            u=L[i,:]*Q
            a,j=min((val(u[j],p),j) for j in range(n))
            if a>=0:continue
            m=p**(-a)
            for t in range(n):
                if t!=j:Q[:,t]-=mod(u[t]/u[j],m)*Q[:,j]
            Q[:,j]*=m
        assert Q.det()==D
        local_data.append((p,r,L))
    A=Q.inv()*diag(*x)*Q
    for p,r,L in local_data:
        assert all(val(z,p)>=0 for z in L*Q)
        assert val((L*Q).det(),p)==0
        assert local(A,x,p)[0]<=r
    C['intersections']+=1
    C['nonunitindex']+=D>1
for n in (3,4,5):
    for a in (1,2,3):
        x=[9**(a*(i//2))*25**(a*(i%2)) for i in range(n)]
        for r in (1,2):join(x,[(7,r),(11,1),(13,1),(19,1)])
        x=rng.sample(range(1,100,2),n)
        Q=Matrix(n,n,[rng.randrange(-5,6) for i in range(n*n)])+100*eye(n)
        Q[:,0]*=2**3
        for p in (2,):
            costs(x,Q,p)
print(C)
