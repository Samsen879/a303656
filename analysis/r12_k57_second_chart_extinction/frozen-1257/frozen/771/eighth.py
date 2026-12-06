import sys
from pathlib import Path

from hashlib import sha256
bytes6, bytes7 = (Path(f).read_bytes() for f in sys.argv[1:3])
assert sha256(bytes6).hexdigest() == 'ef5cd09985222458e0cb8cb6aa5ddddafd1b5224bfaf475ca5697396773c7ad5'
assert sha256(bytes7).hexdigest() == '15c8e04193c19d72c3b0b31172ca11439176dbbeee0488c944c89b6f05b0e2c8'
s6,s7 = (b.decode('utf-8') for b in (bytes6,bytes7))
del sys.argv[1:3]
src=s6.split("\ndef ambient(",1)[0]
for old,new in (
    ("+(2,)*5,5)", "+(2,)*5,7)"),
    ("raw(e[:4],e[4:],6)", "raw(e[:4],e[4:],8)"),
    ("tuple(t%p**6 for t in h)", "tuple(t%p**8 for t in h)"),
    ("len(C)==376", "len(C)==1660"),
    ("    @lru_cache(None)",
     "        if sum(e[4:])==2:\n"
     "            assert all(t%p**5==0 for t in c[2:])\n"
     "        if sum(e[4:])==3:\n"
     "            assert all(t%p**6==0 for t in c)\n\n"
     "    @lru_cache(None)"),
    ("return tuple(t%p**3 for t in f)", "return tuple(t%p**5 for t in f)"),
    ("return F,raw,G", "return raw,G,F,packet"),
):
    assert src.count(old)==1,old
    src=src.replace(old,new)
exec(compile(src,"<frozen build>","exec"))
aux=s7[s7.index("\ndef evalq("):s7.index("\ndef seventh(")]
aux=aux.replace("t%p**3 for t in f","t%p**4 for t in f")
aux=aux.replace("p**7","p**8").replace("p**6","p**7")
exec(compile(aux,"<previous evaluation and ambient helpers>","exec"))

def basis(fun,d):
    b=fun((0,)*d)
    A=list(zip(*[r.add(fun(r.unit(d,j)),b,-1) for j in range(d)]))
    return b,r.Frame(A,d)

def old_parents(G,u,W):
    P,m=r.interpolate(lambda s:r.matvec(W,G((u,*s),O)),3,3)
    T=r.constant_translation(P,3,m)
    roots=list(r.axis_roots(P,m,3,T.pivots))
    assert len(roots)==p and len(T.right)==1
    for s in roots:
        for j in range(p):
            yield (u,*r.shift(s,T.right,(j,)))

def zero8(Q,B,v,raw,F,a,ctl,H2,units,checked):
    K=B.right
    d=len(K)
    X=r.add(v,B.solve(r.negative(r.divide(Q(v),p))),p)
    def carry(y):
        return r.matvec(B.left,r.divide(Q(y),p**2))
    b=carry(X)
    E=dict(H2)
    E[(0,)*d]=b
    for j,(k,q) in enumerate(zip(K,units)):
        E[r.unit(d,j)]=tuple(t%p for t in
                             r.add(r.add(carry(r.add(X,k,p)),b,-1),q,-1))
    E={e:c for e,c in E.items() if any(c)}
    n7=n8=0
    for z,N,*_ in blocks(lambda z:val(E,z,len(b)),d,E,len(b)):
        f=len(N)
        n7+=p**(f+15-B.rank)
        D=r.Frame(r.jacobian(E,z,len(b)),d)
        def Y(w):
            y=r.shift(X,K,r.shift(z,N,w),p)
            k=B.solve(r.negative(r.divide(Q(y),p**2)))
            return r.add(y,k,p**2)
        def full(w):
            return r.matvec(B.left,r.divide(Q(Y(w)),p**3))
        def tail(w):
            return r.matvec(D.left,full(w))
        P,m=r.interpolate(tail,f,3)
        assert all(sum(e)<=2 for e in P)
        key=(B.rank,D.rank,f)
        if key not in checked:
            w=(10,9,8,7,6)[:f]
            y=Y(w)
            assert raw(a,y,8)[0]==tuple(p**4*t for t in Q(y))
            assert tail(w)==val(P,w,m)
            A=r.jacobian(E,r.shift(z,N,w),len(b))
            for j,k in enumerate(K):
                g=r.matvec(B.left,r.divide(Q(r.add(y,k,p**2)),p**3))
                assert tuple(t%p for t in r.add(g,full(w),-1))==r.matvec(A,r.unit(d,j))
            checked.add(key)
        c,pos=0,None
        for w,NN,*_ in blocks(tail,f,P,m):
            c+=p**len(NN)
            if pos is None:
                pos=w
        n8+=c*p**(20-2*B.rank-D.rank)
        if c and "+" not in ctl:
            y=r.shift(Y(pos),K,D.solve(r.negative(full(pos))),p**2)
            h=B.solve(r.negative(r.divide(Q(y),p**3)))
            y=raw(a,r.add(y,h,p**3),8)[1]
            assert len(F(y,p**8))==33 and not any(F(y,p**8))
            assert ambient(F,tuple(t%p**7 for t in y))[0] is not None
            ctl["+"]=(a,v,z,pos,y)
        if c<p**f and "-" not in ctl:
            w=next(w for w in product(range(p),repeat=f) if any(tail(w)))
            y=raw(a,Y(w),7)[1]
            assert len(F(y,p**7))==33 and not any(F(y,p**7))
            h,cert=ambient(F,y)
            assert h is None
            ctl["-"]=(a,v,z,w,cert,y)
    return n7,n8

