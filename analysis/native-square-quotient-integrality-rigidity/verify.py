def verify_native():
    from fractions import Fraction as F
    from itertools import combinations_with_replacement as cw, product

    C,U,W=20186395111860173428050,696150,156026934144900
    K=C-U*(127*103*131*151+1)//2
    N,a,b=C//2,U//2,(U+W)//2
    assert all(x%2==0 for x in (C,K,U,W))
    assert 4<=a<b<K//4 and K+U<C and N>b+8
    assert (C-K)//2-2*a>=4 and 3**4>16
    M=4*84**2*2**37962
    assert 56**2*(4*M)<2**38000
    assert 16**2+12**2<16**3

    def logs(n):
        x=F(n-1,n+1)
        L=sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
        return L,L+2*x**257/(257*(1-x*x))

    _,r2=logs(2)
    l3,r3=logs(3)
    l5,r5=logs(5)
    assert N*l5>N*r3+b*r5+19015*r2

    exps=((0,0),(N,0),((K+U)//2,0),(K//2,0),(0,N),(0,a),(0,b))
    def interval(row):
        i,j=(sum(exps[k][h] for k in row) for h in (0,1))
        return i*l3+j*l5,i*r3+j*r5
    vals=sorted(map(interval,cw(range(7),2)))
    assert len(vals)==28
    assert min(y[0]-x[1] for x,y in zip(vals,vals[1:]))>19014*r2

    def packet(x,u,v,Y,z,w):
        h1,h2=u*u+z*z,v*v+w*w
        G,S,r=v+z,h1+h2,h2-h1
        q,p=2*S-G*G,2*S+G*G
        return ((Y*q+G*r,x*p),
                (4*x*G*Y-x*q,Y*q+G*r+4*x*x*G),
                (4*x*G*Y+x*q,Y*q+G*r-4*x*x*G))
    def norm(a):
        return a[0]**2+a[1]**2

    # Each residual has degree at most six in each variable.
    for x,u,v,Y,z,w in product(range(7),repeat=6):
        f0,f1,f2=packet(x,u,v,Y,z,w)
        R=16*x*x*(v+z)**2
        H=Y*Y+x*x
        assert norm(f1)-norm(f0)==R*(H-u*u-z*z)
        assert norm(f2)-norm(f0)==R*(H-v*v-w*w)

    p=5
    x,u,v,Y,z,w=(pow(3,N,p),pow(3,(K+U)//2,p),pow(3,K//2,p),
                 pow(5,N,p),pow(5,a,p),pow(5,b,p))
    assert (Y,z,w)==(0,0,0) and 16*x*x*(v+z)**2%p!=0
    print("PASS mixed-plane packet, native height and 5-adic veto, square-root size and separation")

verify_native()

from fractions import Fraction as F
from itertools import combinations_with_replacement as cw, product

def add(*ps):
    d={}
    for p in ps:
        for m,c in p.items():
            d[m]=d.get(m,0)+c
    return {m:c for m,c in d.items() if c}

def mult(*ps):
    d={():1}
    for p in ps:
        q={}
        for a,b in product(d,p):
            m=tuple(sorted(a+b))
            q[m]=q.get(m,0)+d[a]*p[b]
        d={m:c for m,c in q.items() if c}
    return d

def sc(c,p): return {m:c*v for m,v in p.items() if c*v}
def sq(p): return mult(p,p)
def dif(p,q): return add(p,sc(-1,q))
def mon(d): return list(cw(range(6),d))
def polynomial(coef,ms): return {m:c for m,c in zip(ms,coef) if c}
def points(n,d): return [t for t in product(range(d+1),repeat=n) if sum(t)<=d]

x,u,v,y,z,w=({(i,):1} for i in range(6))
h1,h2=add(sq(u),sq(z)),add(sq(v),sq(w))
S,r=add(h1,h2),dif(h2,h1)
g=add(v,z)
planes=(0,1,2,0,1,2)
def countplanes(f):
    return len({planes[i] for m in f for i in m})
assert sorted(map(countplanes,(x,v))) == [1,1]
assert sorted(map(countplanes,(x,g))) == [1,2]
q,p=dif(sc(2,S),sq(g)),add(sc(2,S),sq(g))
h=mult(g,r)
P=[add(mult(y,q),h),mult(x,p),
   dif(sc(4,mult(x,g,y)),mult(x,q)),
   add(mult(y,q),h,sc(4,mult(x,x,g))),
   add(sc(4,mult(x,g,y)),mult(x,q)),
   add(mult(y,q),h,sc(-4,mult(x,x,g)))]
Delta=[dif(add(sq(y),sq(x)),h) for h in (h1,h2)]

# Fixed degree d matrix for unknown degree d-3 in each real
# coordinate of F, followed by the degree d-2 part of R.
def setup(d):
    M,T,J=mon(d-3),mon(d-2),mon(d)
    N=len(J)
    key={m:i for i,m in enumerate(J)}
    rows=[{} for _ in range(2*N)]
    for i,p in enumerate(P):
        for k,m in enumerate(M):
            for j,sign in ([(0,-1),(1,-1)] if i<2 else [(i//2-1,1)]):
                for a,c in mult(p,{m:2*sign}).items():
                    rows[j*N+key[a]][i*len(M)+k]=c
    for j in range(2):
        for k,m in enumerate(T):
            for a,c in mult(Delta[j],{m:-1}).items():
                rows[j*N+key[a]][6*len(M)+k]=c
    return M,T,J,rows

def eliminate(rows,n):
    rows=[{i:F(c) for i,c in row.items()} for row in rows]
    piv=[]
    k=0
    for i in range(n):
        j=next((j for j in range(k,len(rows)) if i in rows[j]),None)
        if j is None: continue
        rows[k],rows[j]=rows[j],rows[k]
        c=rows[k][i]
        row=rows[k]={j:a/c for j,a in rows[k].items()}
        for l,other in enumerate(rows):
            if l==k or i not in other: continue
            b=other[i]
            for j,a in row.items():
                c=other.get(j,0)-b*a
                if c: other[j]=c
                else: other.pop(j,None)
        piv.append(i)
        k+=1
    return rows,piv

def decode(coeff,M,T):
    n=len(M)
    return ([polynomial(coeff[i*n:(i+1)*n],M) for i in range(6)],
            polynomial(coeff[6*n:],T))

def norms(B): return [add(sq(B[i]),sq(B[i+1])) for i in (0,2,4)]
def cross(B,C):
    return [sc(2,add(mult(B[i],C[i]),mult(B[i+1],C[i+1]))) for i in (0,2,4)]
def pair(A): return [dif(A[1],A[0]),dif(A[2],A[0])]

assert pair(norms(P)) == [sc(16,mult(x,x,g,g,D)) for D in Delta]

M,T,J,rows=setup(5)
n=6*len(M)+len(T)
rr,piv=eliminate(rows,n)
free=[i for i in range(n) if i not in piv]
assert (len(rows),n,len(piv),free)==(504,182,176,[125,130,142,144,146,180])
basis=[]
for f in free:
    c=[0]*n
    c[f]=1
    for i,k in enumerate(piv): c[k]=-rr[i].get(f,0)
    basis.append(c)
parts=[decode(c,M,T)[1] for c in basis]
assert parts==[
    {},mult(g,x,x),mult(g,x,y),mult(g,g,x),
    mult(x,add(sq(u),sq(w),sc(-2,mult(v,z)))),
    add(h,mult(y,q))
]
def tangent(t):
    return decode([sum(b[i]*a for b,a in zip(basis,t)) for i in range(n)],M,T)

for t in points(6,2):
    B,R=tangent(t)
    U,V=pair(norms(B))
    witness=V.get((1,1,5,5),0)-U.get((1,1,1,1),0)
    assert witness == -F(t[4]**2+4*t[5]**2,16)

# Batched exact solves against all simplex points.
def solve(d,forcing):
    M,T,J,rows=setup(d)
    n=6*len(M)+len(T)
    N=len(J)
    for k,fs in enumerate(forcing):
        for i,fs_i in enumerate(fs):
            for j,m in enumerate(J):
                c=fs_i.get(m,0)
                if c: rows[i*N+j][n+k]=-c
    rr,piv=eliminate(rows,n)
    assert piv==list(range(n)) and not any(rr[n:])
    return [decode([rr[i].get(n+k,0) for i in range(n)],M,T)
            for k in range(len(forcing))]

ts=points(4,6)
Bs=[tangent(t+(0,0))[0] for t in ts]
Cs=solve(4,[pair(norms(B)) for B in Bs])
Es=solve(3,[pair(cross(B,C)) for B,(C,_) in zip(Bs,Cs)])
for t,B,(C,R2),(E,R1) in zip(ts,Bs,Cs,Es):
    a,b,c,d=t
    L=sc(F(1,8),add(sc(b,x),sc(c,y),sc(d,g)))
    k=F(32*a*c-b*c+2*b*d,512)
    assert R2==add(sq(L),sc(8*k,mult(x,g)))
    assert R1==sc(2*k,L)
    V=pair([add(i,j) for i,j in zip(norms(C),cross(B,E))])
    assert V==[sc(k*k,D) for D in Delta]
    R3=tangent(t+(0,0))[1]
    R0=V[0].get((3,3),0)
    assert add(sc(16,mult(x,x,g,g)),R3,R2,R1,{():R0})==sq(
        add(sc(4,mult(x,g)),L,{():k}))
    assert pair(cross(C,E))==[{},{}] and pair(norms(E))==[{},{}]

print("PASS mixed fixed parent: rank 176; quartic obstruction; unique lower layers; R is a square")
