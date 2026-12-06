from itertools import product, combinations
from collections import Counter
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

def eliminate(Q,d,level):
    mod=p**level
    v=Q[z(d)]
    A=list(zip(*(Q.get(r.unit(d,j),z(len(v))) for j in range(d))))
    i,j=next((i,j) for j in range(d) for i in range(len(v)) if A[i][j]%p)
    S=s.UnitSchur(A,p,mod,[i],[j])
    def root(u):
        a=S.graph(v,u)
        for _ in range(level-1):
            a[j]=(a[j]-S.inv[0][0]*s.peval(Q,a)[i])%mod
        return tuple(a)
    def point(u):
        f=red(s.peval(Q,root(u)),mod)
        assert not f[i]
        return r.divide(tuple(f[k] for k in S.free_rows),p)
    return point,root,i,j

def stage9(G,t):
    Q={a:tuple(p**(sum(a)-1)*x for x in shift_coeff(G,t,a,p**(5-sum(a))))
       for a in r.indices(7,2) if sum(a)}
    Q[z(7)]=r.divide(red(s.peval(G,t),p**5),p)
    f,zroot,i,_=eliminate(Q,7,4)
    B=packet(f,6,3,p**3)
    assert all(not any(red(v,p**(sum(a)-1))) for a,v in B.items() if sum(a)>=2)
    A=[B.get(r.unit(6,j),z(7)) for j in range(6)]
    V=r.Frame(list(zip(*A)),6)
    assert V.rank in (0,1) and V.solve(r.negative(B[z(6)])) is not None
    rows=[j for j in out if j!=out[i]]
    if V.rank:
        h,uroot,jj,_=eliminate(B,6,3)
        H=packet(h,5,3,p**2)
        rows.pop(jj)
    else:
        H={a:r.divide(v,p) for a,v in B.items()}
        uroot=lambda x:x
    assert all(not any(red(v)) for a,v in H.items() if sum(a)==3)
    def restore(y):
        return tuple(r.add(t,zroot(uroot(y)),p))
    return H,rows,V.rank,restore

def eighth_planes(H,rows,rho):
    d=6-rho
    m=len(rows)
    Q={a:red(v) for a,v in H.items() if sum(a)<=2}
    if rho:
        U,rr=quotient(Q,d,m)
        assert len(U.right)==3 and len(rr) in (0,2)
        for b in rr:
            yield tuple(b),tuple(U.right)
    else:
        i15,i27=rows.index(15),rows.index(27)
        nu,L,g,c=quad_head(Q,6,m,i15)
        A=r.Frame([L,g],6)
        assert A.rank==2
        count=0
        for x in range(p):
            a=A.solve((x,(-nu*x*x-c)%p))
            f=lambda w:evalp(Q,r.shift(a,A.right,w),m)
            Q2,_=r.interpolate(f,4,2)
            k,B,h,b=quad_head(Q2,4,m,i27)
            assert r.Frame([B,h],4).rank==1
            pivot=next(i for i,v in enumerate(B) if v)
            j=h[pivot]*pow(B[pivot],-1,p)%p
            W=r.Frame([B],4)
            for u in range(p):
                if (k*u*u+j*u+b)%p:
                    continue
                w0=W.solve((u,))
                Q3,_=r.interpolate(lambda v:f(r.shift(w0,W.right,v)),3,2)
                Z,rr=quotient(Q3,3,m)
                assert len(Z.right)==2 and len(rr)==1
                b0=r.shift(w0,W.right,rr[0])
                D=[r.lin(A.right,r.lin(W.right,l,4),6) for l in Z.right]
                count+=1
                yield tuple(r.shift(a,A.right,b0)),tuple(D)
        assert count==10

def carries(H,base,D):
    low={a:red(v) for a,v in H.items() if sum(a)<=2}
    def at(w):
        t=r.shift(base,D,w)
        return r.divide(red(s.peval(H,t),p**2),p)
    def mat(w):
        t=r.shift(base,D,w)
        return tuple(x%p for col in s.derivative(low,t) for x in col)
    C,_=r.interpolate(at,len(D),3)
    M,_=r.interpolate(mat,len(D),1)
    return C,M

def det(B):
    a,b,c=B
    return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))%p