for i,u in ((14,1),(12,8)):
    raw,G,F,packet=build(i)
    _,J=basis(lambda v:G((u,0,0,0),v),5)
    assert J.rank==0
    prior,ledger,ctl,checked=[],[],{},set()
    for a in old_parents(G,u,J.left):
        Q=evalq(packet(a))
        n6=n7=n8=0
        for v,N,P,t,e in blocks(lambda v:tuple(t%p for t in Q(v)),5):
            assert t==2 and e<=1
            B=r.Frame(r.jacobian(P,v,6),5)
            K=B.right
            def carry(w):
                return r.matvec(B.left,r.divide(Q(r.shift(v,N,w)),p))
            A2={e:c for e,c in P.items() if sum(e)==2}
            def hom(z):
                return r.matvec(B.left,val(A2,r.lin(K,z,5),6))
            H2,_=r.interpolate(hom,len(K),2)
            assert all(sum(e)==2 for e in H2)
            units=[hom(r.unit(len(K),j)) for j in range(len(K))]
            for w,NN,*_ in blocks(carry,len(N)):
                n6+=p**(15-B.rank+len(NN))
                for q in product(range(p),repeat=len(NN)):
                    v1=r.shift(v,N,r.shift(w,NN,q))
                    j7,j8=zero8(Q,B,v1,raw,F,a,ctl,H2,units,checked)
                    n7+=j7
                    n8+=j8
        if n6:
            x=raw(a,O,2)[1]
            prior.append((x,n6,n7))
        if n7:
            ledger.append((x,n7,n8))
    h7,h8=r.digest(sorted(prior)),r.digest(sorted(ledger))
    assert (h7,h8)=={
      12:("bbd1ad3e10cf24aa9eed36656b7c27db3fb3aac4d924dd2964bfe26f7d09a1d3",
          "c87d26a12482e57a82d53103ce98fecac8c62b00e1ca8dca974c8341608503d8"),
      14:("6aa1142e0ec956150af078447acdcdf7a067a16eaac89b47c56198ce09a9ff8a",
          "fcf90e99de6bc2e79bee306da6d4aecdf37f30529a4c9ffaca8ebd67d5d95602"),
    }[i]
    assert len(ledger)==len({x for x,_,_ in ledger})=={12:24,14:13}[i]
    assert ctl["-"][4]=={12:([(15,1)],5),14:([(15,1)],6)}[i]
    if i==12:
        assert ctl["+"][:2]==ctl["-"][:2]
    print(i,Counter((a,b) for _,a,b in ledger),h7,h8,ctl,flush=True)

