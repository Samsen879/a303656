"""Exact fourth-lift counts reusing one affine elimination per third quotient."""
from collections import Counter
from itertools import combinations, product
from math import comb, factorial, isqrt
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

def kernel(R, piv, n, p):
    K=[]
    for j in range(n):
        if j in piv: continue
        row=[0]*n
        row[j]=1
        for i,h in enumerate(piv): row[h]=-R[i][j]%p
        K.append(row)
    return K

def cubic_values(f,d,p):
    """Recover the total-degree<=3 function on F_p^d in a Newton basis."""
    def indices(prefix,budget):
        if len(prefix)==d:
            yield tuple(prefix)
        else:
            for v in range(min(p-1,budget)+1):
                yield from indices(prefix+[v],budget-v)
    al=list(indices([],3))
    values={a:tuple(f(a)) for a in al}
    terms=[]
    for a in al:
        c=[0]*len(values[a])
        for b in product(*(range(v+1) for v in a)):
            z=(-1)**(sum(a)-sum(b))
            for i,j in zip(a,b): z*=comb(i,j)
            c=[x+z*y for x,y in zip(c,values[b])]
        c=tuple(v%p for v in c)
        if any(c): terms.append((a,c))
    def evaluate(z):
        out=[0]*len(values[(0,)*d])
        for a,c in terms:
            k=1
            for i,j in zip(z,a):
                if i<j:
                    k=0
                    break
                k*=comb(i,j)
            if k:
                for i,v in enumerate(c): out[i]+=k*v
        return tuple(v%p for v in out)
    return evaluate, terms, len(values[(0,)*d])

def cubic_translation_pivots(terms, m, d, p):
    """Find the exact common additive stabilizer of a cubic function.
    
    Return pivots of a linear system whose kernel is that stabilizer.
    """
    # Convert the multivariate Newton expansion to ordinary coefficients.
    poly={}
    for a,c in terms:
        nz=[j for j,k in enumerate(a) if k]
        factor=[(1,), (0,1), (0,-1,1), (0,2,-3,1)]
        for ex in product(*(range(a[j]+1) for j in nz)):
            b=[0]*d
            mult=1
            for j,k in zip(nz,ex):
                b[j]=k
                mult*=factor[a[j]][k]*pow(factorial(a[j]),-1,p)
            if mult%p:
                key=tuple(b)
                row=poly.setdefault(key,[0]*m)
                for i,v in enumerate(c): row[i]=(row[i]+v*mult)%p
    # Derivative of degree 1 and 2 must vanish separately for every
    # translation.  The cubic can have a residual Frobenius shift at p=3.
    der={}
    for a,c in poly.items():
        for j,k in enumerate(a):
            if k:
                b=list(a)
                b[j]-=1
                M=der.setdefault(tuple(b),[[0]*d for i in range(m)])
                for i,v in enumerate(c):M[i][j]=(M[i][j]+k*v)%p
    origin=(0,)*d
    const=der.pop(origin,[[0]*d for i in range(m)])
    E=[row for M in der.values() for row in M]
    if p!=3: return elimination(E+const,d,p)[2]
    R,_,pi=elimination(E,d,p)
    D=kernel(R,pi,d,p)
    free=[j for j in range(d) if j not in pi]
    for j,direction in zip(free,D):
        for a,c in poly.items():
            if sum(a)==3:
                v=1
                for x,k in zip(direction,a):
                    if k: v=(v*pow(x,k,p))%p
                if v:
                    for i,coef in enumerate(c):
                        const[i][j]=(const[i][j]+v*coef)%p
    return elimination(E+const,d,p)[2]

