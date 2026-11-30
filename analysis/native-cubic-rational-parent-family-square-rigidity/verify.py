import sympy as sp
from sympy.polys.matrices import DomainMatrix
from collections import defaultdict
s=sp.Symbol("s")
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
q,p=dif(sc(2*s,S),sc(1/s,sq(v))),add(sc(2*s,S),sc(1/s,sq(v)))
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

def decode(coeff,M,T):
    n=len(M)
    return ([polynomial(coeff[i*n:(i+1)*n],M) for i in range(6)],
            polynomial(coeff[6*n:],T))

def norms(B): return [add(sq(B[i]),sq(B[i+1])) for i in (0,2,4)]
def cross(B,C):
    return [sc(2,add(mult(B[i],C[i]),mult(B[i+1],C[i+1]))) for i in (0,2,4)]
def pair(A): return [dif(A[1],A[0]),dif(A[2],A[0])]

def chi(m):
    out=0
    for i in m:out^=(1,2,16,16,4,8)[i]
    return out

def plan(d,K,convert,generic):
    zero,one=K.zero,K.one
    M,T,J,rows=setup(d)
    n=6*len(M)+len(T)
    tags=[chi(m)^c for c in (16,1,1,16,1,16) for m in M]+[chi(m) for m in T]
    graph=defaultdict(set)
    for i,row in enumerate(rows):
        for j in row:
            assert chi(J[i%len(J)])==tags[j]
            graph[~i].add(j); graph[j].add(~i)
    free,inverses={},[]
    rmax=cmax=0
    remain=set(range(n))
    while remain:
        start=min(remain); reached={start}; todo=[start]
        for k in todo:
            for j in graph[k]-reached:reached.add(j);todo.append(j)
        rr=sorted(~i for i in reached if i<0)
        cc=sorted(i for i in reached if i>=0)
        remain-=reached
        rmax=max(rmax,len(rr));cmax=max(cmax,len(cc))
        ix={c:j for j,c in enumerate(cc)}
        entries={}
        for i,r in enumerate(rr):
            row={ix[c]:convert(a) for c,a in rows[r].items()}
            row={j:a for j,a in row.items() if a}
            if row: entries[i]=row
        DM=DomainMatrix(entries,(len(rr),len(cc)),K)
        rf,piv=DM.rref()
        _,ixrows=DM.transpose().rref()
        minor=DM.extract(ixrows,piv).to_dense()
        det=minor.det()
        assert det
        if generic:
            for a in sp.fraction(sp.factor(K.to_sympy(det))):
                assert {f for f,_ in sp.factor_list(a)[1]} <= {s,2*s-1,2*s+1,4*s*s+3}
        for j in range(len(cc)):
            if j in piv: continue
            free[cc[j]]={cc[j]:one}|{cc[i]:-rf.to_dod().get(k,{}).get(j,zero)
                                    for k,i in enumerate(piv)}
        if len(piv)==len(cc):
            inverses.append(([rr[i] for i in ixrows],cc,minor.inv()))
    print(d,len(rows),n,n-len(free),"max block",rmax,cmax)
    return [decode([free[f].get(j,zero) for j in range(n)],M,T)
            for f in sorted(free)],inverses,sorted(free)

def verify(point=None):
    generic=point is None
    K=sp.QQ.frac_field(s) if generic else sp.QQ
    zero,one=K.zero,K.one
    sigma=K.gens[0] if generic else K.from_sympy(point)

    def convert(a):
        a=sp.sympify(a)
        return K.from_sympy(sp.cancel(a) if generic else a.subs(s,point))

    def todomain(p):
        return {m:c for m,a in p.items() if (c:=convert(a))}

    print("parameter:", "QQ(sigma)" if generic else str(point),flush=True)
    ns,_,free=plan(5,K,convert,generic)
    assert free==[125,128,137,138,146,177]
    plans={}
    for d in (4,3):
        ker,plans[d],_=plan(d,K,convert,generic)
        assert not ker
    pc=list(map(todomain,P))
    delta=list(map(todomain,Delta))
    q0=todomain(q)
    assert [R for B,R in ns]==[
        {},mult(v,x,x),mult(v,v,x),mult(v,x,y),mult(x,add(h1,sq(w))),
        sc(one/(2*sigma),add(mult(v,r),mult(y,q0)))
    ]
    R4=sc(16,mult(x,x,v,v))
    assert pair(norms(pc))==[mult(R4,D) for D in delta]

    def tangent(t):
        return [add(*(sc(c,B[i]) for c,(B,R) in zip(t,ns))) for i in range(6)]
    for t in points(6,2):
        U,V=pair(norms(tangent(t)))
        assert V.get((1,1,5,5),zero)-U.get((1,1,1,1),zero)==-(t[4]**2+t[5]**2)/(16*sigma*sigma)

    def solve(d,forcing):
        M,T,J=mon(d-3),mon(d-2),mon(d)
        rhs=[-f.get(m,zero) for f in forcing for m in J]
        coeff=[zero]*(6*len(M)+len(T))
        for rr,cc,I in plans[d]:
            sol=I.matmul(DomainMatrix([[rhs[i]] for i in rr],(len(rr),1),K))
            for c,val in zip(cc,sol.to_list()):coeff[c]=val[0]
        return decode(coeff,M,T)

    for sample in points(4,4):
        a,b,c,d=map(K,sample)
        B=tangent((a,b,c,d))
        R3=add(*(sc(t,entry[1]) for t,entry in zip((a,b,c,d),ns)))
        C,R2=solve(4,pair(norms(B)))
        E,R1=solve(3,pair(cross(B,C)))
        L=sc(one/8,add(sc(b,x),sc(c,v),sc(d,y)))
        k=a*d/(16*sigma)+b*c/256-b*d/(512*sigma)
        assert R2==add(sq(L),sc(8*k,mult(x,v)))
        assert R1==sc(2*k,L)
        V=pair([add(i,j) for i,j in zip(norms(C),cross(B,E))])
        r0=V[0].get((3,3),zero)
        assert V==[sc(r0,D) for D in delta] and r0==k*k
        assert add(R4,R3,R2,R1,{():r0})==sq(add(sc(4,mult(x,v)),L,{():k}))
        for U,V,R in [(pair(cross(pc,C)),pair(norms(B)),R2),
                       (pair(cross(pc,E)),pair(cross(B,C)),R1)]:
            assert [add(a,b) for a,b in zip(U,V)]==[mult(R,D) for D in delta]
    print("PASS square coefficients R4,R3,R2,R1,R0 at", "QQ(sigma)" if generic else str(point))

if __name__=="__main__":
    for point in (None,sp.Rational(1,2),sp.Rational(-1,2)):
        verify(point)
    print("PASS generic and both exceptional parameters")
