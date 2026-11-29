from functools import cache
from hashlib import sha256
from math import comb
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

def coarse(P,G):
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
    assert J.rank==1 and len(K.right)==4
    A0=r.shift(a,D.right,b)
    W=[r.lin(D.right,v,7) for v in K.right]
    L=J.right
    assert len(L)==6
    assert all(not any(red(v)) for b,v in s.restrict(P,a,L).items() if sum(b)==2)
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
    assert len(V.right)==2
    return r.shift(A0,W,b),[r.lin(W,v,7) for v in V.right]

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
        for _ in range(4):
            a[j]=(a[j]-S.inv[0][0]*s.peval(Q,a)[i])%mod
        return tuple(a)
    def point(u):
        f=red(s.peval(Q,root(u)),mod)
        assert not f[i]
        return r.divide(tuple(f[k] for k in S.free_rows),p)
    return point,root,i,j

def tenth_frame(G,t):
    Q={a:tuple(p**(sum(a)-1)*x for x in shift_coeff(G,t,a,p**(6-sum(a))))
       for a in r.indices(7,3) if sum(a)}
    Q[z(7)]=r.divide(red(s.peval(G,t),p**6),p)
    f,zroot,i,j=eliminate(Q,7,p**5)
    B=packet(f,6,4,p**4)
    assert all(not any(red(v,p**(sum(a)-1))) for a,v in B.items() if sum(a)>=2)
    hp,uroot,ii,jj=eliminate(B,6,p**4)
    H=packet(hp,5,4,p**3)
    assert all(not any(red(v,p**(sum(a)-2))) for a,v in H.items() if sum(a)>=3)
    rows=[k for k in out if k!=out[i]]
    rows.pop(ii)
    low={a:red(v) for a,v in H.items() if sum(a)<=2}
    m=len(rows)
    n,L,g,c=quad_head(low,5,m,rows.index(15))
    j=next(j for j,v in enumerate(L) if v)
    off=g[j]*pow(2*n*L[j],-1,p)%p
    assert n and (c-n*off*off)%p==0 and g==red(2*n*off*v for v in L)
    D=r.Frame([L],5)
    base=D.solve((-off%p,))
    e=r.unit(5,j)

    def point(w):
        return r.shift(base,D.right,w)
    def hv(w):
        return r.divide(red(s.peval(H,point(w)),p**2),p)
    def mv(w):
        return red(s.derivative(low,point(w))[j])
    C,_=r.interpolate(hv,4,3)
    M,_=r.interpolate(mv,4,1)
    assert all(not any(red(s.peval(H,point(w)))) for w in r.indices(4,2))
    i14,i15=rows.index(14),rows.index(15)
    rem=[i for i in range(m) if i not in (i14,i15)]
    assert all(not any(x for i,x in enumerate(v) if i!=i14) for v in M.values())
    assert all(not any(v[i] for i in rem) for v in C.values())

    def tail0(w):
        f0=red(s.peval(H,point(w)),p**3)
        return r.divide(tuple(f0[i] for i in rem),p*p)
    def tail1(w):
        f1=red(s.derivative(H,point(w))[j],p*p)
        return r.divide(tuple(f1[i] for i in rem),p)
    A0,_=r.interpolate(tail0,4,4)
    A1,_=r.interpolate(tail1,4,2)
    A2=tuple(low.get(r.add(e,e),z(m))[i] for i in rem)
    assert not A0 and not A1 and not any(A2)

    def restore(y):
        return tuple(r.add(t,zroot(uroot(y)),p))
    def ctrl(w,eta):
        y=r.add(point(w),e,p*eta)
        carry=r.divide(red(s.peval(H,y),p**3),p*p)
        f=s.derivative(H,y)
        slopes=[r.divide(red(s.mv(tuple(zip(*f)),d),p*p),p) for d in D.right]
        slopes.append(red(f[j]))
        U=r.Frame(list(zip(*slopes)),5)
        assert U.rank==2
        shift=U.solve(r.negative(carry))
        assert shift is not None
        y=r.shift(y,D.right,shift[:4],p)
        y=r.add(y,e,p*p*shift[4])
        return restore(y),restore(r.add(y,e,p*p))

    return rows,C,M,ctrl

lines=(1,0,6,8,6,0,1,9,2,2,9)
if __name__ == "__main__":
    ledger=[]
    for alpha in range(p):
        X=red(r.shift(x1,T.right,r.shift(A,[B,C],(alpha,(4+3*alpha)%p)),p),p*p)
        raw=compiler(F,X,10)
        G=packet(lambda t:r.divide(raw(t)[0],p**4),7,4,p**6)
        assert all(not any(red(v,p**(2*sum(a)-4))) for a,v in G.items() if sum(a)>=3)
        P={a:red(v,p*p) for a,v in G.items() if sum(a)<=2}
        old={a:red(v,p**4) for a,v in G.items() if sum(a)<=3}
        a,W=coarse(P,old)
        data=[]
        for i in range(p):
            t=r.shift(a,W,(i,lines[alpha]))
            rows,CP,MP,ctrl=tenth_frame(G,t)
            j,k14=rows.index(15),rows.index(14)
            m=len(rows)
            row={b:(v[j],) for b,v in CP.items() if v[j]}
            pair={b:(CP.get(b,z(m))[j],MP.get(b,z(m))[k14])
                  for b in CP.keys()|MP.keys()}
            U=r.constant_translation(pair,4,2)
            roots=list(r.axis_roots(row,1,4,U.pivots))
            assert U.rank==2 and len(roots)==12
            slopes=[evalp(MP,v,m)[k14] for v in roots]
            assert all(slopes)
            assert all(any(v[0]%p for v in s.derivative(row,w)) for w in roots)
            data.append((i,tuple(U.pivots),roots,slopes))
            if alpha==0 and i==0:
                w=roots[0]
                m14=slopes[0]
                eta=-evalp(CP,w,m)[k14]*pow(m14,-1,p)%p
                pos,neg=ctrl(w,eta)
                for v,ok in ((pos,True),(neg,False)):
                    fs,x=raw(v)
                    assert x[0]==1 and red(x,p*p)==X and not any(F(x,p**9))
                    expected=z(8) if ok else r.add(z(8),r.unit(8,0),m14)
                    assert r.divide(fs,p**9)==expected
                    native=r.Frame(s.central_jet(F,x,p),32)
                    assert native.rank==25
                    correction=native.solve(r.negative(r.divide(F(x,p**10),p**9)))
                    assert (correction is not None)==ok
                    print("witness",ok,x[25:],expected,r.digest(x))
        n=sum(len(roots)*p**2 for i,piv,roots,slopes in data)
        assert n==12*p**3
        ledger.append((alpha,X,data))
        print(alpha,n*p**29,n*p**25,n*p**32,flush=True)
    print("digest",r.digest(ledger))