def fourth_lift(F,x0,p, verify_cubic=False):
    assert p>2 and all(p%d for d in range(2,isqrt(p)+1))
    p2,p3,p4=p*p,p**3,p**4
    n=len(x0)
    x0=[x%p for x in x0]
    f=F(x0,p2)
    if not f or any(z%p for z in f): return None
    E=[[int(i==j) for j in range(n)] for i in range(n)]
    J=list(zip(*[[((a-b)//p)%p for a,b in zip(F([x+p*v for x,v in zip(x0,e)],p2),f)] for e in E]))
    R,U,pi=elimination(J,n,p)
    k=len(K:=kernel(R,pi,n,p))
    h=len(f)-len(pi)
    W=U[len(pi):]
    def correction(rhs):
        u=[dot(row,rhs,p) for row in U]
        y=[0]*n
        for i,j in enumerate(pi): y[j]=u[i]
        return y,not any(u[len(pi):])
    y,ok=correction([-z//p for z in f])
    if not ok: return None
    x1=[x+p*z for x,z in zip(x0,y)]
    def combine(origin,t,dirs,scale):
        return [x+scale*sum(a*r[i] for a,r in zip(t,dirs)) for i,x in enumerate(origin)]
    def proj(v):return [dot(row,v,p) for row in W]
    def Q(t):
        f=F(combine(x1,t,K,p),p3)
        assert all(a%p2==0 for a in f)
        return proj([a//p2 for a in f])
    ee=[[int(i==j) for j in range(k)] for i in range(k)]
    q0=Q([0]*k)
    q1=[Q(e) for e in ee]
    q2=[Q([2*v for v in e]) for e in ee]
    H=[[[0]*k for _ in range(k)] for _ in range(h)]
    ell=[[0]*k for _ in range(h)]
    for i in range(k):
        for r in range(h):
            H[r][i][i]=(q2[i][r]-2*q1[i][r]+q0[r])%p
            ell[r][i]=(q1[i][r]-q0[r]-pow(2,-1,p)*H[r][i][i])%p
    for i,j in combinations(range(k),2):
        q=Q([x+y for x,y in zip(ee[i],ee[j])])
        for r in range(h): H[r][i][j]=H[r][j][i]=(q[r]-q1[i][r]-q1[j][r]+q0[r])%p
    R0,_,pi0=elimination(ell+[l for m in H for l in m],k,p)
    D=kernel(R0,pi0,k,p)
    n2=n3=n4=0
    ranks=Counter()
    inv2=pow(2,-1,p)
    polynomials=[(q0[i],[(j,ell[i][j]) for j in pi0 if ell[i][j]],
                  [(j,j,H[i][j][j]*inv2%p) for j in pi0 if H[i][j][j]]+
                  [(j,l,H[i][j][l]) for j,l in combinations(pi0,2) if H[i][j][l]])
                 for i in range(h)]
    def qfast(t):
        return [(c+sum(a*t[j] for j,a in l)+sum(a*t[j]*t[k] for j,k,a in q))%p
                for c,l,q in polynomials]
    for z in product(range(p),repeat=len(pi0)):
        t0=[0]*k
        for i,j in enumerate(pi0): t0[j]=z[i]
        q=qfast(t0)
        if verify_cubic: assert q==Q(t0)
        if any(q): continue
        n2+=p**len(D)
        n3+=p**(len(D)+k)
        M=[[(ell[i][j]+dot(H[i][j],t0,p))%p for j in range(k)] for i in range(h)]
        _,G,piM=elimination(M,k,p)
        rank=len(piM)
        def remaining(ds):
            t=combine(t0,ds,D,1)
            x=combine(x1,t,K,p)
            f=F(x,p3)
            y,ok=correction([-z//p2 for z in f])
            assert ok
            y=[a+p2*b for a,b in zip(x,y)]
            v=F(y,p4)
            assert all(z%p3==0 for z in v)
            b=proj([z//p3 for z in v])
            return tuple(dot(g,b,p) for g in G[rank:])
        if rank==h:
            count=p**len(D)
        else:
            gate,terms,width=cubic_values(remaining,len(D),p)
            piv=cubic_translation_pivots(terms,width,len(D),p)
            count=0
            for active in product(range(p),repeat=len(piv)):
                ds=[0]*len(D)
                for i,z in zip(piv,active):ds[i]=z
                if not any(gate(ds)):count+=p**(len(D)-len(piv))
            if verify_cubic:
                values=list(product(range(p),repeat=len(D)))
                assert all(gate(ds)==remaining(ds) for ds in values)
                assert count==sum(not any(gate(ds)) for ds in values)
        if count:
            ranks[rank]+=count
            n4+=count*p**(2*k-rank)
    return n2,n3,n4,dict(ranks)

def f3(x,m):
    a,y,z,w=x
    t=(y+z)**2+3*w-9
    return ((a+y*z)%m,t%m,(t+z**3)%m)

def f5(x,m):
    a,y,z,w=x
    t=y*y-z*z
    return a%m,t%m,(t+w**3)%m

def brute(F,p,m):
    return sum(not any(F(x,m)) for x in product(range(0,m,p),repeat=4))

if __name__=="__main__":
    got=fourth_lift(f3,[0,0,0,0],3,verify_cubic=True)
    assert got[:3]==(9,243,729),got
    assert [brute(f3,3,m) for m in (9,27,81)]==[27,243,729]
    got=fourth_lift(f5,[0,0,0,0],5,verify_cubic=True)
    assert got==(45,5625,40625,{0:1,1:8}),got
    # a=0 forced exactly, so three remaining axes form the complete cube.
    independent=sum((y*y-z*z)%625==0 and w**3%625==0
                    for y,z,w in product(range(0,625,5),repeat=3))
    assert independent==40625
    print("PASS exact fourth lift p3/p5, rank-zero and rank-one parent classes",got)
