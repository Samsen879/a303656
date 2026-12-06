from q4_tenth import (
    A,B,C,F,T,coarse,compiler,evalp,out,p,quad_head,r,red,s,shift_coeff,x1,z,
)

def packet5(fn,d,q):
    values={a:fn(a) for a in r.indices(d,5)}
    m=len(values[z(d)])
    poly={}
    nums=([],[0,1],[0,-1,1],[0,2,-3,1],[0,-6,11,-6,1],[0,24,-50,35,-10,1])
    for ds,_ in r.newton_plan(d,5):
        c=tuple(sum(w*values[b][i] for b,w in ds)%q for i in range(m))
        top=max((b for b,w in ds),key=sum)
        coeffs=[(z(d),1)]
        for i,n in enumerate(top):
            if n:
                inv=pow((1,1,2,6,24,120)[n],-1,q)
                coeffs=[(a[:i]+(k,)+a[i+1:],v*w*inv%q)
                        for a,v in coeffs for k,w in enumerate(nums[n]) if w]
        for a,b in coeffs:
            poly[a]=red(r.add(poly.get(a,z(m)),c,b),q)
    assert all(red(s.peval(poly,a),q)==v for a,v in values.items())
    return {a:v for a,v in poly.items() if any(v) or a==z(d)}

def pivot(Q,d,mod):
    v=Q[z(d)]
    A=list(zip(*(Q.get(r.unit(d,j),z(len(v))) for j in range(d))))
    i,j=next((i,j) for j in range(d) for i in range(len(v)) if A[i][j]%p)
    S=s.UnitSchur(A,p,mod,[i],[j])
    terms=[(tuple((k,e) for k,e in enumerate(a) if e),v[i])
           for a,v in Q.items() if v[i]]
    def root(u):
        a=S.graph(v,u)
        for _ in range(5):
            total=0
            for powers,c in terms:
                for k,e in powers:
                    c*=a[k]**e
                total+=c
            if total%mod==0:
                break
            a[j]=(a[j]-S.inv[0][0]*total)%mod
        return tuple(a)
    def point(u):
        f=red(s.peval(Q,root(u)),mod)
        assert not f[i]
        return r.divide(tuple(f[k] for k in S.free_rows),p)
    return point,root,i

def stage11(G,t):
    Q={a:tuple(p**(sum(a)-1)*x for x in shift_coeff(G,t,a,p**(7-sum(a))))
       for a in r.indices(7,3) if sum(a)}
    Q[z(7)]=r.divide(red(s.peval(G,t),p**7),p)
    f,zroot,i=pivot(Q,7,p**6)
    B=packet5(f,6,p**5)
    assert all(not any(red(v,p**(sum(a)-1))) for a,v in B.items() if sum(a)>=2)
    h,uroot,j=pivot(B,6,p**5)
    H=packet5(h,5,p**4)
    assert all(not any(red(v,p**(sum(a)-2))) for a,v in H.items() if sum(a)>=3)
    rows=[k for k in out if k!=out[i]]
    rows.pop(j)
    return H,rows,lambda y:tuple(r.add(t,zroot(uroot(y)),p))

def gate(H,rows):
    low={a:red(v) for a,v in H.items() if sum(a)<=2}
    m=len(rows)
    i14,i15=rows.index(14),rows.index(15)
    nu,L,g,c=quad_head(low,5,m,i15)
    j=next(j for j,v in enumerate(L) if v)
    off=g[j]*pow(2*nu*L[j],-1,p)%p
    assert (c-nu*off*off)%p==0 and g==red(2*nu*off*v for v in L)
    D=r.Frame([L],5)
    base=D.solve((-off%p,))
    e=r.unit(5,j)
    def Y(w):
        return r.shift(base,D.right,w)
    assert all(not any(red(s.peval(H,Y(w)))) for w in r.indices(4,2))
    C,_=r.interpolate(lambda w:r.divide(red(s.peval(H,Y(w)),p**2),p),4,3)
    M,_=r.interpolate(lambda w:red(s.derivative(low,Y(w))[j]),4,1)
    rem=[i for i in range(m) if i not in (i14,i15)]
    assert tuple(rows[i] for i in rem)==(28,29,30,31)
    assert all(not any(x for i,x in enumerate(v) if i!=i14) for v in M.values())
    assert all(not any(v[i] for i in rem) for v in C.values())

    def tail(w):
        y=r.add(Y(w[:4]),e,p*w[4])
        f=red(s.peval(H,y),p**4)
        return r.divide(tuple(f[i] for i in rem),p**3)
    TP,_=r.interpolate(tail,5,5)
    assert all(not a[4] and sum(a)<=3 and not any(v[1:]) for a,v in TP.items())

    def control(w,eta):
        y=r.add(Y(w),e,p*eta)
        f=s.derivative(H,y)
        slopes=[r.divide(red(s.mv(tuple(zip(*f)),d),p*p),p) for d in D.right]
        slopes.append(red(f[j]))
        U=r.Frame(list(zip(*slopes)),5)
        assert U.rank==2
        h=U.solve(r.negative(r.divide(red(s.peval(H,y),p**3),p*p)))
        assert h is not None
        y=r.add(r.shift(y,D.right,h[:4],p),e,p*p*h[4])
        cy=r.divide(red(s.peval(H,y),p**4),p**3)
        V=r.Frame([[col[i] for col in slopes] for i in (i14,i15)],5)
        hh=V.solve(tuple(-cy[i]%p for i in (i14,i15)))
        assert V.rank==2 and hh is not None
        return r.add(r.shift(y,D.right,hh[:4],p*p),e,p**3*hh[4])

    return C,M,lambda w:evalp(TP,(*w,0),4)[0],control,Y,e

