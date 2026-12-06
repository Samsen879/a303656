import sys
from pathlib import Path

from hashlib import sha256
b10=Path(sys.argv.pop(1)).read_bytes()
assert sha256(b10).hexdigest()=='374a3416ba650455447c153818b633e7a6f0ef0b4db80b23ddd2862d19b22061'
s10=b10.decode('utf-8').replace('.replace("t%p**9 for t in f","t%p**6 for t in f")','')
pre=s10.split("\ndef tenth(",1)[0]
for old,new in (
    ("+(2,)*5,9)", "+(2,)*5,10)"),
    ("raw(e[:4],e[4:],10)", "raw(e[:4],e[4:],11)"),
    ("tuple(t%p**10 for t in h)", "tuple(t%p**11 for t in h)"),
    ("len(C)==5830", "len(C)==10252"),
    ("return tuple(t%p**7 for t in f)", "return tuple(t%p**8 for t in f)"),
    ('"t%p**6 for t in f")', '"t%p**7 for t in f")'),
    ('aux.replace("p**7","p**10").replace("p**6","p**9")',
     'aux.replace("p**7","p**11").replace("p**6","p**10").replace("t%p**11 for t in f","t%p**7 for t in f")'),
):
    assert pre.count(old)==1,old
    pre=pre.replace(old,new)
a="t*(t-1)*(t-2)*(t-3)//24)"
b="t*(t-1)*(t-2)*(t-3)//24,t*(t-1)*(t-2)*(t-3)*(t-4)//120)"
pre=pre.replace('exec(compile(boot,',
    f'assert boot.count({a!r})==1\nboot=boot.replace({a!r},{b!r})\n'
    'exec(compile(boot,',1)
pre=pre.replace("4*(j-1)","6*(j-1)").replace("(4*j)","(6*j)").replace("&15","&63")
pre=pre.replace('exec(compile("MOD=p**6"+poly.split',
    'poly=poly.replace("(4*j)","(6*j)").replace("&15","&63")\n'
    'exec(compile("MOD=p**7"+poly.split',1)
pre=pre.replace("items())%p**5","items())%p**6")
exec(compile(pre,"<frozen tenth bootstrap and cubic packet>","exec"))

def coords(w,N):
    return tuple({(0 if j==0 else 1<<(6*(j-1))):t
                  for j,t in enumerate(row) if t} for row in zip(w,*N))

def substitute(P,U):
    cache={0:{0:1}}
    for e in set().union(*P):
        if e not in cache:
            q={0:1}
            for j,u in enumerate(U):
                for _ in range((e>>(6*j))&63):
                    q=mul(q,u,MOD)
            cache[e]=q
    out=[]
    for f in P:
        g={}
        for e,c in f.items():
            g=add(g,cache[e],c)
        out.append(g)
    return tuple(out)

def eleventh(Q,X,V,B,D,H,A10,U,w,N,chi,q0,N1,raw,F,a,ctl,ev):
    K=B.right
    KT=list(zip(*K))
    f=len(N1)
    d=f+len(H.right)
    A=restrict(U,q0,N1)
    def projection(P,m):
        return proj(proj(P,B.left,m),D.left,m)
    eta=solve(divide(projection(ev(A,p**6),p**6),p**5),H)
    for j,k in enumerate(H.right):
        eta=tuple(add(x,{1<<(6*(f+j)):y}) if y else x
                  for x,y in zip(eta,k))
    base=proj(coords(q0,N1),list(zip(*N))) if N else ({},)*len(w)
    base=tuple(add(b,{0:t}) for b,t in zip(base,w))
    shifted=base[:chi]+plus(base[chi:],eta,p)
    A=plus(plus(A,substitute(V,shifted),1),substitute(V,base),-1)
    c=solve(divide(proj(ev(A,p**6),B.left,p**6),p**5),D)
    A=plus(A,proj(c,KT),p**3)
    A=plus(A,solve(divide(ev(A,p**6),p**5),B),p**4)
    P=unpack(proj(divide(projection(ev(A,MOD),MOD),p**6),H.left,p),d)
    deg=max(map(sum,P),default=-1)
    assert deg<p
    m=len(H.left)

    def gate(q):
        return val(P,q,m)
    def carry(y):
        return r.matvec(D.left,r.matvec(B.left,r.divide(Q(y),p**6)))
    def get(q):
        return r.add(X,evalvec(A,q),p)
    def shift(q,l):
        z=evalvec(shifted,q)
        zz=r.add(z,(0,)*chi+l,p**2)
        return r.add(get(q),r.add(evalvec(V,zz),evalvec(V,z),-1),p)

    key=(B.rank,D.rank,H.rank,d)
    if key not in ctl["checked11"]:
        q=(10,9,8,7,6,5,4,3,2,1)[:d]
        y=get(q)
        assert raw(a,y,11)[0]==tuple(p**4*t for t in Q(y))
        assert r.matvec(H.left,carry(y))==gate(q)
        for j in range(H.n):
            e=r.unit(H.n,j)
            tok=r.add(carry(shift(q,e)),carry(y),-1)
            assert tuple(t%p for t in tok)==r.matvec(A10,e)
        ctl["checked11"].add(key)

    n=0
    for q,N2,*_ in blocks(gate,d,P,m):
        n+=p**len(N2)
        if "+" not in ctl:
            y=shift(q,H.solve(r.negative(carry(get(q)))))
            c=D.solve(r.negative(r.matvec(B.left,r.divide(Q(y),p**6))))
            y=r.shift(y,K,c,p**5)
            h=B.solve(r.negative(r.divide(Q(y),p**6)))
            y=raw(a,r.add(y,h,p**6),11)[1]
            assert len(F(y,p**11))==33 and not any(F(y,p**11))
            assert ambient(F,tuple(x%p**10 for x in y))[0] is not None
            ctl["+"]=(a,w,q0,q,y)
    if n<p**d and "-" not in ctl:
        q=next(q for q in r.indices(d,max(0,deg)) if any(gate(q)))
        y=raw(a,get(q),10)[1]
        assert len(F(y,p**10))==33 and not any(F(y,p**10))
        h,cert=ambient(F,y)
        assert h is None
        ctl["-"]=(a,w,q0,q,cert,y)
    return n*p**(25-3*B.rank-2*D.rank-H.rank)

