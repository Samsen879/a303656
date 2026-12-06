from itertools import product
from functools import cache
from hashlib import sha256
from pathlib import Path
from math import comb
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

def compiler(F,X,level):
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

def packet(fn,d,k,q):
    values={a:fn(a) for a in r.indices(d,k)}
    m=len(values[z(d)])
    poly={}
    for ds,_ in r.newton_plan(d,k):
        c=tuple(sum(w*values[b][i] for b,w in ds)%q for i in range(m))
        top=max((b for b,w in ds),key=sum)
        coeffs=[(z(d),1)]
        for i,n in enumerate(top):
            if n:
                binom=([],[0,1],[0,-1,1],[0,2,-3,1],[0,-6,11,-6,1])[n]
                inv=pow((1,1,2,6,24)[n],-1,q)
                coeffs=[(a[:i]+(j,)+a[i+1:],v*w*inv%q)
                        for a,v in coeffs for j,w in enumerate(binom) if w]
        for a,b in coeffs:
            poly[a]=red(r.add(poly.get(a,z(m)),c,b),q)
    assert all(red(s.peval(poly,a),q)==v for a,v in values.items())
    return poly

def coarse(P,G,q):
    D,roots=quotient({a:red(v) for a,v in P.items()},7,8)
    assert len(D.right)==4 and len(roots)==121
    blocks=[]
    for a in roots:
        J=r.Frame(list(zip(*s.derivative(P,a))),7)
        E={b:r.divide(v,p) for b,v in s.restrict(P,a,D.right).items()}
        K,rr=quotient(project(E,J.left),4,len(J.left))
        if rr:
            blocks.append((a,J,K,rr))
    (a,J,K,rr),=blocks
    b,=rr
    assert (J.rank,len(K.right))==((0,3) if q==7 else (1,4))
    A0=r.shift(a,D.right,b)
    W=[r.lin(D.right,v,7) for v in K.right]
    L=s.plane_basis(roots,D.right,a) if q==7 else J.right
    assert len(L)==6
    assert all(not any(red(v)) for b,v in s.restrict(P,a,L).items() if sum(b)==2)
    e=None
    if q==7:
        e=next(r.unit(7,i) for i in range(7) if r.Frame(L+[r.unit(7,i)],7).rank==7)
        W.append(r.add(z(7),e,p))
    H=J.left
    def data(w):
        t=r.shift(A0,W,w)
        u=J.solve(r.negative(r.divide(red(s.peval(P,t),p*p),p)))
        assert u is not None
        t=r.add(t,u,p)
        c=r.matvec(H,r.divide(red(s.peval(G,t),p**3),p*p))
        A=list(zip(*s.derivative(P,t)))
        M=[r.matvec(H,r.divide(red(s.mv(A,l),p*p),p)) for l in L]
        return c+tuple(v for b in M for v in b)
    poly,_=r.interpolate(data,4,4)
    m=len(H)
    cp={a:v[:m] for a,v in poly.items()}
    cols=[{a:v[m*j:m*(j+1)] for a,v in poly.items()} for j in range(1,7)]
    S=r.Frame([v for col in cols for v in col.values()],m)
    V,rep=quotient(project(cp,S.right),4,len(S.right))
    b,=rep
    assert len(V.right)==(3 if q==7 else 2)
    return r.shift(A0,W,b),[r.lin(W,v,7) for v in V.right],L,e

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

