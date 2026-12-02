import sys
from pathlib import Path

from hashlib import sha256
source_bytes=Path(sys.argv.pop(1)).read_bytes()
assert sha256(source_bytes).hexdigest() == '8cd0c64899c9a28ed55f453a20c6032e0c711e8c04858699f119e620dd2ade11'
src=source_bytes.decode('utf-8')
boot, rest = src.split("\ndef zero8(", 1)
for old, new in (
    ("+(2,)*5,7)", "+(2,)*5,8)"),
    ("raw(e[:4],e[4:],8)", "raw(e[:4],e[4:],9)"),
    ("tuple(t%p**8 for t in h)", "tuple(t%p**9 for t in h)"),
    ("len(C)==1660", "len(C)==3190"),
    ("return tuple(t%p**5 for t in f)", "return tuple(t%p**6 for t in f)"),
    ('"t%p**4 for t in f")', '"t%p**5 for t in f")'),
    ('aux.replace("p**7","p**8").replace("p**6","p**7")',
     'aux.replace("p**7","p**9").replace("p**6","p**8")'),
    ('exec(compile(aux,',
     'aux=aux.replace("t*(t-1)*(t-2)//6)",'
     '"t*(t-1)*(t-2)//6,t*(t-1)*(t-2)*(t-3)//24)")\n'
     'exec(compile(aux,'),
):
    assert boot.count(old) == 1, old
    boot = boot.replace(old, new)
exec(compile(boot, "<pinned eighth bootstrap>", "exec"))

MOD = p**5

def add(f,g,k=1,m=MOD):
    out=f.copy()
    for a,c in g.items():
        v=(out.get(a,0)+k*c)%m
        if v:
            out[a]=v
        else:
            out.pop(a,None)
    return out

def mul(f,g,m):
    out={}
    for a,c in f.items():
        for b,d in g.items():
            v=(out.get(a+b,0)+c*d)%m
            if v:
                out[a+b]=v
            else:
                out.pop(a+b,None)
    return out

def rows(P):
    for a in set().union(*P):
        yield a,tuple(f.get(a,0) for f in P)

