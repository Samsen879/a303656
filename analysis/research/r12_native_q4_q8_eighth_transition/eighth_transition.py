from itertools import product
from collections import Counter
from functools import cache
from hashlib import sha256
from pathlib import Path
import json, sys
import replay as r
import sixth121 as s

p=11
z=lambda d:(0,)*d
red=lambda v,m=p:tuple(x%m for x in v)
out=(14,15,26,27,28,29,30,31)
R=[i for i in range(33) if i not in out]
I=list(range(25))
path=Path(sys.argv[1])
for name,h in r.INPUT_HASHES.items():
    assert sha256((path/name).read_bytes()).hexdigest()==h
sys.path.insert(0,str(path))
from ramified import residual,k

assert k==(1740,1722,1688,1362)
def F(x,m):
    rows=[[k[j]]+list(x[8*j:8*j+8]) for j in range(4)]
    return tuple(residual(rows,m,twist=1))+((x[0]-1)%m,)

x0=tuple(x for row in json.loads((path/"final_cpp_canonical.json").read_bytes())[76][0]
         for x in row[1:])
A,B,C=(0,0,1,9,0,3,9),(1,0,0,3,5,4,2),(0,1,3,9,8,7,3)
T,x1=r.initial_chart(F,x0)
assert T.pivots==I

def evalp(poly,t,m):
    return red(s.peval(poly,t)) if poly else z(m)

def compiler(F,X,level=8):
    rows=s.central_jet(F,X,p)
    U=r.Frame([[rows[i][j] for j in I] for i in R],25)
    assert U.rank==25
    @cache
    def raw(t):
        x=list(X)
        x[25:]=red(r.add(X[25:],t,p*p),p**level)
        for k in range(2,level):
            m=p**k
            f=F(x,p*m)
            d=U.solve(r.negative(r.divide(tuple(f[i] for i in R),m)))
            for j,v in zip(I,d):
                x[j]=(x[j]+m*v)%p**level
        f=F(x,p**level)
        assert all(f[i]==0 for i in R)
        return tuple(f[i] for i in out),tuple(x)
    return raw

def project(poly,H):
    return {a:r.matvec(H,v) for a,v in poly.items()}

def quotient(poly,d,m):
    B=r.constant_translation(poly,d,m)
    return B,list(r.axis_roots(poly,m,d,B.pivots))

def orig_packet(raw):
    q=p**4
    values={a:r.divide(raw(a)[0],p**4) for a in r.indices(7,3)}
    poly={}
    for ds,terms in r.newton_plan(7,3):
        c=tuple(sum(w*values[b][i] for b,w in ds)%q for i in range(8))
        top=max((b for b,w in ds),key=sum)
        coeffs=[(z(7),1)]
        for i,n in enumerate(top):
            if n:
                binom=([0,1] if n==1 else [0,-1,1] if n==2 else [0,2,-3,1])
                inv=pow((1,1,2,6)[n],-1,q)
                coeffs=[(a[:i]+(k,)+a[i+1:],v*w*inv%q)
                        for a,v in coeffs for k,w in enumerate(binom) if w]
        for a,b in coeffs:
            poly[a]=red(r.add(poly.get(a,z(8)),c,b),q)
    assert all(red(s.peval(poly,a),q)==v for a,v in values.items())
    assert all(not any(red(v,p*p)) for a,v in poly.items() if sum(a)==3)
    return poly

def first8(P,t0,row,col):
    q=p**3
    g=r.divide(red(s.peval(P,t0),p**4),p)
    A=[red(v,q) for v in zip(*s.derivative(P,t0))]
    S=s.UnitSchur(A,p,q,[row],[col])
    B={a:v for a,v in P.items() if sum(a)==2}
    def f(u):
        a=S.graph(g,u)
        b=s.peval(B,a)
        b1=-S.inv[0][0]*b[row]%p
        cross=tuple(b1*v for v in s.derivative(B,a)[col])
        l=S.project(r.add(g,s.mv(A,a)),q)
        return red(r.add(r.add(r.divide(l,p),S.project(b,p*p)),
                         S.project(cross,p),p),p*p)
    def root(u):
        a=S.graph(g,u)
        for _ in range(2):
            h=r.add(r.add(g,s.mv(A,a)),s.peval(B,a),p)
            a[col]=(a[col]-S.inv[0][0]*h[row])%q
        return a
    return f,root,tuple(S.free_rows)