def gates7(G,a,W,L,e):
    def exact(w):
        t=r.shift(a,W,w)
        A=list(zip(*s.derivative(G,t)))
        c=r.divide(red(s.peval(G,t),p**4),p*p)
        g=[r.divide(red(s.mv(A,l),p**3),p) for l in L]+[red(s.mv(A,e),p*p)]
        return c+tuple(v for col in g for v in col)
    P=packet(exact,3,3,p*p)
    B={a:v for a,v in G.items() if sum(a)==2}
    dirs=L+[r.add(z(7),e,p)]
    D={a:v for a,v in s.poly2(
        lambda v:red(s.peval(B,r.shift(z(7),dirs,v)),p*p),7,p*p).items()
       if sum(a)==2}
    assert all(not any(red(v)) for v in D.values())
    @cache
    def quad(kernel):
        return {a:v for a,v in s.restrict(D,z(7),kernel).items() if sum(a)==2}
    for w in product(range(p),repeat=3):
        values=red(s.peval(P,w),p*p)
        c,g=values[:8],[values[i:i+8] for i in range(8,64,8)]
        J=r.Frame(list(zip(*g)),7)
        u0=J.solve(r.negative(c))
        assert J.rank==2 and u0 is not None
        Q=quad(tuple(J.right)).copy()
        Q[z(5)]=red(r.add(r.add(c,r.lin(g,u0,8)),s.peval(D,u0)),p*p)
        d=list(zip(*[r.add(x,y) for x,y in zip(s.derivative(D,u0),g)]))
        for j,v in enumerate(J.right):
            Q[r.unit(5,j)]=red(s.mv(d,v),p*p)
        Q={a:r.matvec(J.left,r.divide(v,p)) for a,v in Q.items()}
        yield w,J,u0,Q

def shift_coeff(G,t,a,m):
    c=[0]*8
    for b,v in G.items():
        if not all(i>=j for i,j in zip(b,a)):
            continue
        mul=1
        for u,i,j in zip(t,b,a):
            mul=mul*comb(i,j)*pow(u,i-j,m)%m
        c=[(x+mul*y)%m for x,y in zip(c,v)]
    return c

def eliminate(Q,d,mod):
    v=Q[z(d)]
    A=list(zip(*(Q.get(r.unit(d,j),z(len(v))) for j in range(d))))
    i,j=next((i,j) for j in range(d) for i in range(len(v)) if A[i][j]%p)
    S=s.UnitSchur(A,p,mod,[i],[j])
    def root(u):
        a=S.graph(v,u)
        for _ in range(3):
            a[j]=(a[j]-S.inv[0][0]*s.peval(Q,a)[i])%mod
        return tuple(a)
    def point(u):
        f=red(s.peval(Q,root(u)),mod)
        assert not f[i]
        return r.divide(tuple(f[k] for k in S.free_rows),p)
    return point,root,i,j

def ninth(G,t):
    q=p**4
    Q={z(7):r.divide(red(s.peval(G,t),p**5),p)}
    Q.update({a:shift_coeff(G,t,a,q) for a in r.indices(7,1) if sum(a)})
    Q.update({a:tuple(p*x for x in shift_coeff(G,t,a,p**3))
              for a in r.indices(7,2) if sum(a)==2})
    f,zroot,i,j=eliminate(Q,7,q)
    B=packet(f,6,3,p**3)
    assert all(not any(red(v,p**2)) for a,v in B.items() if sum(a)==3)
    h,uroot,ii,jj=eliminate(B,6,p**3)
    H=packet(h,5,3,p**2)
    rows=[k for k in out if k!=out[i]]
    rows.pop(ii)
    low={a:red(v) for a,v in H.items() if sum(a)<=2}
    assert all(not any(red(v)) for a,v in H.items() if sum(a)==3)
    nu,L,g,c=quad_head(low,5,len(rows),rows.index(15))
    j=next(j for j,v in enumerate(L) if v)
    off=g[j]*pow(2*nu*L[j],-1,p)%p
    assert nu and (c-nu*off*off)%p==0 and g==red(2*nu*off*v for v in L)
    A=r.Frame([L],5)
    base=A.solve((-off%p,))
    def hv(w):
        t=r.shift(base,A.right,w)
        return r.divide(red(s.peval(H,t),p**2),p)
    def mv(w):
        t=r.shift(base,A.right,w)
        return red(s.derivative(low,t)[j])
    C,_=r.interpolate(hv,4,3)
    M,_=r.interpolate(mv,4,1)
    assert all(not any(red(s.peval(H,r.shift(base,A.right,w)))) for w in r.indices(4,2))
    def restore(w,d):
        y=r.add(r.shift(base,A.right,w),r.unit(5,j),p*d)
        return tuple(r.add(t,zroot(uroot(y)),p))
    return C,M,rows,restore