def literal_graph(raw,t0):
    def evalz(v):
        return raw(tuple(r.add(t0,v,p)))[0]
    def block(evalf,d,k):
        b=evalf(z(d))
        return [r.divide(red(r.add(evalf(r.unit(d,j)),b,-1),p**(k+1)),p**k)
                for j in range(d)]
    def pick(A):
        return next((i,j,A[j][i]) for j in range(len(A)) for i in range(len(A[0]))
                    if A[j][i])
    def digits(evalf,free,i,j,a,k):
        x=list(free)
        x.insert(j,0)
        ai=pow(a,-1,p)
        for e in range(k,11):
            q=red(evalf(tuple(x)),p**(e+1))[i]
            assert q%p**e==0
            x[j]+=p**(e-k)*(-(q//p**e)*ai%p)
        assert not evalf(tuple(x))[i]
        return tuple(x)

    i,j,u=pick(block(evalz,7,5))
    def solve1(a):
        return digits(evalz,a,i,j,u,5)
    def evalu(a):
        return tuple(v for k,v in enumerate(evalz(solve1(a))) if k!=i)
    l,m,v=pick(block(evalu,6,6))
    assert (out[i],j,[k for k in out if k!=out[i]][l],m)==(26,0,27,0)
    def solve2(y):
        t=r.add(t0,solve1(digits(evalu,y,l,m,v,6)),p)
        return raw(tuple(t))
    return solve2

lines=(1,0,6,8,6,0,1,9,2,2,9)
ledger=[]
for alpha in range(p):
    X=red(r.shift(x1,T.right,r.shift(A,[B,C],(alpha,(4+3*alpha)%p)),p),p*p)
    raw=compiler(F,X,11)
    G=packet5(lambda t:r.divide(raw(t)[0],p**4),7,p**7)
    assert all(not any(red(v,p**(2*sum(a)-4))) for a,v in G.items() if sum(a)>=3)
    P={a:red(v,p*p) for a,v in G.items() if sum(a)<=2}
    old={a:red(v,p**4) for a,v in G.items() if sum(a)<=3}
    a,W=coarse(P,old)
    record=[]
    for i in range(p):
        t=r.shift(a,W,(i,lines[alpha]))
        H,rows,restore=stage11(G,t)
        CP,MP,carry,control,Y,e=gate(H,rows)
        m=len(rows)
        j,k=rows.index(15),rows.index(14)
        row={b:(v[j],) for b,v in CP.items() if v[j]}
        pair={b:(CP.get(b,z(m))[j],MP.get(b,z(m))[k]) for b in CP.keys()|MP.keys()}
        U=r.constant_translation(pair,4,2)
        roots=list(r.axis_roots(row,1,4,U.pivots))
        assert U.rank==2 and len(roots)==12
        residues=[]
        for b in roots:
            assert evalp(MP,b,m)[k] and any(v[0]%p for v in s.derivative(row,b))
            c=carry(b)
            assert c and all(carry(r.shift(b,U.right,w))==c for w in r.indices(2,3))
            residues.append(c)
        if alpha==0 and i==0:
            b=roots[0]
            eta=-evalp(CP,b,m)[k]*pow(evalp(MP,b,m)[k],-1,p)%p
            fs,x=raw(restore(control(b,eta)))
            assert x[0]==1 and red(x,p*p)==X and not any(F(x,p**10))
            assert r.divide(fs,p**10)==(0,0,0,0,4,0,0,0)
            J=r.Frame(s.central_jet(F,x,p),32)
            assert J.rank==25
            assert J.solve(r.negative(r.divide(F(x,p**11),p**10))) is None
            print("original control",x,r.digest(x))

            direct=literal_graph(raw,t)
            samples=[]
            for w in r.indices(3,5):
                y=r.add(Y(r.shift(b,U.right,w[:2])),e,p*w[2])
                f,_=direct(y)
                c=r.divide((f[out.index(28)],),p**10)
                assert c==(4,)
                samples.append((w,c))
            print("independent nodes",len(samples),r.digest(samples))
        record.append((i,t,tuple(U.pivots),roots,residues))
    n10=sum(len(row[-1]) for row in record)*p**34
    assert n10==12*p**35
    ledger.append((alpha,X,record))
    print(alpha,n10,0,flush=True)
print("digest",r.digest(ledger))