t10=s10[s10.index("\ndef tenth("):s10.index("\n# Keep the exact ninth-layer sections")]
t10=t10[:t10.index("    count=0\n    for q,N1")]
t10=t10.replace("raw(a,y,10)[0]","raw(a,y,11)[0]")
t10+="""
    count=0
    for q,N1,*_ in blocks(gate,d,P,m):
        count+=p**len(N1)
        ctl["count11"]+=eleventh(Q,X,V,B,D,H,A,U,w,N,chi,q,N1,raw,F,a,ctl,ev)
    return count*p**(25-3*B.rank-2*D.rank-H.rank)
"""
exec(compile(t10,"<tenth sections and solution blocks>","exec"))

mid=s10[s10.index("\nn9="):s10.index("\nfor i,u in",s10.index("\nn9="))]
mid=mid.replace('"raw(a,y,10)[0]"','"raw(a,y,11)[0]"')
mid=mid.replace('"%p**5 for j in range(5)"','"%p**6 for j in range(5)"')
mid=mid.replace('n9+="""','''
n9=n9.replace("4*(j-1)","6*(j-1)").replace("4*(chi+j)","6*(chi+j)")
old="F9=divide(proj(proj(ev(V,MOD),B.left),D.left),p**4)"
new="F9=divide(proj(proj(ev(V,p**5),B.left,p**5),D.left,p**5),p**4)"
assert n9.count(old)==1
n9=n9.replace(old,new)
n9+="""''',1)
exec(compile(mid,"<previous partitions>", "exec"))

for i,u in ((12,8),(14,1)):
    raw,G,F,packet=build(i)
    _,J=basis(lambda v:G((u,0,0,0),v),5)
    assert J.rank==0
    old,new=[],[]
    ctl={"checked":set(),"checked11":set()}
    check8,check9=set(),set()
    for a in old_parents(G,u,J.left):
        ctl["count"]=ctl["count11"]=0
        Q=evalq(packet(a))
        n9=0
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
                    _,_,a9=zero8(Q,B,v1,raw,F,a,ctl,H2,units,check8,check9)
                    n9+=a9
        if n9:
            x=raw(a,O,2)[1]
            old.append((x,n9,ctl["count"]))
            if ctl["count"]:
                new.append((x,ctl["count"],ctl["count11"]))
    h10,h11=r.digest(sorted(old)),r.digest(sorted(new))
    assert (h10,h11)=={
      12:("57ab00afe8434e23fc636ae63ee7ce7b78b7d17ea3d16da98b0a58c71b5f5a86",
          "f1ba078c5db70b4256d28f4fbd0eb559525c2d75da09f1494e6ba48f235b9b84"),
      14:("41caae2fd5ff70b23dda69c0bb245cd69fd190e7f5492c2654cd1a4ceea1b471",
          "dfdabcd5239205e11dc5681028cff8d934bd1b001e4e725a463796b7d72582b5"),
    }[i]
    assert len(new)==len({x for x,_,_ in new})=={12:22,14:11}[i]
    assert sum(n>0 for _,_,n in new)=={12:17,14:11}[i]
    assert ctl["-"][4]=={12:([(14,1)],4),14:([(15,1)],10)}[i]
    print(i,Counter((b,c) for _,b,c in new),sum(c for _,_,c in new),
          h10,h11,{k:ctl[k] for k in "+-"},flush=True)