sq=((9,3),(3,9),(5,3),(3,9),(9,3),(4,1),(5,4),(1,9),(1,9),(5,4),(4,1))
lines=(1,0,6,8,6,0,1,9,2,2,9)

def run():
    ledger=[]
    for q in (7,4):
        for alpha in range(p):
            level=8 if q==7 else 9
            X=red(r.shift(x1,T.right,r.shift(A,[B,C],(alpha,(q+3*alpha)%p)),p),p*p)
            raw=compiler(F,X,level)
            G=packet(lambda t:r.divide(raw(t)[0],p**4),7,level-5,p**(level-4))
            assert all(not any(red(v,p**(2*sum(a)-4)))
                       for a,v in G.items() if sum(a)>=3)
            P={a:red(v,p*p) for a,v in G.items() if sum(a)<=2}
            old={a:red(v,p**4) for a,v in G.items() if sum(a)<=3}
            a,W,L,e=coarse(P,old,q)
            n=0
            if q==7:
                for w,J,u0,Q in gates7(G,a,W,L,e):
                    i=J.left.index(list(r.unit(8,1)))
                    nu,l,g,c=quad_head(Q,5,6,i)
                    j=next(j for j,v in enumerate(l) if v)
                    b=g[j]*pow(2*nu*l[j],-1,p)%p
                    gap=(c-nu*b*b)%p
                    assert g==red(2*nu*b*v for v in l)
                    assert (nu,gap)==sq[alpha] and all((nu*v*v+gap)%p for v in range(p))
                    n+=1
                    if alpha==0 and w==z(3):
                        dirs=[r.add(z(7),l,p) for l in L]+[r.add(z(7),e,p*p)]
                        fs,x=raw(tuple(r.shift(r.shift(a,W,w),dirs,u0)))
                        assert x[0]==1 and red(x,p*p)==X and not any(F(x,p**7))
                        assert any(fs)
                        print("q7 witness",x[25:],r.divide(fs,p**7),r.digest(x))
                assert n==p**3
                record=(q,alpha,X,n,sq[alpha],p**28,0)
            else:
                for i in range(p):
                    t=r.shift(a,W,(i,lines[alpha]))
                    CP,MP,rows,restore=ninth(G,t)
                    j,k=rows.index(15),rows.index(14)
                    assert all(not any(x for h,x in enumerate(v) if h!=k)
                               for v in MP.values())
                    assert all(not any(x for h,x in enumerate(v) if h not in (j,k))
                               for v in CP.values())
                    m=len(rows)
                    row={b:(v[j],) for b,v in CP.items()}
                    pair={b:(CP.get(b,z(m))[j],MP.get(b,z(m))[k])
                          for b in CP.keys()|MP.keys()}
                    U=r.constant_translation(pair,4,2)
                    roots=list(r.axis_roots(row,1,4,U.pivots))
                    assert U.rank==2 and len(roots)==12
                    assert all(evalp(MP,v,m)[k] for v in roots)
                    n+=len(roots)*p**len(U.right)
                    if alpha==0 and i==0:
                        good=roots[0]
                        bad=next(v for v in r.indices(4,2) if evalp(CP,v,m)[j])
                        d=-evalp(CP,good,m)[k]*pow(evalp(MP,good,m)[k],-1,p)%p
                        for w,d,lifts in ((good,d,True),(bad,0,False)):
                            fs,x=raw(restore(w,d))
                            assert x[0]==1 and red(x,p*p)==X and not any(F(x,p**8))
                            assert (not any(F(x,p**9)))==lifts
                            print("q4 witness",lifts,x[25:],r.divide(fs,p**8),r.digest(x))
                assert n==12*p**3
                record=(q,alpha,X,n,p**30,n*p**29)
            print(record,flush=True)
            ledger.append(record)
    print("digest",r.digest(ledger))

run()