def divide(P,q):
    assert all(c%q==0 for f in P for c in f.values())
    return tuple({a:c//q for a,c in f.items() if c} for f in P)

def change(P,n,fn):
    out=tuple({} for _ in range(n))
    for a,c in rows(P):
        for f,t in zip(out,fn(c)):
            if t:
                f[a]=t
    return out

def solve(P,A):
    return change(P,A.n,lambda c:A.solve(r.negative(c)))

def proj(P,A,m=MOD):
    return change(P,len(A),lambda c:tuple(r.dot(a,c)%m for a in A))

def plus(P,Q,k):
    return tuple(add(f,g,k) for f,g in zip(P,Q))

def unpack(P,d):
    return {tuple((e>>(4*j))&15 for j in range(d)):c for e,c in rows(P)}

def taylor(Q,X):
    f=Q(X)
    side=[Q(r.add(X,r.unit(5,j),p)) for j in range(5)]
    H=[]
    for j in range(5):
        for k in range(j,5):
            q=Q(r.add(r.add(X,r.unit(5,j),p),r.unit(5,k),p))
            inv=pow(2,-1,MOD) if j==k else 1
            c=tuple((a-b-d+e)*inv%MOD for a,b,d,e in
                    zip(q,side[j],side[k],f))
            assert all(t%p**2==0 for t in c)
            H.append((j,k,c))
    diag={j:c for j,k,c in H if j==k}
    L=[tuple((a-b-c)%MOD for a,b,c in zip(side[j],f,diag[j]))
       for j in range(5)]
    assert all(t%p==0 for c in L for t in c)

    def ev(U,m):
        out=tuple({0:t%m} if t%m else {} for t in f)
        for u,c in zip(U,L):
            out=tuple(add(a,u,b,m) if b%m else a for a,b in zip(out,c))
        for j,k,c in H:
            if any(t%m for t in c):
                u=mul(U[j],U[k],m//p**2)
                out=tuple(add(a,u,b,m) if b%m else a for a,b in zip(out,c))
        return out
    return ev

def nextblock(Q,X,B,D,z,N,raw,F,a,ctl,checked,ev):
    K=B.right
    KT=list(zip(*K))
    chi,eta=len(N),len(D.right)
    d=chi+eta
    Z=tuple({(0 if j==0 else 1<<(4*(j-1))):t
             for j,t in enumerate(row) if t} for row in zip(z,*N))
    V=proj(Z,KT)
    V=plus(V,solve(divide(ev(V,p**3),p**2),B),p)
    t=solve(divide(proj(ev(V,p**4),B.left,p**4),p**3),D)
    for j,w in enumerate(D.right):
        t=tuple(add(x,{1<<(4*(chi+j)):y}) if y else x for x,y in zip(t,w))
    V=plus(V,proj(t,KT),p)
    V=plus(V,solve(divide(ev(V,p**4),p**3),B),p**2)
    F9=divide(proj(proj(ev(V,MOD),B.left),D.left),p**4)
    P,m=unpack(F9,d),len(F9)
    assert all(sum(e)<=6 for e in P)

    def gate(w):
        return val(P,w,m)

    def represent(w):
        U=unpack(V,d)
        y=tuple(sum(c[j]*prod(t**e for t,e in zip(w,k))
                    for k,c in U.items())%p**4 for j in range(5))
        return r.add(X,y,p)

    key=(B.rank,D.rank,chi,eta)
    if key not in checked:
        w=(10,9,8,7,6,5,4,3,2,1)[:d]
        y=represent(w)
        assert raw(a,y,9)[0]==tuple(p**4*t for t in Q(y))
        assert r.matvec(D.left,r.matvec(B.left,r.divide(Q(y),p**4)))==gate(w)
        checked.add(key)

    n=0
    for w,N1,*_ in blocks(gate,d,P,m):
        n+=p**len(N1)
        if "+" not in ctl:
            y=represent(w)
            t=D.solve(r.negative(r.matvec(B.left,r.divide(Q(y),p**4))))
            y=r.shift(y,K,t,p**3)
            h=B.solve(r.negative(r.divide(Q(y),p**4)))
            y=raw(a,r.add(y,h,p**4),9)[1]
            assert len(F(y,p**9))==33 and not any(F(y,p**9))
            assert ambient(F,tuple(x%p**8 for x in y))[0] is not None
            ctl["+"]=(a,z,w,y)
    if n<p**d and "-" not in ctl:
        w=next(w for w in r.indices(d,6) if any(gate(w)))
        y=raw(a,represent(w),8)[1]
        assert len(F(y,p**8))==33 and not any(F(y,p**8))
        h,cert=ambient(F,y)
        assert h is None
        ctl["-"]=(a,z,w,cert,y)
    return n*p**(20-2*B.rank-D.rank)

# Reuse the exact eighth-layer partition. Insert nextblock only at its
# admitted z subblocks, and keep the old eighth count for the SHA check.
z8="\ndef zero8("+rest.split("\nfor i,u in",1)[0]
start=z8.index('        if c and "+" not in ctl:')
z8=z8[:start]+"    return n7,n8,n9\n"
for old,new in (
    ("H2,units,checked):","H2,units,checked,checked9):"),
    ("n7=n8=0","n7=n8=n9=0\n    ev=None"),
    ("raw(a,y,8)[0]","raw(a,y,9)[0]"),
    ("c+=p**len(NN)",
     "c+=p**len(NN)\n"
     "            if ev is None:\n"
     "                ev=taylor(Q,X)\n"
     "            n9+=nextblock(Q,X,B,D,r.shift(z,N,w),"
     "[r.lin(N,t,d) for t in NN],raw,F,a,ctl,checked9,ev)"),
):
    assert z8.count(old)==1,old
    z8=z8.replace(old,new)
exec(compile(z8,"<verified eighth partition with ninth blocks>","exec"))

for i,u in ((12,8),(14,1)):
    raw,G,F,packet=build(i)
    _,J=basis(lambda v:G((u,0,0,0),v),5)
    assert J.rank==0
    old,new,ctl,check8,check9=[],[],{},set(),set()
    for a in old_parents(G,u,J.left):
        Q=evalq(packet(a))
        n7=n8=n9=0
        for v,N,P,t,e in blocks(lambda v:tuple(x%p for x in Q(v)),5):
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
                for q in product(range(p),repeat=len(NN)):
                    v1=r.shift(v,N,r.shift(w,NN,q))
                    a7,a8,a9=zero8(Q,B,v1,raw,F,a,ctl,H2,units,check8,check9)
                    n7+=a7
                    n8+=a8
                    n9+=a9
        if n7:
            x=raw(a,O,2)[1]
            old.append((x,n7,n8))
            if n8:
                new.append((x,n8,n9))
    h8,h9=r.digest(sorted(old)),r.digest(sorted(new))
    assert (h8,h9)=={
      12:("c87d26a12482e57a82d53103ce98fecac8c62b00e1ca8dca974c8341608503d8",
          "fa6a0eb764d3082c8e00663f9989805bb8a90a591d65a252219b614f112d1c4d"),
      14:("fcf90e99de6bc2e79bee306da6d4aecdf37f30529a4c9ffaca8ebd67d5d95602",
          "445ccdf303594d252882af1f0ef1e1e834515fc1b7916b80fa4eceb41a2bb313"),
    }[i]
    assert len(new)==len({x for x,_,_ in new})=={12:22,14:11}[i]
    assert all(n9 for _,_,n9 in new)
    assert ctl["+"][0]==ctl["-"][0]
    assert ctl["-"][3]=={12:([(14,1)],5),14:([(15,1)],6)}[i]
    print(i,Counter((a,b) for _,a,b in new),h8,h9,ctl,flush=True)
