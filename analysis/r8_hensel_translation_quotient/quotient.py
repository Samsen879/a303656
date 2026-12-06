"""Exact common-translation reduction for the odd-prime third lift."""
from itertools import combinations, product
from math import isqrt

def elimination(M, n, p):
    """Return RREF, its row-operation matrix, and pivot columns."""
    m = len(M)
    A = [[x % p for x in row]+[int(i==j) for j in range(m)]
         for i,row in enumerate(M)]
    piv = []
    for q in range(n):
        i = len(piv)
        k = next((k for k in range(i,m) if A[k][q]),None)
        if k is None:
            continue
        A[i],A[k] = A[k],A[i]
        z = pow(A[i][q],-1,p)
        A[i] = [z*x % p for x in A[i]]
        for j in range(m):
            if j!=i and (z:=A[j][q]):
                A[j] = [(a-z*b)%p for a,b in zip(A[j],A[i])]
        piv.append(q)
    return [r[:n] for r in A],[r[n:] for r in A],piv

def dot(a,b,p):
    return sum(x*y for x,y in zip(a,b)) % p

def third_lift(F, x0, p):
    """F(x, modulus) is coefficientwise integer-polynomial residue evaluation.

    Result counts over the specified mod-p point, not all mod-p points.
    """
    assert p>2 and all(p%d for d in range(2,isqrt(p)+1))
    p2,p3=p*p,p**3
    n=len(x0)
    x0=[x%p for x in x0]
    f=F(x0,p2)
    if any(v%p for v in f):
        return None
    pp=[]
    for i in range(n):
        u=x0[:]
        u[i]+=p
        pp.append([((v-w)//p)%p for v,w in zip(F(u,p2),f)])
    R,U,pi=elimination(list(zip(*pp)),n,p)
    rank=len(pi)
    b=[dot(row,[-v//p for v in f],p) for row in U]
    if any(b[rank:]):
        return None
    K=[]
    for j in range(n):
        if j not in pi:
            k=[0]*n
            k[j]=1
            for i,h in enumerate(pi):
                k[h]=-R[i][j]%p
            K.append(k)
    d=len(K)
    x1=x0[:]
    for i,j in enumerate(pi):
        x1[j]+=p*b[i]
    left=U[rank:]
    def Q(t):
        x=[x1[i]+p*sum(a*k[i] for a,k in zip(t,K)) for i in range(n)]
        fs=F(x,p3)
        assert all(v%p2==0 for v in fs)
        return [dot(row,[v//p2 for v in fs],p) for row in left]
    es=[[int(j==i) for j in range(d)] for i in range(d)]
    Q0=Q([0]*d)
    size=len(Q0)
    a=[Q(e) for e in es]
    aa=[Q([2*x for x in e]) for e in es]
    H=[[[0]*d for _ in range(d)] for _ in range(size)]
    ell=[[0]*d for _ in range(size)]
    inv2=pow(2,-1,p)
    for i in range(d):
        for h in range(size):
            H[h][i][i]=(aa[i][h]-2*a[i][h]+Q0[h])%p
            ell[h][i]=(a[i][h]-Q0[h]-inv2*H[h][i][i])%p
    for i,j in combinations(range(d),2):
        v=Q([x+y for x,y in zip(es[i],es[j])])
        for h,z in enumerate(v):
            H[h][i][j]=H[h][j][i]=(z-a[i][h]-a[j][h]+Q0[h])%p
    stack=ell+[v for M in H for v in M]
    _,_,keep=elimination(stack,d,p)
    polys=[(Q0[h],[ell[h][i] for i in keep],
            [[inv2*H[h][i][j]%p for j in keep] for i in keep])
           for h in range(size)]
    def eligible(t):
        for c,l,h in polys:
            s=c+sum(x*y for x,y in zip(l,t))
            s+=sum(a*hij*b for a,row in zip(t,h) for hij,b in zip(row,t))
            if s%p:
                return False
        return True
    count=sum(eligible(t) for t in product(range(p),repeat=len(keep)))
    count2=count*p**(d-len(keep))
    return (d,len(keep),count2,count2*p**d)
