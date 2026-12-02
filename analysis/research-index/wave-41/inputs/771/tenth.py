import sys
from pathlib import Path

from hashlib import sha256
s9_bytes=Path(sys.argv.pop(1)).read_bytes()
assert sha256(s9_bytes).hexdigest()=='0f3f764823a14a95c71b61306c7d6db47a16c8d0bb12748e1ce070865ebdb511'
s9=s9_bytes.decode('utf-8')
boot,poly=s9.split("\nMOD = p**5",1)
for old,new in (
    ("+(2,)*5,8)", "+(2,)*5,9)"),
    ("raw(e[:4],e[4:],9)", "raw(e[:4],e[4:],10)"),
    ("tuple(t%p**9 for t in h)", "tuple(t%p**10 for t in h)"),
    ("len(C)==3190", "len(C)==5830"),
    ("return tuple(t%p**6 for t in f)", "return tuple(t%p**7 for t in f)"),
    ('"t%p**5 for t in f")', '"t%p**6 for t in f")'),
    ('aux.replace("p**7","p**9").replace("p**6","p**8")',
     'aux.replace("p**7","p**10").replace("p**6","p**9").replace("t%p**9 for t in f","t%p**6 for t in f")'),
):
    assert boot.count(old)==1,old
    boot=boot.replace(old,new)
exec(compile(boot,"<frozen bootstrap>","exec"))
exec(compile("MOD=p**6"+poly.split("\ndef taylor(",1)[0],
             "<polynomial arithmetic>","exec"))

