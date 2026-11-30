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
q,p=dif(sc(2,S),sq(v)),add(sc(2,S),sq(v))
g=mult(v,r)
P=[add(mult(y,q),g),mult(x,p),
   dif(sc(4,mult(x,v,y)),mult(x,q)),
   add(mult(y,q),g,sc(4,mult(x,x,v))),
   add(sc(4,mult(x,v,y)),mult(x,q)),
   add(mult(y,q),g,sc(-4,mult(x,x,v)))]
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

assert pair(norms(P)) == [sc(16,mult(x,x,v,v,D)) for D in Delta]

M,T,J,rows=setup(5)
n=6*len(M)+len(T)
rr,piv=eliminate(rows,n)
free=[i for i in range(n) if i not in piv]
assert (len(rows),n,len(piv),free)==(504,182,176,[125,128,137,138,146,177])
basis=[]
for f in free:
    c=[0]*n
    c[f]=1
    for i,k in enumerate(piv): c[k]=-rr[i].get(f,0)
    basis.append(c)
parts=[decode(c,M,T)[1] for c in basis]
assert parts==[
    {},mult(v,x,x),mult(v,v,x),mult(v,x,y),mult(x,add(h1,sq(w))),
    add(sc(F(1,2),mult(v,r)),sc(F(1,2),mult(y,q)))
]
def tangent(t):
    return decode([sum(b[i]*a for b,a in zip(basis,t)) for i in range(n)],M,T)

for t in points(6,2):
    B,R=tangent(t)
    U,V=pair(norms(B))
    witness=V.get((1,1,5,5),0)-U.get((1,1,1,1),0)
    assert witness == -F(t[4]**2+t[5]**2,16)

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
    L=sc(F(1,8),add(sc(b,x),sc(c,v),sc(d,y)))
    k=F(32*a*d+2*b*c-b*d,512)
    assert R2==add(sq(L),sc(8*k,mult(x,v)))
    assert R1==sc(2*k,L)
    V=pair([add(i,j) for i,j in zip(norms(C),cross(B,E))])
    assert V==[sc(k*k,D) for D in Delta]
    assert pair(cross(C,E))==[{},{}] and pair(norms(E))==[{},{}]

print("PASS 504x182 rank 176; quartic obstruction; unique lower layers; R is a square")
