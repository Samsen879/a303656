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
expected6={0:2*p**23,2:2*p**23,4:p**24,6:p**23,7:p**24,8:p**24,9:p**23}
expected7={0:0,2:0,4:p**27,6:0,7:p**28,8:21*p**26,9:0}

def evalp(poly,t,m):
    return red(s.peval(poly,t)) if poly else z(m)

def compiler(F,X):
    rows=s.central_jet(F,X,p)
    U=r.Frame([[rows[i][j] for j in I] for i in R],25)
    assert U.rank==25
    @cache
    def raw(t):
        x=list(X)
        x[25:]=red(r.add(X[25:],t,p*p),p**7)
        for k in range(2,7):
            m=p**k
            f=F(x,p*m)
            d=U.solve(r.negative(r.divide(tuple(f[i] for i in R),m)))
            for j,v in zip(I,d):
                x[j]=(x[j]+m*v)%p**7
        f=F(x,p**7)
        assert all(f[i]==0 for i in R)
        return tuple(f[i] for i in out),tuple(x)
    return raw

def project(poly,H):
    return {a:r.matvec(H,v) for a,v in poly.items()}

def quotient(poly,d,m):
    B=r.constant_translation(poly,d,m)
    return B,list(r.axis_roots(poly,m,d,B.pivots))

def section(F,X,q,alpha):
    raw=compiler(F,X)
    P=s.poly2(lambda t:r.divide(red(raw(tuple(t))[0],p**6),p**4),7,p*p)
    Tr,roots=quotient({a:red(v) for a,v in P.items()},7,8)
    D=Tr.right
    assert len(D)==4 and len(roots)==121
    c,=[a for a in roots if all(not any(red(v)) for v in s.derivative(P,a))]
    L=s.plane_basis(roots,D,c)
    e=next(r.unit(7,i) for i in range(7) if r.Frame(L+[r.unit(7,i)],7).rank==7)
    Q={a:r.divide(v,p) for a,v in s.restrict(P,z(7),D).items() if sum(a)==2}
    n6,n7=0,0
    record=[]
    for a in roots:
        J=r.Frame(list(zip(*s.derivative(P,a))),7)
        H=J.left
        E={b:r.divide(v,p) for b,v in s.restrict(P,a,D,False).items()}
        E.update(Q)
        K,rr=quotient(project(E,H),4,len(H))
        if not rr:
            continue
        N=J.right if J.rank else L
        assert len(N)==6 and r.Frame(N+L,7).rank==6
        assert all(not any(red(v)) for b,v in s.restrict(P,a,N).items() if sum(b)==2)
        W=[r.lin(D,w,7) for w in K.right]
        dim=len(W)+(not J.rank)
        for b in rr:
            n6+=p**(21-J.rank+len(W))
            a0=r.shift(a,D,b)
            def center(y):
                t=r.shift(a0,W,y[:len(W)])
                v=J.solve(r.negative(r.divide(red(s.peval(P,t),p*p),p)))
                assert v is not None
                t=r.add(t,v,p)
                return t if J.rank else r.add(t,e,p*y[-1])
            def carry(y):
                f,_=raw(tuple(center(y)))
                return r.matvec(H,r.divide(f,p**6))
            def slope(y):
                M=list(zip(*s.derivative(P,center(y))))
                cols=[r.matvec(H,r.divide(red(s.mv(M,w),p*p),p)) for w in N]
                return tuple(v for col in cols for v in col)
            cp,_=r.interpolate(carry,dim,4)
            mp,_=r.interpolate(slope,dim,2)
            m=len(H)
            Mp=[{a:v[j*m:(j+1)*m] for a,v in mp.items()} for j in range(6)]
            S=r.Frame([v for poly in Mp for v in poly.values()],m)
            projection=project(cp,S.right)
            V,keep=quotient(projection,dim,len(S.right))
            mixed=[r.matvec(zip(*H),v) for v in S.right]
            constant=[tuple((out[i],v) for i,v in enumerate(ell) if v)
                      for j,ell in enumerate(mixed)
                      if projection.get(z(dim),z(len(mixed)))[j]
                      and all(not v[j] for a,v in projection.items() if sum(a))]
            if q in (0,2,6,9):
                assert ((29,1),) in constant and not keep
            if q in (4,7,8):
                ids=[ell for j,ell in enumerate(mixed)
                     if any(v[j] for v in projection.values())]
                rows=(15,27) if q==8 else (15,)
                assert ids==[r.unit(8,out.index(i)) for i in rows]
                assert len(keep)==1
            if q==8:
                vv,=keep
                def restricted(w):
                    y=r.shift(vv,V.right,w)
                    return tuple(x for pol in Mp for x in evalp(pol,y,m))
                Z,_=r.interpolate(restricted,2,2)
                assert max(map(sum,Z))==1
                const0=Z.get(z(2),z(m*6))
                cols=[Z.get(r.unit(2,i),z(m*6)) for i in range(2)]
                mat=r.Frame(list(zip(*cols)),2)
                assert mat.rank==1 and mat.solve(r.negative(const0)) is not None
            ranks=Counter()
            for v in keep:
                for w in product(range(p),repeat=len(V.right)):
                    y=red(r.shift(v,V.right,w))
                    U=r.Frame(list(zip(*(evalp(poly,y,m) for poly in Mp))),6)
                    u=U.solve(r.negative(evalp(cp,y,m)))
                    ranks[U.rank,u is not None]+=1
                    if u is None:
                        continue
                    n7+=p**(27-J.rank-U.rank)
                    if (q,alpha)==(8,0) and (U.rank,True) not in controls:
                        t=r.shift(center(y),N,u,p)
                        f,_=raw(tuple(t))
                        h=J.solve(r.negative(r.divide(f,p**6)))
                        assert h is not None
                        f,x=raw(tuple(r.add(t,h,p*p)))
                        assert x[0]==1 and red(x,p*p)==X and not any(F(x,p**7))
                        controls[U.rank,True]=x
            if (q,alpha)==(6,0):
                f,x=raw(tuple(center(z(dim))))
                assert x[0]==1 and not any(F(x,p**6)) and any(f)
                print("negative",x[25:],r.divide(f,p**6),r.digest(x))
            if q in (4,7,8):
                assert ranks=={4:{(1,True):121},7:{(2,True):1331},
                               8:{(0,True):11,(1,True):110}}[q]
            record.append((J.rank,dim,len(V.pivots),keep,sorted(ranks.items()),constant))
    assert n6==expected6[q] and n7==expected7[q]
    return record

controls={}
ledger=[]
for q in expected6:
    for alpha in range(p):
        beta=(q+3*alpha)%p
        X=red(r.shift(x1,T.right,r.shift(A,[B,C],(alpha,beta)),p),p*p)
        rec=section(F,X,q,alpha)
        ledger.append((q,alpha,X,rec))
        if alpha==0:
            print(q,expected6[q],expected7[q],rec,flush=True)
for tag,x in controls.items():
    print("positive",tag,x[25:],r.digest(x))
print("digest",r.digest(ledger))