def quad_head(Q,d,m,idx):
    ed=[r.unit(d,j) for j in range(d)]
    get=lambda a:Q.get(a,z(m))[idx]
    j=next(j for j,e in enumerate(ed) if get(r.add(e,e)))
    e=ed[j]
    nu=get(r.add(e,e))
    lin=tuple(1 if i==j else get(r.add(e,f))*pow(2*nu,-1,p)%p
              for i,f in enumerate(ed))
    grad=tuple(get(v) for v in ed)
    c=get(z(d))
    assert all(evalp(Q,w,m)[idx]==(nu*r.dot(lin,w)**2+r.dot(grad,w)+c)%p
               for w in r.indices(d,2))
    return nu,lin,grad,c

def rank0_blocks(Q,m,ids):
    nu,L,g,c=quad_head(Q,6,m,ids[0])
    A=r.Frame([L,g],6)
    assert A.rank==2
    counts=Counter()
    found=[]
    for x in range(p):
        a=A.solve((x,(-nu*x*x-c)%p))
        f=lambda w:evalp(Q,r.shift(a,A.right,w),m)
        Q2,_=r.interpolate(f,4,2)
        k,B,h,b=quad_head(Q2,4,m,ids[1])
        assert r.Frame([B,h],4).rank==1
        pivot=next(i for i,v in enumerate(B) if v)
        j=h[pivot]*pow(B[pivot],-1,p)%p
        roots=[u for u in range(p) if (k*u*u+j*u+b)%p==0]
        W=r.Frame([B],4)
        for u in roots:
            w0=W.solve((u,))
            ff=lambda v:f(r.shift(w0,W.right,v))
            Q3,_=r.interpolate(ff,3,2)
            Z,Zr=quotient(Q3,3,m)
            counts[len(Z.pivots),len(Zr)]+=1
            if Zr:
                w=r.shift(w0,W.right,Zr[0])
                found.append(r.shift(a,A.right,w))
    assert counts=={(1,1):10}
    return 10*p*p,found

def coarse(P,G):
    Tr,roots=quotient({a:red(v) for a,v in P.items()},7,8)
    D=Tr.right
    assert len(D)==4 and len(roots)==121
    blocks=[]
    for a in roots:
        J=r.Frame(list(zip(*s.derivative(P,a))),7)
        E={b:r.divide(v,p) for b,v in s.restrict(P,a,D).items()}
        K,rr=quotient(project(E,J.left),4,len(J.left))
        if rr:
            blocks.append((a,J,K,rr))
    (a,J,K,rr),=blocks
    assert J.rank==1 and len(K.right)==4 and rr==[z(4)]
    H,N=J.left,J.right
    assert all(not any(red(v)) for b,v in s.restrict(P,a,N).items() if sum(b)==2)
    def data(v):
        t=r.shift(a,D,v)
        u=J.solve(r.negative(r.divide(red(s.peval(P,t),p*p),p)))
        t=r.add(t,u,p)
        c=r.matvec(H,r.divide(red(s.peval(G,t),p**3),p*p))
        A=list(zip(*s.derivative(P,t)))
        M=[r.matvec(H,r.divide(red(s.mv(A,b),p*p),p)) for b in N]
        return c+tuple(x for b in M for x in b)
    M,_=r.interpolate(data,4,4)
    m=len(H)
    c={b:x[:m] for b,x in M.items()}
    cols=[{b:x[(j+1)*m:(j+2)*m] for b,x in M.items()} for j in range(6)]
    S=r.Frame([col for Q in cols for col in Q.values()],m)
    B,keep=quotient(project(c,S.right),4,len(S.right))
    b,=keep
    assert len(B.right)==2
    for w in product(range(p),repeat=2):
        v=red(r.shift(b,B.right,w))
        V=r.Frame(list(zip(*(evalp(C,v,m) for C in cols))),6)
        assert V.solve(r.negative(evalp(c,v,m))) is not None
        yield w,r.shift(a,D,v),J,V.rank