def one8(a,J,G,raw,F,ctl,checked):
    v=J.solve(r.negative(G(a,O)))
    K=J.right
    def L(z):
        return r.matvec(J.left,r.divide(G(a,r.shift(v,K,z)),p))
    P,_=r.interpolate(L,4,2)
    assert all(sum(e)<=1 and (not any(e) or not any(c[1:])) for e,c in P.items())
    M=r.Frame(r.jacobian(P,(0,)*4,5),4)
    assert M.rank==1
    z=M.solve(r.negative(L((0,)*4)))
    if z is None:
        return 0
    def V(w):
        v1=r.shift(v,K,r.shift(z,M.right,w))
        return r.add(v1,J.solve(r.negative(r.divide(G(a,v1),p))),p)
    def tail6(w):
        return r.divide(G(a,V(w)),p**2)[2:]
    P,_=r.interpolate(tail6,3,2)
    assert all(sum(e)<=1 for e in P)
    T=r.Frame(r.jacobian(P,(0,)*3,4),3)
    w0=T.solve(r.negative(tail6((0,)*3)))
    if w0 is None:
        return 0
    N=[r.lin(K,s,5) for s in M.right]
    n7=0
    for u in product(range(p),repeat=len(T.right)):
        w=r.shift(w0,T.right,u)
        X=V(w)
        X=r.shift(X,K,M.solve(r.negative(r.divide(G(a,X),p**2)[1:])),p)
        def d0(beta):
            return J.solve(r.negative(r.divide(G(a,r.shift(X,N,beta,p)),p**2)))
        d=d0((0,)*3)
        U=[tuple(t%p for t in r.add(d0(r.unit(3,j)),d,-1)) for j in range(3)]
        def prefix(beta):
            return r.add(r.shift(X,N,beta,p),r.shift(d,U,beta),p**2)
        def tail7(beta):
            return tuple(t%p for t in r.divide(G(a,prefix(beta)),p**3)[2:])
        b,H=basis(tail7,3)
        b0=H.solve(r.negative(b))
        if b0 is None:
            continue
        assert H.rank==1
        n7+=p**14
        def V7(beta):
            y=prefix(beta)
            q=r.divide(G(a,y),p**3)
            y=r.shift(y,K,M.solve(r.negative((q[1],0,0,0,0))),p**2)
            q=r.divide(G(a,y),p**3)
            return r.add(y,J.solve(r.negative((q[0],0,0,0,0,0))),p**3)
        def tail8(beta):
            return tuple(t%p for t in r.divide(G(a,V7(beta)),p**4)[2:])
        def gate(b):
            return r.matvec(H.left,tail8(r.shift(b0,H.right,b)))
        P,m=r.interpolate(gate,2,2)
        assert len(P)==1 and any(P[(0,0)])
        if not checked:
            beta=r.shift(b0,H.right,(9,10))
            y=V7(r.add(beta,(10,8,9),p))
            assert raw(a,y,8)[0]==tuple(p**3*t for t in G(a,y))
            assert gate((9,10))==val(P,(9,10),m)
            for j in range(3):
                e=r.unit(3,j)
                g=r.add(tail8(r.add(beta,e,p)),tail8(beta),-1)
                h=r.add(tail7(e),tail7((0,)*3),-1)
                assert tuple(t%p for t in g)==tuple(t%p for t in h)
            checked.add(1)
        if not ctl:
            y=raw(a,V7(b0),7)[1]
            assert len(F(y,p**7))==33 and not any(F(y,p**7))
            h,cert=ambient(F,y)
            assert h is None and cert==([(14,1)],3)
            ctl.append((a,w,cert,y))
    return n7

raw,G,F,_=build(12)
_,J=basis(lambda v:G((7,0,0,0),v),5)
assert J.rank==1 and tuple(map(tuple,J.left))==tuple(r.unit(6,j) for j in range(1,6))
ledger,ctl,checked=[],[],set()
for a in old_parents(G,7,J.left):
    n7=one8(a,J,G,raw,F,ctl,checked)
    if n7:
        assert n7==p**16 and a==(7,4+2*a[2],a[2],0)
        ledger.append((raw(a,O,2)[1],n7,0))
assert len(ledger)==11
h=r.digest(sorted(ledger))
assert h=="995f30652335d071f2b6383fc2b8fe692cbfb8c12955fe75df5d6332c7ba2319"
print(12,"rank-one",len(ledger),h,ctl)
