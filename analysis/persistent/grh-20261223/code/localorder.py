"""Here: python3 -I -B -S code/localorder.py | cmp - code/receipts/localorder.txt"""
from functools import cache
from itertools import product
from math import gcd

@cache
def cyclo(d):
    r=[-1]+[0]*(d-1)+[1]
    for e in range(1,d):
        if d%e:continue
        c=cyclo(e)
        q=[0]*(len(r)-len(c)+1)
        for j in reversed(range(len(q))):
            q[j]=r[j+len(c)-1]
            for i,v in enumerate(c):r[j+i]-=q[j]*v
        assert not any(r)
        r=q
    assert r[-1]==1
    return r

def initial(d,u,v):
    assert d%u==d%v==0 and d%2
    poly=cyclo(d);a=len(poly)-1
    n=a*u*v
    powers=[[int(i==j) for j in range(a)] for i in range(a)]
    for i in range(a,2*a-1):
        y=powers[-1]
        powers.append([r-y[-1]*s for r,s in zip([0]+y[:-1],poly[:-1])])
    triples=list(product(range(a),range(u),range(v)))
    def mult(A,B):
        i,j,k=[x+y for x,y in zip(A,B)]
        c=3**(j//u)*5**(k//v)
        offset=(j%u)*v+(k%v)
        return [((t*u*v+offset),c*w) for t,w in enumerate(powers[i]) if w]
    return [[mult(A,B) for A in triples] for B in triples]

def sparse(y):
    return [(i,r) for i,r in enumerate(y) if r]

def mul(tab,a,b):
    y=[0]*len(tab)
    for i,r in a:
        for j,s in b:
            c=r*s
            for k,w in tab[i][j]:y[k]+=c*w
    return y

def frobenius(tab,p):
    n=len(tab);cols=[]
    for i in range(n):
        a=b=[(i,1)]
        for _ in range(p-1):a=sparse([x%p for x in mul(tab,a,b)])
        cols.append(a)
    return cols

def action(F,x,p):
    y=[0]*len(F)
    for i,a in x:
        for j,b in F[i]:y[j]+=a*b
    return sparse([z%p for z in y])

def pivots(rows,p):
    """Unique reduced echelon form, leading positions mapped to full rows."""
    basis={}
    for v in rows:
        z=[x%p for x in v]
        for i,a in basis.items():
            if z[i]:z=[(t-z[i]*s)%p for t,s in zip(z,a)]
        if not any(z):continue
        j=next(i for i,x in enumerate(z) if x)
        r=pow(z[j],-1,p)
        z=[(x*r)%p for x in z]
        for i,a in basis.items():
            if a[j]:basis[i]=[(t-a[j]*s)%p for t,s in zip(a,z)]
        basis[j]=z
    return basis

def kernel(rows,p,n):
    B=pivots(rows,p)
    return [[(-B[i][j])%p if i in B else int(i==j) for i in range(n)]
            for j in range(n) if j not in B]

def idealizer(tab,p,F):
    n=len(tab);y=F;power=p
    while power<n:
        y=[action(F,x,p) for x in y];power*=p
    T=[[0]*n for _ in range(n)]
    for j,col in enumerate(y):
        for i,r in col:T[i][j]=r
    R=pivots(kernel(T,p,n),p)
    # Full coordinates of v in the basis {R_i, p e_j for j outside pivots}.
    def in_R(v):
        a=v.copy()
        for i,w in R.items():
            if v[i]:
                for j,t in sparse(w):
                    if i!=j:a[j]-=v[i]*t
        for j in range(n):
            if j not in R:
                assert a[j]%p==0
                a[j]//=p
        return a
    W=[sparse(v) for v in R.values()]
    # w*R must lie in p*R, for w in R considered modulo pA.
    def constraints():
        for a in W:
            yield from zip(*(in_R(mul(tab,a,b)) for b in W))
    Z=kernel(constraints(),p,len(W))
    add=pivots(([sum(t*b for t,b in zip(c,col)) for col in zip(*R.values())]
                for c in Z),p)
    return add,n-len(W)

def extend(tab,p,A):
    n=len(tab)
    vec=[sparse(A[i]) if i in A else [(i,1)] for i in range(n)]
    dens=[p if i in A else 1 for i in range(n)]
    result=[[None]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1):
            v=mul(tab,vec[i],vec[j])
            for k in A:
                if v[k]:
                    for m,z in vec[k]:
                        if m!=k:v[m]-=v[k]*z
                    v[k]*=p
            den=dens[i]*dens[j]
            assert all(z%den==0 for z in v)
            result[i][j]=result[j][i]=[(k,z//den) for k,z in sparse(v)]
    return result

def residue(d,u,v,p):
    tab=initial(d,u,v)
    n=len(tab);index=[]
    while True:
        F=frobenius(tab,p)
        A,red=idealizer(tab,p,F)
        if not A:break
        index.append(len(A))
        assert len(index)<200
        tab=extend(tab,p,A)
    T=F;power=p
    while power<n:
        T=[action(F,x,p) for x in T];power*=p
    stable=T
    for f in range(1,red+1):
        T=[action(F,x,p) for x in T]
        if T==stable:break
    else:raise AssertionError('residue degree')
    assert n%red==red%f==0
    print(d,u,v,p,n,sum(index),len(index),n//red,f,red//f,flush=True)
    return n,red,f

def check():
    print('D u v l degree index_valuation steps ramification residue_degree places')
    tests=0
    cases=([(3,3,9,u,v) for u in (1,3) for v in (1,3)]
           +[(3,9,27,3,1),(3,9,27,1,3),(3,5,15,5,1),(3,5,15,1,5),
             (3,7,21,1,1),(3,13,39,1,1),(3,39,117,1,1),(3,21,63,1,1),
             (7,7,49,1,1)])
    for p,d,D,u,v in cases:
        n,r,f=residue(d,u,v,p);N,R,F=residue(D,u,v,p)
        assert (r,f)==(R,F) and N>n and N%n==0
        assert n==u*v*sum(gcd(i,d)==1 for i in range(d))
        assert N==u*v*sum(gcd(i,D)==1 for i in range(D))
        tests+=1
    print('pairs',tests,'PASS')
if __name__=='__main__':check()
