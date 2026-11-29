"""Exact fixed-parent fifth-lift tool for odd p."""
from itertools import product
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

def addcols(x,cols,t,scale=1):
    return [a+scale*sum(u[i]*q for u,q in zip(cols,t)) for i,a in enumerate(x)]

def unit(n,i):
    return tuple(int(i==j) for j in range(n))

def solver(M,n,p):
    R,U,pi=elimination(M,n,p)
    def sol(b):
        u=[dot(row,b,p) for row in U]
        if any(u[len(pi):]):return None
        z=[0]*n
        for i,j in enumerate(pi):z[j]=u[i]
        return z
    return sol, kernel(R,pi,n,p), U[len(pi):],len(pi)

def detect_jac(F,x,p):
    f=F(x,p*p)
    n=len(x)
    shifts=[[x[j]+p*int(i==j) for j in range(n)] for i in range(n)]
    cols=[[(b-a)//p%p for a,b in zip(f,F(y,p*p))] for y in shifts]
    return list(zip(*cols))

def fixed_parent_gate(F,x,p):
    """Input explicit parent representative x with F(x)=0 mod p²."""
    f=F(x,p**3)
    assert all(a%p**2==0 for a in f)
    J=detect_jac(F,x,p)
    sj,K,W,rank=solver(J,len(x),p)
    k=len(K)
    project=lambda M,u:[dot(row,u,p) for row in M]
    a=sj([-v//p**2 for v in f])
    if a is None:return None
    y=[u+p**2*v for u,v in zip(x,a)]
    f=F(y,p**4)
    assert all(a%p**3==0 for a in f)
    cols=[[((b-a)//p**3)%p for a,b in zip(f,F(addcols(y,[K[j]],[1],p**2),p**4))]
          for j in range(k)]
    M=[project(cols,row) for row in W]
    sm,T,E,r=solver(M,k,p)
    u0=sm([-a for a in project(W,[a//p**3 for a in f])])
    if u0 is None:return (k,r,None)
    direction=[[sum(coef*row[i] for coef,row in zip(col,K)) for i in range(len(x))] for col in T]
    Y0=addcols(y,K,u0,p**2)
    d=len(T)
    def correction(x):
        f=F(x,p**4)
        assert all(a%p**3==0 for a in f)
        z=sj([-a//p**3 for a in f]);assert z is not None
        return z
    w0=correction(Y0)
    wc=[]
    for i in range(d):
        z=correction(addcols(Y0,direction,unit(d,i),p**2))
        wc.append([a-b for a,b in zip(z,w0)])
    def sample(v):
        Y=addcols(Y0,direction,v,p**2)
        w=addcols(w0,wc,v)
        Z=[a+p**3*b for a,b in zip(Y,w)]
        f=F(Z,p**5)
        assert all(a%p**4==0 for a in f)
        return project(E,project(W,[a//p**4 for a in f]))
    return k,r,(d,sample)

def enumerate_gate(F,x,p,verify=False):
    G=fixed_parent_gate(F,x,p)
    if G is None or G[2] is None:return 0,None
    k,r,(d,S)=G
    z=S((0,)*d)
    L=[S(unit(d,i)) for i in range(d)]
    sq=[S(tuple(2*z for z in unit(d,i))) for i in range(d)]
    diag=[[pow(2,-1,p)*(c-2*b+a)%p for a,b,c in zip(z,L[i],sq[i])] for i in range(d)]
    lin=[[(b-a-c)%p for a,b,c in zip(z,L[i],diag[i])] for i in range(d)]
    cross={}
    for i in range(d):
        for j in range(i+1,d):
            cross[i,j]=[(c-b1-b2+a)%p for a,b1,b2,c in zip(
                z,L[i],L[j],S(tuple(a+b for a,b in zip(unit(d,i),unit(d,j)))))]
    terms=[]
    for i in range(len(z)):
        terms.append((i,z[i],[(j,lin[j][i],diag[j][i]) for j in range(d) if (lin[j][i] or diag[j][i])],
                      [(j,k,c[i]) for (j,k),c in cross.items() if c[i]]))
    if any(c and not l and not t for _,c,l,t in terms):
        if not verify:return 0,(k,r,d,z,terms)
    allowed=0
    for v in product(range(p),repeat=d):
        got=[(c+sum(a*v[j]+b*v[j]**2 for j,a,b in l)+sum(a*v[j]*v[k] for j,k,a in t))%p
             for _,c,l,t in terms]
        if verify:assert got==S(v),(x,v,got,S(v))
        allowed+=not any(got)
    return allowed*p**(2*k-r),(k,r,d,z,terms)
