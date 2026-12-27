# Replay: python3 -I -B -S code/moving_roots.py
from collections import Counter
from itertools import product
from math import comb, gcd, factorial, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from tangent_form import val,slope
from jet_height import kernel
from log_dilation import basis,tri

def rho(A,p,B):
    mod=p**B
    T=[[x%mod for x in row] for row in A]
    size=0
    while T and T[0]:
        v,i,j=min((val(x,p),i,j) for i,row in enumerate(T)
                  for j,x in enumerate(row))
        if v>=B:return size
        size+=B-v
        row=T.pop(i)
        piv=pow(row[j]//p**v,-1,mod)
        row=[x*piv%mod for x in row]
        T=[[(x-t[j]//p**v*y)%mod for l,(x,y) in enumerate(zip(t,row)) if l!=j]
           for t in T]
    return size

def roots(p,D,R,S):
    a,b=9**D,25**D
    e=val(gcd(a-1,b-1),p)
    assert 1<=e<=10
    B=e*sum(S)
    W=B+sum(s*t*(e+val(r-q,p)) for i,(r,s) in enumerate(zip(R,S))
            for q,t in zip(R[:i],S[:i]))
    flip,lam=slope(a,b,p,1,W+e+1)
    c=b if flip else a
    mod=p**W
    Z=[(pow(c,-pow(r,-1,mod),mod)-1)%mod for r in R]
    for i,r in enumerate(R):
        assert pow(Z[i]+1,r,mod)*c%mod==1
        for j in range(i):
            assert val(Z[i]-Z[j],p)==e+val(r-R[j],p)
    return Z,e,B,W,flip,lam

def sharp(p,R,S,M,T,root,ctr):
    Z,e,B,W,flip,lam=root
    size=sum(S)
    H=[];lower=B
    for i,(z,r,s,m,tau) in enumerate(zip(Z,R,S,M,T,strict=True)):
        excess=[(val(r-q,p),d) for j,(q,d) in enumerate(zip(R,S)) if j!=i]
        for k in range(s):
            h=W if k<m else min(W,max(0,tau-val(factorial(k),p)))
            H.append([p**(W-h)*comb(l,k)*z**(l-k) if l>=k else 0
                      for l in range(size)])
            if k>=m:
                cost=sum(v*d for v,d in excess)+(s-1-k)*max([0]+[v for v,d in excess])
                lower=min(lower,max(0,tau-val(factorial(k),p))+k*e-cost)
    lower=max(lower,e*sum(M))
    w=min(B,W-rho(H+[[1]+[0]*(size-1)],p,W)+rho(H,p,W))
    assert lower<=w<=B,(p,R,S,M,T,Z,e,W,lower,w,B,H)
    ctr['exact']+=1
    ctr['improve']+=int(lower<w)
    ctr['overlap']+=int(w>max(S)*e)
    ctr['close']+=int(len(set(r%p for r in R))<len(R))
    if p**(W*size)<=300000:
        test=B
        for a in product(range(p**W),repeat=size):
            if val(a[0],p)<test and all(sum(x*y for x,y in zip(a,row))%p**W==0
                                       for row in H):
                test=val(a[0],p)
        assert w==test
        ctr['exhaust']+=1
    if all(s<=m+1 for s,m in zip(S,M)):
        J=[(i,max(0,tau-val(factorial(m),p))-sum((e+val(r-q,p))*d
                for j,(q,d) in enumerate(zip(R,M)) if j!=i))
                for i,(r,m,s,tau) in enumerate(zip(R,M,S,T)) if s>m]
        extra=len(J)*e
        for n in range(len(J)):
            i,h=max(J,key=lambda a:a[1]);extra=min(extra,e*n+max(0,h))
            J=[(j,t-e-val(R[i]-R[j],p)) for j,t in J if j!=i]
        assert extra+e*sum(M)==w
        ctr['greedy']+=1
    return lower,w

def system(E,L,D,R,S,dirs):
    rows=[]
    for r,s,dr in zip(R,S,dirs,strict=True):
        c=L*r-D
        weight=[9**(c*(i//r)+max(-c,0)*max(x for x,y in E)//r)
               *25**(c*(j//r)+max(-c,0)*max(y for x,y in E)//r) for i,j in E]
        assert all(type(w)==int for w in weight)
        for h in sorted(set((i%r,j%r) for i,j in E)):
            if dr:
                u,v=dr
                W=[[(u*i+v*j)**k for i,j in E] for k in range(s)]
            else:
                W=[[i**a*j**b for i,j in E] for a,b in tri(s-1)]
            rows.extend([[w*t if (i%r,j%r)==h else 0 for (i,j),w,t in zip(E,weight,row)]
                         for row in W])
    return basis(rows)

def arithmetic():
    ctr=Counter()
    for p,D in [(7,3),(11,5),(19,9),(7,21)]:
        for R,S in [([1],[2]),([1,2],[1,1]),([1,2],[2,2]),([1,1+p],[2,2]),
                    ([1,2,1+p],[3,3,2]),([1,1+p**2],[4,4]),([2,3],[8,2])]:
            root=roots(p,D,R,S)
            z,e,B,W,flip,lam=root
            for t in sorted({0,1,2,3,4,6,9,B}):
                M=[1]*len(R)
                T=[t]*len(R)
                lower,w=sharp(p,R,S,M,T,root,ctr)
                if p==7 and D==3 and S==[2,2] and t<=4:
                    print(R,t,lower,w)
                if sum(r*s for r,s in zip(R,S))<=6 and t in [0,2,4]:
                    apx=lam%p**t
                    if (apx-lam)%p**(t+1)==0:apx+=p**t
                    assert val(apx-lam,p)==t
                    dr=(apx,1) if flip else (1,apx)
                    L=1
                    E=tri(sum(r*s for r,s in zip(R,S)))
                    K=kernel(system(E,L,D,R,S,[dr]*len(R)))
                    vs=[sum(v*9**(i*L)*25**(j*L) for v,(i,j) in zip(f,E)) for f in K]
                    assert w<=min(val(x,p) for x in vs)<10**8
                    ctr['integer']+=len(K)
                    ctr['attain']+=int(w==min(val(x,p) for x in vs))
                    ctr['systems']+=1
            assert sharp(p,R,S,S,[0]*len(R),root,ctr)==(B,B)
    R=[1,2,8,50];S=[3,2,2,3];M=[2,1,1,2]
    root=roots(7,3,R,S)
    for T in product([4,8,12,16],repeat=4):sharp(7,R,S,M,T,root,ctr)
    print(ctr)

if __name__=='__main__':arithmetic()