def rank_three(C,M,rows):
    m=len(rows)
    ids=[rows.index(i) for i in (15,26,27)]
    rest=[i for i in range(m) if i not in ids]
    assert all(not any(v[i] for i in rest) for v in C.values())
    assert all(not any(v[i::m]) for v in M.values() for i in rest)
    assert all(not any(v[i::m]) for a,v in M.items() if sum(a) for i in ids[::2])
    def minors(w):
        flat=evalp(M,w,6*m)
        return tuple(det([[flat[j*m+i] for j in cols] for i in ids])
                     for cols in combinations(range(6),3))
    c=minors(z(2))
    D=[red(r.add(minors(r.unit(2,j)),c,-1)) for j in range(2)]
    J=r.Frame(list(zip(*D)),2)
    assert J.solve(r.negative(c)) is None
    return J.rank,sum(bool(v) and not D[0][j] and not D[1][j] for j,v in enumerate(c))

def witness(X,raw,restore,y,ok):
    fs,x=raw(restore(y))
    assert x[0]==1 and red(x,p*p)==X and not any(F(x,p**8))
    assert (not any(F(x,p**9)))==ok
    J=r.Frame(s.central_jet(F,x,p),32)
    assert J.rank==25
    assert (J.solve(r.negative(r.divide(F(x,p**9),p**8))) is not None)==ok
    return x[25:],r.divide(fs,p**8),r.digest(x)

def run():
    ledger=[]
    for alpha in range(p):
        X=red(r.shift(x1,T.right,r.shift(A,[B,C],(alpha,(8+3*alpha)%p)),p),p*p)
        raw=compiler(F,X,9)
        G=packet(lambda t:r.divide(raw(t)[0],p**4),7,4,p**5)
        assert all(not any(red(v,p**(2*sum(a)-4))) for a,v in G.items() if sum(a)>=3)
        P={a:red(v,p*p) for a,v in G.items() if sum(a)<=2}
        old={a:red(v,p**4) for a,v in G.items() if sum(a)<=3}
        a,W=coarse(P,old)
        oldcounts=Counter()
        newcounts=Counter()
        certs=Counter()
        samples={}
        record=[]
        for ij in product(range(p),repeat=2):
            H,rows,rho,restore=stage9(G,r.shift(a,W,ij))
            planes=list(eighth_planes(H,rows,rho))
            oldcounts[rho,len(planes)]+=1
            info=[]
            for b,D in planes:
                cp,mp=carries(H,b,D)
                m=len(rows)
                k29=rows.index(29)
                assert all(not any(v[k29::m]) for v in mp.values())
                assert all(not v[k29] for h,v in cp.items() if sum(h))
                c29=cp.get(z(len(D)),z(m))[k29]
                if c29:
                    newcounts[rho,False]+=1
                    proof=(29,c29)
                    if alpha==0 and ("dead",rho) not in samples:
                        samples["dead",rho]=witness(X,raw,restore,b,False)
                else:
                    assert rho==0
                    proof=rank_three(cp,mp,rows)
                    certs[proof]+=1
                    newcounts[rho,True]+=1
                    if alpha==0 and "live" not in samples:
                        cols=evalp(mp,z(2),6*m)
                        J=r.Frame(list(zip(*(cols[k:k+m] for k in range(0,6*m,m)))),6)
                        sol=J.solve(r.negative(evalp(cp,z(2),m)))
                        assert J.rank==3 and sol is not None
                        y=r.add(b,sol,p)
                        samples["live"]=witness(X,raw,restore,y,True)
                        bad=r.add(y,r.unit(6,J.pivots[0]),p)
                        samples["matched"]=witness(X,raw,restore,bad,False)
                info.append((b,D,proof))
            record.append((ij,rho,info))
        assert oldcounts=={(1,0):44,(1,2):66,(0,10):11}
        assert newcounts=={(1,False):132,(0,False):88,(0,True):22}
        assert certs=={(1,1):22}
        n9=newcounts[0,True]*p**(2+3+26)
        assert n9==2*p**32
        ledger.append((alpha,X,record))
        print(alpha,n9//p**7,n9,certs,samples,flush=True)
    print("digest",r.digest(ledger))

if __name__ == "__main__":
    run()