def taylor(Q,X):
    C,P={},{}
    fact=(1,1,2,6)
    fall=((1,),(0,1),(0,-1,1),(0,2,-3,1))
    for a in sorted(r.indices(5,3),key=sum):
        y=list(Q(r.add(X,a,p)))
        nodes=list(product(*(range(t+1) for t in a)))
        for b in nodes:
            if b!=a:
                k=prod(comb(t,u) for t,u in zip(a,b))
                y=[v-k*w for v,w in zip(y,C[b])]
        y=C[a]=tuple(v%MOD for v in y)
        assert all(t%p**(5 if sum(a)==3 else sum(a))==0 for t in y)
        inv=pow(prod(fact[t] for t in a),-1,MOD)
        for b in nodes:
            k=inv*prod(fall[t][u] for t,u in zip(a,b))
            if k:
                P[b]=tuple((v+k*w)%MOD for v,w in zip(P.get(b,(0,)*6),y))
    terms=[]
    for a,c in P.items():
        if any(c):
            h=1
            while all(x%(p*h)==0 for x in c):
                h*=p
            terms.append((tuple(j for j,e in enumerate(a) for _ in range(e)),c,h))

    def ev(U,m):
        out=({},)*6
        for e,c,h in terms:
            if h<m:
                q={0:1}
                for j in e:
                    q=mul(q,U[j],m//h)
                out=tuple(add(f,q,t,m) if t%m else f for f,t in zip(out,c))
        return out
    return ev

def restrict(P,w,N):
    U=tuple({(0 if j==0 else 1<<(4*(j-1))):t
             for j,t in enumerate(row) if t} for row in zip(w,*N))
    cache={0:{0:1}}
    for e in set().union(*P):
        if e not in cache:
            q={0:1}
            for j,u in enumerate(U):
                for _ in range((e>>(4*j))&15):
                    q=mul(q,u,MOD)
            cache[e]=q
    out=[]
    for f in P:
        z={}
        for e,c in f.items():
            z=add(z,cache[e],c)
        out.append(z)
    return tuple(out)

def evalvec(P,w):
    return tuple(sum(c[j]*prod(t**e for t,e in zip(w,a))
                     for a,c in unpack(P,len(w)).items())%p**5
                 for j in range(len(P)))

def tenth(Q,X,V,B,D,P9,chi,w,N,raw,F,a,ctl,ev):
    K=B.right
    KT=list(zip(*K))
    A=[row[chi:] for row in r.jacobian(P9,w,len(D.left))]
    H=r.Frame(A,len(D.right))
    U=restrict(V,w,N)
    t=solve(divide(proj(ev(U,p**5),B.left,p**5),p**4),D)
    U=plus(U,proj(t,KT),p**2)
    U=plus(U,solve(divide(ev(U,p**5),p**4),B),p**3)
    C=divide(proj(proj(ev(U,MOD),B.left),D.left),p**5)
    d=len(N)
    P=unpack(proj(C,H.left,p),d)
    deg=max(map(sum,P),default=-1)
    assert deg<=9
    m=len(H.left)

    def gate(q):
        return val(P,q,m)

    def representative(q):
        return r.add(X,evalvec(U,q),p)

    def carry(y):
        return r.matvec(D.left,r.matvec(B.left,r.divide(Q(y),p**5)))

    def shift(q,eta):
        z=r.shift(w,N,q)
        zz=r.add(z,(0,)*chi+eta,p)
        return r.add(representative(q),r.add(evalvec(V,zz),evalvec(V,z),-1),p)

    key=(B.rank,D.rank,H.rank,d)
    if key not in ctl["checked"]:
        q=(10,9,8,7,6,5,4,3,2,1)[:d]
        y=representative(q)
        assert raw(a,y,10)[0]==tuple(p**4*t for t in Q(y))
        assert r.matvec(H.left,carry(y))==gate(q)
        for j in range(H.n):
            e=r.unit(H.n,j)
            tok=r.add(carry(shift(q,e)),carry(y),-1)
            assert tuple(t%p for t in tok)==r.matvec(A,e)
        ctl["checked"].add(key)

    count=0
    for q,N1,*_ in blocks(gate,d,P,m):
        count+=p**len(N1)
        if "+" not in ctl:
            eta=H.solve(r.negative(carry(representative(q))))
            y=shift(q,eta)
            t=D.solve(r.negative(r.matvec(B.left,r.divide(Q(y),p**5))))
            y=r.shift(y,K,t,p**4)
            h=B.solve(r.negative(r.divide(Q(y),p**5)))
            y=raw(a,r.add(y,h,p**5),10)[1]
            assert len(F(y,p**10))==33 and not any(F(y,p**10))
            assert ambient(F,tuple(x%p**9 for x in y))[0] is not None
            ctl["+"]=(a,w,q,y)
    if count<p**d and "-" not in ctl:
        q=next(q for q in r.indices(d,max(0,deg)) if any(gate(q)))
        y=raw(a,representative(q),9)[1]
        assert len(F(y,p**9))==33 and not any(F(y,p**9))
        h,cert=ambient(F,y)
        assert h is None
        ctl["-"]=(a,w,q,cert,y)
    return count*p**(25-3*B.rank-2*D.rank-H.rank)

# Keep the exact ninth-layer sections and append the tenth-layer test
# only on their admitted affine blocks.
n9=s9[s9.index("\ndef nextblock("):s9.index("\n# Reuse the exact eighth-layer partition.")]
n9=n9[:n9.index("    n=0\n    for w,N1,*_ in blocks(gate")]
for old,new in (
    ("raw(a,y,9)[0]","raw(a,y,10)[0]"),
    ("%p**4 for j in range(5)","%p**5 for j in range(5)"),
    ("<=6 for e in P","<=2 for e in P"),
):
    assert n9.count(old)==1,old
    n9=n9.replace(old,new)
n9+="""
    n=0
    for w,N1,*_ in blocks(gate,d,P,m):
        n+=p**len(N1)
        ctl["count"]+=tenth(Q,X,V,B,D,P,chi,w,N1,raw,F,a,ctl,ev)
    return n*p**(20-2*B.rank-D.rank)
"""
exec(compile(n9,"<ninth sections>", "exec"))

z8=s9[s9.index("\nz8="):s9.index("\nfor i,u in",s9.index("\nz8="))]
assert z8.count("raw(a,y,9)[0]")==1
exec(compile(z8.replace("raw(a,y,9)[0]","raw(a,y,10)[0]"),
             "<eighth partition>", "exec"))

for i,u in ((12,8),(14,1)):
    raw,G,F,packet=build(i)
    _,J=basis(lambda v:G((u,0,0,0),v),5)
    assert J.rank==0
    old,new,ctl,check8,check9=[],[],{"checked":set()},set(),set()
    for a in old_parents(G,u,J.left):
        ctl["count"]=0
        Q=evalq(packet(a))
        n8=n9=0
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
                    _,a8,a9=zero8(Q,B,v1,raw,F,a,ctl,H2,units,check8,check9)
                    n8+=a8
                    n9+=a9
        if n8:
            x=raw(a,O,2)[1]
            old.append((x,n8,n9))
            if n9:
                new.append((x,n9,ctl["count"]))
    h9,h10=r.digest(sorted(old)),r.digest(sorted(new))
    assert (h9,h10)=={
      12:("fa6a0eb764d3082c8e00663f9989805bb8a90a591d65a252219b614f112d1c4d",
          "57ab00afe8434e23fc636ae63ee7ce7b78b7d17ea3d16da98b0a58c71b5f5a86"),
      14:("445ccdf303594d252882af1f0ef1e1e834515fc1b7916b80fa4eceb41a2bb313",
          "41caae2fd5ff70b23dda69c0bb245cd69fd190e7f5492c2654cd1a4ceea1b471"),
    }[i]
    assert len(new)==len({x for x,_,_ in new})=={12:22,14:11}[i]
    assert all(n10 for _,_,n10 in new)
    assert ctl["-"][3]=={12:([(14,1)],10),14:([(15,1)],10)}[i]
    print(i,Counter((a,b) for _,a,b in new),sum(b for _,_,b in new),
          h9,h10,{k:ctl[k] for k in "+-"},flush=True)
