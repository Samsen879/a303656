from collections import Counter
from itertools import combinations, product
from q8_ninth import (
    A, B, C, F, T, carries, coarse, compiler, det, eighth_planes,
    eliminate, evalp, out, p, packet, quad_head, r, red, s, shift_coeff,
    x1, z,
)

def singular(G,t):
    q=p*p
    A=[red(v,q) for v in zip(*s.derivative(G,t))]
    i,j=next((i,j) for j in range(7) for i in range(8) if A[i][j]%p)
    S=s.UnitSchur(A,p,q,[i],[j])
    g=r.divide(red(s.peval(G,t),p**3),p)
    B={a:v for a,v in G.items() if sum(a)==2}
    def affine(u):
        y=S.graph(g,u)
        c=r.divide(S.project(r.add(g,s.mv(A,y)),q),p)
        return red(r.add(c,S.project(s.peval(B,y),p)))
    return all(not any(affine(u)) for u in r.indices(6,1))

def stage10(G,t):
    Q={a:tuple(p**(sum(a)-1)*x for x in shift_coeff(G,t,a,p**(6-sum(a))))
       for a in r.indices(7,3) if sum(a)}
    Q[z(7)]=r.divide(red(s.peval(G,t),p**6),p)
    f,zroot,i,_=eliminate(Q,7,5)
    B=packet(f,6,4,p**4)
    assert all(not any(red(v,p**max(1,sum(a)-1))) for a,v in B.items())
    H={a:r.divide(v,p) for a,v in B.items()}
    assert all(not any(red(v,p**(sum(a)-2))) for a,v in H.items() if sum(a)>=3)
    rows=[j for j in out if j!=out[i]]
    def restore(y):
        return tuple(r.add(t,zroot(y),p))
    return H,rows,restore

def plus(a,b,k=1):
    out=a.copy()
    for m,c in b.items():
        x=(out.get(m,0)+k*c)%p
        if x:
            out[m]=x
        elif m in out:
            del out[m]
    return out

def times(a,b):
    out={}
    for m,c in a.items():
        for n,d in b.items():
            idx=r.add(m,n)
            out[idx]=(out.get(idx,0)+c*d)%p
    return {m:c for m,c in out.items() if c}

def lift_poly(A,i):
    return {k+(0,)*3:v[i] for k,v in A.items() if v[i]}

def push(H,rows,b,D,C,M):
    m=len(rows)
    ids=[rows.index(i) for i in (15,26,27)]
    rest=[i for i in range(m) if i not in ids]
    assert len(rest)==4
    assert all(not any(v[i] for i in rest) for v in C.values())
    assert all(not any(v[i::m]) for v in M.values() for i in rest)
    assert all(not any(v[i::m]) for a,v in M.items()
               if sum(a) for i in ids[::2])

    def minor(w,cs):
        v=evalp(M,w,6*m)
        return [[v[j*m+i] for j in cs] for i in ids]

    nodes=r.indices(2,1)
    I,=[cs for cs in combinations(range(6),3)
        if (q:=det(minor(z(2),cs))) and all(det(minor(w,cs))==q for w in nodes)]
    J=[j for j in range(6) if j not in I]

    def inverse(w):
        R=r.Frame(minor(w,I),3)
        return tuple(x for i in range(3) for x in R.solve(r.unit(3,i)))

    N,_=r.interpolate(inverse,2,1)
    v=[None]*6
    for h,j in enumerate(J):
        v[j]={r.unit(5,h+2):1}
    rhs=[]
    for i in ids:
        a=plus({},lift_poly(C,i),-1)
        for j in J:
            a=plus(a,times(lift_poly(M,j*m+i),v[j]),-1)
        rhs.append(a)
    for h,j in enumerate(I):
        a={}
        for k in range(3):
            a=plus(a,times(lift_poly(N,3*k+h),rhs[k]))
        v[j]=a

    for i in ids:
        q=lift_poly(C,i)
        for j in range(6):
            q=plus(q,times(lift_poly(M,j*m+i),v[j]))
        assert not q

    def carry(w):
        y=r.shift(b,D,w)
        q=red(s.peval(H,y),p**3)
        return r.divide(tuple(q[i] for i in rest),p*p)

    def slope(w):
        y=r.shift(b,D,w)
        A=s.derivative(H,y)
        return r.divide(red((col[i] for col in A for i in rest),p*p),p)

    A,_=r.interpolate(carry,2,4)
    B,_=r.interpolate(slope,2,2)
    quad=[(tuple(j for j in range(6) for _ in range(a[j])),red(h))
          for a,h in H.items() if sum(a)==2]
    pushed=[]
    for k,i in enumerate(rest):
        f=lift_poly(A,k)
        for j in range(6):
            f=plus(f,times(lift_poly(B,4*j+k),v[j]))
        for (j,l),h in quad:
            if h[i]:
                f=plus(f,times(v[j],v[l]),h[i])
        pushed.append(f)
    Q={a:tuple(f.get(a,0) for f in pushed) for a in sorted(set().union(*pushed))}

    def correction(w,u):
        return tuple(evalp({a:(c,) for a,c in f.items()},(*w,*u),1)[0] for f in v)

    return Q,correction,tuple(rows[i] for i in rest),I

