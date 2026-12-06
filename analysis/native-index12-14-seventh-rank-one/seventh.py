import sys
from pathlib import Path

from hashlib import sha256
source_bytes = Path(sys.argv.pop(1)).read_bytes()
assert sha256(source_bytes).hexdigest() == 'ef5cd09985222458e0cb8cb6aa5ddddafd1b5224bfaf475ca5697396773c7ad5'
src = source_bytes.decode('utf-8')
src = src.split("\ndef blocks(", 1)[0]
assert "\ndef build(i):" in src
for old,new in (
    ("+(2,)*5,5)", "+(2,)*5,6)"),
    ("raw(e[:4],e[4:],6)", "raw(e[:4],e[4:],7)"),
    ("tuple(t%p**6 for t in h)", "tuple(t%p**7 for t in h)"),
    ("len(C)==376", "len(C)==820"),
    ("    @lru_cache(None)",
     "        if sum(e[4:])==2:\n"
     "            assert all(t%p**5==0 for t in c[2:])\n"
     "        if sum(e[4:])==3:\n"
     "            assert all(t%p**6==0 for t in c)\n\n"
     "    @lru_cache(None)"),
    ("return tuple(t%p**3 for t in f)", "return tuple(t%p**4 for t in f)"),
):
    assert src.count(old)==1, old
    src=src.replace(old,new)
exec(compile(src,"<pinned previous build>","exec"))

def affine(fun,d):
    b=fun((0,)*d)
    A=list(zip(*[r.add(fun(r.unit(d,j)),b,-1) for j in range(d)]))
    return b,A,r.Frame(A,d)

def ambient(F,y):
    m=p**6
    f=F(y,p*m)
    q=r.divide(f,m)
    cols=[r.divide(tuple((a-b)%(p*m) for a,b in
             zip(F(r.add(y,r.unit(32,j),m),p*m),f)),m) for j in range(32)]
    A=r.Frame(list(zip(*cols)),32)
    h=A.solve(r.negative(q))
    if h is not None:
        assert not any(F(r.add(y,h,m),p*m))
        return True,None
    w=next(w for w in A.left if r.dot(w,q)%p)
    return False,([(j,t) for j,t in enumerate(w) if t],r.dot(w,q)%p)

def classify(a,J,G,raw,F,controls):
    K=J.right
    assert tuple(map(tuple,J.left))==tuple(r.unit(6,j) for j in range(1,6))
    v=J.solve(r.negative(G(a,O)))
    def L(z):
        return r.matvec(J.left,r.divide(G(a,r.shift(v,K,z)),p))
    P,_=r.interpolate(L,4,2)
    assert all(sum(e)<=1 and (not any(e) or not any(c[1:]))
               for e,c in P.items())
    M=r.Frame(r.jacobian(P,(0,)*4,5),4)
    assert M.rank==1
    z0=M.solve(r.negative(L((0,)*4)))
    if z0 is None:
        return None

    def V(w):
        v0=r.shift(v,K,r.shift(z0,M.right,w))
        h=J.solve(r.negative(r.divide(G(a,v0),p)))
        return r.add(v0,h,p)

    def tail6(w):
        return r.divide(G(a,V(w)),p**2)[2:]

    P,_=r.interpolate(tail6,3,2)
    assert all(sum(e)<=1 for e in P)
    T=r.Frame(r.jacobian(P,(0,)*3,4),3)
    w0=T.solve(r.negative(tail6((0,)*3)))
    if w0 is None:
        return 0,0
    N=[r.lin(K,s,5) for s in M.right]
    n7=0
    for idx,t in enumerate(product(range(p),repeat=len(T.right))):
        w=r.shift(w0,T.right,t)
        u=V(w)
        b0=M.solve(r.negative(r.divide(G(a,u),p**2)[1:]))
        u=r.shift(u,K,b0,p)
        def prefix(beta):
            v1=r.shift(u,N,beta,p)
            d0=J.solve(r.negative(r.divide(G(a,v1),p**2)))
            return r.add(v1,d0,p**2)
        def tail7(beta):
            return tuple(t%p for t in r.divide(G(a,prefix(beta)),p**3)[2:])
        f,A,H=affine(tail7,3)
        beta=H.solve(r.negative(f))
        if T.rank==1:
            assert H.rank==1 and not any(t%p for t in A[1])
            assert (beta is not None)==(f[1]==0)
        else:
            assert T.rank==H.rank==2 and beta is None
            assert any(f[j] and not any(t%p for t in A[j]) for j in (2,3))
        if idx==0:
            q=(10,9,8)
            vv=prefix(q)
            assert raw(a,vv,7)[0]==tuple(p**3*t for t in G(a,vv))
            assert tuple(t%p for t in r.add(tail7(q),f,-1))==r.matvec(A,q)
        if beta is not None:
            n7+=p**(15-H.rank)
            if "+" not in controls:
                v1=prefix(beta)
                c=M.solve(r.negative(r.divide(G(a,v1),p**3)[1:]))
                v1=r.shift(v1,K,c,p**2)
                d=J.solve(r.negative(r.divide(G(a,v1),p**3)))
                y=raw(a,r.add(v1,d,p**3),7)[1]
                assert len(F(y,p**7))==33 and not any(F(y,p**7))
                assert ambient(F,tuple(t%p**6 for t in y))[0]
                controls["+"]=(a,w,beta,y)
        if "-" not in controls and any(f):
            y=raw(a,prefix((0,)*3),6)[1]
            assert len(F(y,p**6))==33 and not any(F(y,p**6))
            ok,cert=ambient(F,y)
            assert not ok
            controls["-"]=(a,w,cert,y)
    return p**(15-T.rank),n7

for i in (12,14):
    F,raw,G=build(i)
    prior,new,controls=[],[],{}
    for u in range(p):
        if u==(8 if i==12 else 1):
            continue
        _,_,J=affine(lambda v:G((u,0,0,0),v),5)
        assert J.rank==1
        P,m=r.interpolate(lambda s:r.matvec(J.left,G((u,*s),O)),3,3)
        T=r.constant_translation(P,3,m)
        roots=list(r.axis_roots(P,m,3,T.pivots))
        assert len(roots)==p and len(T.right)==1
        for s in roots:
            for j in range(p):
                a=(u,*r.shift(s,T.right,(j,)))
                ans=classify(a,J,G,raw,F,controls)
                if ans is None:
                    continue
                n6,n7=ans
                x=raw(a,O,2)[1]
                prior.append((x,n6))
                if n6:
                    assert (n7!=0)==(i==12 and u==7 and n6==p**14)
                    new.append((x,n6,n7))
    h6,h7=r.digest(sorted(prior)),r.digest(sorted(new))
    assert (h6,h7)=={
        12:("a05f5c50a564e96a06d1841023932990bb63b2835573d0b24d4c39ce0476487d",
            "28a45a72a110d5a344651ff83e8b1891028068077d69aa6003b3bbbffe3d4807"),
        14:("e8fa28508a7a25bb34cbbb1a0ddc9c8816a97d7bd1e34c193430df688ed2657b",
            "36865966966ba1294482e8d36012c5f3ca65a1287d22627ab513b7e42961e2db"),
    }[i]
    print(i,Counter((n6,n7) for x,n6,n7 in new),h6,h7,controls)
