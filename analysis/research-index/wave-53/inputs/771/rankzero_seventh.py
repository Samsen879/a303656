import sys
from pathlib import Path

from hashlib import sha256
source_bytes = Path(sys.argv.pop(1)).read_bytes()
assert sha256(source_bytes).hexdigest() == 'ef5cd09985222458e0cb8cb6aa5ddddafd1b5224bfaf475ca5697396773c7ad5'
src = source_bytes.decode('utf-8').split("\ndef ambient(",1)[0]
for old,new in (
    ("+(2,)*5,5)", "+(2,)*5,6)"),
    ("raw(e[:4],e[4:],6)", "raw(e[:4],e[4:],7)"),
    ("tuple(t%p**6 for t in h)", "tuple(t%p**7 for t in h)"),
    ("len(C)==376", "len(C)==820"),
    ("return tuple(t%p**3 for t in f)", "return tuple(t%p**4 for t in f)"),
    ("return F,raw,G", "return F,raw,G,packet"),
):
    assert src.count(old)==1, old
    src=src.replace(old,new)
exec(compile(src,"<previous pinned build and blocks>","exec"))

def evalq(packet):
    terms=[(tuple((j,a) for j,a in enumerate(e) if a),r.divide(c,p))
           for e,c in packet.items() if any(c)]
    def Q(v):
        X=[(1,t,t*(t-1)//2,t*(t-1)*(t-2)//6) for t in v]
        f=[0]*6
        for e,c in terms:
            b=1
            for j,k in e:
                b*=X[j][k]
            if b:
                for j in range(6):
                    f[j]+=b*c[j]
        return tuple(t%p**3 for t in f)
    return Q

def val(P,x,m):
    return tuple(sum(c[j]*prod(t**e for t,e in zip(x,a))
                     for a,c in P.items())%p for j in range(m))

def ambient(F,y):
    f=F(y,p**7)
    q=r.divide(f,p**6)
    cols=[r.divide(tuple((a-b)%p**7 for a,b in zip(
          F(r.add(y,r.unit(32,j),p**6),p**7),f)),p**6) for j in range(32)]
    A=r.Frame(list(zip(*cols)),32)
    h=A.solve(r.negative(q))
    if h is not None:
        assert not any(F(r.add(y,h,p**6),p**7))
        return h,None
    w=next(w for w in A.left if r.dot(w,q)%p)
    return None,([(j,t) for j,t in enumerate(w) if t],r.dot(w,q)%p)

def seventh(Q,B,v,raw,F,al,ctl,H2,units,checked):
    h0=B.solve(r.negative(r.divide(Q(v),p)))
    X=r.add(v,h0,p)
    K=B.right
    d=len(K)
    def carry(y):
        return r.matvec(B.left,r.divide(Q(y),p**2))
    b=carry(X)
    L=list(zip(*[r.add(r.add(carry(r.add(X,k,p)),b,-1),q,-1)
                 for k,q in zip(K,units)]))
    if B.rank not in checked:
        z=(10,9,8,7,6)[:d]
        y=r.shift(X,K,z,p)
        assert raw(al,y,7)[0]==tuple(p**4*t for t in Q(y))
        expect=r.add(r.add(b,r.matvec(L,z)),val(H2,z,len(b)))
        assert carry(y)==tuple(t%p for t in expect)
        checked.add(B.rank)
    if H2:
        P=dict(H2)
        P[(0,)*d]=b
        P.update((r.unit(d,j),tuple(x%p for x in col))
                 for j,col in enumerate(zip(*L)))
        c,z=0,None
        for w,N,*_ in blocks(lambda z:val(P,z,len(b)),d,P,len(b)):
            c+=p**len(N)
            if z is None:
                z=w
    else:
        A=r.Frame(L,d)
        z=A.solve(r.negative(b))
        c=0 if z is None else p**(d-A.rank)
    if c and "+" not in ctl:
        y=r.shift(X,K,z,p)
        k=B.solve(r.negative(r.divide(Q(y),p**2)))
        y=raw(al,r.add(y,k,p**2),7)[1]
        assert len(F(y,p**7))==33 and not any(F(y,p**7))
        assert ambient(F,tuple(t%p**6 for t in y))[0] is not None
        ctl["+"]=(al,v,z,y)
    if c<p**d and "-" not in ctl:
        w=next(w for w in product(range(p),repeat=d)
               if any(carry(r.shift(X,K,w,p))))
        y=raw(al,r.shift(X,K,w,p),6)[1]
        assert len(F(y,p**6))==33 and not any(F(y,p**6))
        h,cert=ambient(F,y)
        assert h is None
        ctl["-"]=(al,v,w,cert,y)
    return c

for i,u in ((12,8),(14,1)):
    F,raw,G,packet=build(i)
    b=G((u,0,0,0),O)
    assert all(not any(t%p for t in r.add(
        G((u,0,0,0),r.unit(5,j)),b,-1)) for j in range(5))
    P,m=r.interpolate(lambda s:tuple(t%p for t in G((u,*s),O)),3,3)
    T=r.constant_translation(P,3,m)
    old=list(r.axis_roots(P,m,3,T.pivots))
    assert len(old)==p and len(T.right)==1
    prior,ledger,ctl,C,S,checked=[],[],{},Counter(),Counter(),set()
    for s in old:
        for a in range(p):
            al=(u,*r.shift(s,T.right,(a,)))
            Q=evalq(packet(al))
            k5=n6=n7=0
            local=Counter()
            for v,N,P,t,e in blocks(lambda v:tuple(x%p for x in Q(v)),5):
                assert t==2 and e<=1
                B=r.Frame(r.jacobian(P,v,6),5)
                K=B.right
                d=len(N)
                k5+=p**d
                def carry(w):
                    return r.matvec(B.left,r.divide(Q(r.shift(v,N,w)),p))
                A2={e:c for e,c in P.items() if sum(e)==2}
                def hom(z):
                    return r.matvec(B.left,val(A2,r.lin(K,z,5),6))
                H2,_=r.interpolate(hom,len(K),2)
                assert all(sum(e)==2 for e in H2)
                units=[hom(r.unit(len(K),j)) for j in range(len(K))]
                c6=0
                for w,NN,*_ in blocks(carry,d):
                    c6+=p**len(NN)
                    for q in product(range(p),repeat=len(NN)):
                        v1=r.shift(v,N,r.shift(w,NN,q))
                        c7=seventh(Q,B,v1,raw,F,al,ctl,H2,units,checked)
                        S[B.rank,c7]+=1
                        n7+=p**(15-B.rank)*c7
                n6+=p**(15-B.rank)*c6
                local[B.rank,c6]+=1
            if k5:
                x=raw(al,O,2)[1]
                prior.append((x,k5,n6,sorted(
                    (a,b,c) for (a,b),c in local.items())))
                if n6:
                    ledger.append((x,n6,n7))
                    C[n6,n7]+=1
    assert len(ledger)==len({x for x,_,_ in ledger})=={12:44,14:33}[i]
    assert checked=={0,1,2}
    if i==12:
        assert ctl["+"][0]==ctl["-"][0]
    assert ctl["-"][3]=={12:([(14,1)],4),14:([(15,1)],7)}[i]
    h6,h7=r.digest(sorted(prior)),r.digest(sorted(ledger))
    assert (h6,h7)=={
      12:("5aac8f49bd119eca99e4c4424fb874893a63657f955dac0c97e7ac355a4a978b",
          "bbd1ad3e10cf24aa9eed36656b7c27db3fb3aac4d924dd2964bfe26f7d09a1d3"),
      14:("6c91a84421589f42dfc1add88063c8043fca0fad0b7834a29da904b0e3988f76",
          "6aa1142e0ec956150af078447acdcdf7a067a16eaac89b47c56198ce09a9ff8a"),
    }[i]
    print(i,C,S,sum(n for _,_,n in ledger),h6,h7,ctl)