def eighth(G,t0,J,rho,q):
    j,=J.pivots
    i=next(i for i,v in enumerate(s.derivative(G,t0)[j]) if v%p)
    f,lift,rows=first8(G,t0,i,j)
    B=s.poly2(f,6,p*p)
    assert all(not any(red(v)) for a,v in B.items() if sum(a)==2)
    V=r.Frame(list(zip(*(B[r.unit(6,j)] for j in range(6)))),6)
    b=V.solve(r.negative(B[z(6)]))
    assert b is not None and V.rank==rho
    def gate(w):
        u=r.shift(b,V.right,w)
        return r.matvec(V.left,r.divide(red(s.peval(B,u),p*p),p))
    d,m=len(V.right),len(V.left)
    Q,_=r.interpolate(gate,d,2)
    gap=None
    if rho==0:
        ids=[V.left.index(list(r.unit(len(rows),rows.index(i)))) for i in (1,3)]
        n,roots=rank0_blocks(Q,m,ids)
    elif q==4:
        i=V.left.index(list(r.unit(len(rows),rows.index(1))))
        nu,L,g,c=quad_head(Q,d,m,i)
        j=next(j for j,t in enumerate(L) if t)
        off=g[j]*pow(2*nu*L[j],-1,p)%p
        assert nu==5 and g==red(2*nu*off*t for t in L)
        gap=(c-nu*off*off)%p
        zz=[t for t in range(p) if (nu*t*t+gap)%p==0]
        assert zz in ([],[0])
        W=r.Frame([L],d)
        roots=[W.solve((-off%p,))] if zz else []
        if roots:
            for v in r.indices(d-1,2):
                assert not any(gate(r.shift(roots[0],W.right,v)))
        n=len(roots)*p**(d-1)
    else:
        A,roots=quotient(Q,d,m)
        assert len(A.pivots)==2
        n=len(roots)*p**len(A.right)
    w=roots[0] if roots else z(d)
    u=r.shift(b,V.right,w)
    v=V.solve(r.negative(r.divide(red(s.peval(B,u),p*p),p)))
    assert (v is not None)==bool(n)
    return n,gap,lambda:tuple(r.add(t0,lift(u if v is None else r.add(u,v,p)),p))

ledger=[]
for q in (4,8):
    for alpha in range(p):
        beta=(q+3*alpha)%p
        X=red(r.shift(x1,T.right,r.shift(A,[B,C],(alpha,beta)),p),p*p)
        raw=compiler(F,X)
        G=orig_packet(raw)
        P={a:red(v,p*p) for a,v in G.items() if sum(a)<=2}
        stat=Counter()
        checks={}
        gaps={}
        records=[]
        for w,t,J,rho in coarse(P,G):
            n,gap,control=eighth(G,t,J,rho,q)
            stat[rho,n]+=1
            records.append((w,red(t),rho,n,gap))
            if q==4:
                gaps[w]=gap
            key=rho,bool(n)
            if alpha==0 and key not in checks:
                vals,x=raw(control())
                assert red(x,p*p)==X and x[0]==1 and not any(F(x,p**7))
                assert (not any(F(x,p**8)))==bool(n)
                checks[key]=(x[25:],r.divide(vals,p**7),r.digest(x))
        n7=sum(n*p**(26-rho) for (rho,_),n in stat.items())
        assert n7==(p**27 if q==4 else 21*p**26)
        if q==4:
            assert stat=={(1,0):110,(1,p**4):11}
            root,=[j for j in range(p) if gaps[0,j]==0]
            assert all(gaps[i,j]==(j-root)**2%p for i,j in gaps)
        else:
            assert stat=={(1,0):44,(1,2*p**3):66,(0,10*p*p):11}
            root=None
        n8=sum(num*n*p**(26-rho) for (rho,n),num in stat.items())
        assert n8==(p**30 if q==4 else 2*p**30)
        print(q,alpha,root,n8,checks,flush=True)
        ledger.append((q,alpha,X,records))
print("digest",r.digest(ledger))