def control(X,raw,H,rows,restore,b,D,M,Q,v0,tail,cols):
    w,u=z(2),z(3)
    y=r.add(r.shift(b,D,w),v0(w,u),p)
    cy=r.divide(red(s.peval(H,y),p**3),p*p)
    inds=[rows.index(i) for i in (15,26,27)]
    m=len(rows)
    m0=evalp(M,w,6*m)
    J=r.Frame([[m0[j*m+i] for j in cols] for i in inds],3)
    h=[0]*6
    for j,v in zip(cols,J.solve(tuple(-cy[i]%p for i in inds))):
        h[j]=v
    fs,x=raw(restore(tuple(r.add(y,h,p*p))))
    assert x[0]==1 and red(x,p*p)==X and not any(F(x,p**9))
    carry=r.divide(fs,p**9)
    assert tuple(carry[out.index(j)] for j in tail)==evalp(Q,(*w,*u),4)
    assert all(not carry[out.index(j)] for j in (14,15,26,27))
    J=r.Frame(s.central_jet(F,x,p),32)
    assert J.rank==25 and J.solve(r.negative(r.divide(F(x,p**10),p**9))) is None
    print("q8 control",x,carry,r.digest(x),flush=True)

def q4_control():
    X=red(r.shift(x1,T.right,r.shift(A,[B,C],(0,4)),p),p*p)
    free=(163817796,4089853,16363,1498598,147616,99,231)
    t=r.divide(r.add(free,X[25:],-1),p*p)
    _,x=compiler(F,X,10)(t)
    assert x[0]==1 and red(x,p*p)==X and not any(F(x,p**10))
    print("q4",x,r.digest(x))

def run():
    ledger=[]
    sample_pending=True
    for alpha in range(p):
        X=red(r.shift(x1,T.right,r.shift(A,[B,C],(alpha,(8+3*alpha)%p)),p),p*p)
        raw=compiler(F,X,10)
        G=packet(lambda t:r.divide(raw(t)[0],p**4),7,4,p**6)
        assert all(not any(red(v,p**(2*sum(a)-4))) for a,v in G.items() if sum(a)>=3)
        P={a:red(v,p*p) for a,v in G.items() if sum(a)<=2}
        old={a:red(v,p**4) for a,v in G.items() if sum(a)<=3}
        a,W=coarse(P,old)
        charts=dead=0
        record=[]
        gaps=Counter()
        for ij in product(range(p),repeat=2):
            t=r.shift(a,W,ij)
            if not singular(G,t):
                continue
            charts+=1
            H,rows,restore=stage10(G,t)
            local=Counter()
            for b,D in eighth_planes(H,rows,0):
                CP,MP=carries(H,b,D)
                m=len(rows)
                j=rows.index(29)
                assert all(not any(v[j::m]) for v in MP.values())
                assert all(not v[j] for a0,v in CP.items() if sum(a0))
                c29=CP.get(z(2),z(m))[j]
                if c29:
                    dead+=1
                    record.append((ij,b,D,c29))
                    continue
                Q,v0,tail,cols=push(H,rows,b,D,CP,MP)
                assert max(map(sum,Q))==3
                assert tuple(i for j,i in enumerate(tail)
                             if any(v[j] for v in Q.values()))==(28,29)
                i29=tail.index(29)
                assert all(not v[i29] for u,v in Q.items() if sum(u[2:]))
                q29={u[:2]:(v[i29],) for u,v in Q.items() if v[i29]}
                assert all(sum(u)<=2 for u in q29)
                nu,L,g,c=quad_head(q29,2,1,0)
                j=next(j for j,x in enumerate(L) if x)
                off=g[j]*pow(2*nu*L[j],-1,p)%p
                assert g==red(2*nu*off*x for x in L) and nu==1
                gap=(c-nu*off*off)%p
                assert all((x*x+gap)%p for x in range(p))
                local[gap]+=1
                record.append((ij,b,D,cols,L,off,gap,sorted(Q.items())))
                if sample_pending:
                    control(X,raw,H,rows,restore,b,D,MP,Q,v0,tail,cols)
                    sample_pending=False
            assert local=={4:1,5:1}
            gaps.update(local)
        assert charts==p and dead==8*p and gaps=={4:p,5:p}
        n9=sum(gaps.values())*p**(2+3+26)
        assert n9==2*p**32
        ledger.append((alpha,X,record))
        print(alpha,n9,0,gaps,flush=True)
    q4_control()
    print("digest",r.digest(ledger))

run()
