import sys
from pathlib import Path

from hashlib import sha256
sources = tuple(Path(f).read_bytes() for f in sys.argv[1:7])
assert tuple(sha256(f).hexdigest() for f in sources) == ('ef5cd09985222458e0cb8cb6aa5ddddafd1b5224bfaf475ca5697396773c7ad5', '15c8e04193c19d72c3b0b31172ca11439176dbbeee0488c944c89b6f05b0e2c8', '8cd0c64899c9a28ed55f453a20c6032e0c711e8c04858699f119e620dd2ade11', '0f3f764823a14a95c71b61306c7d6db47a16c8d0bb12748e1ce070865ebdb511', '374a3416ba650455447c153818b633e7a6f0ef0b4db80b23ddd2862d19b22061', '40d32615b1e46c39422ae523ed6bf7feaabf9a24fd2899bae2945179519acce5')
s6,s7,s8,s9,s10,s11 = (source.decode('utf-8') for source in sources)
del sys.argv[1:7]

def cut(src,a,b):
    k=src.index(a)
    return src[k:src.index(b,k)]

exec(s6.split("\n    C = {}",1)[0]+"\n    return raw,F\n")
exec(cut(s6,"\ndef blocks(","\ndef ambient("))
exec(cut(s7,"\ndef val(","\ndef ambient("))
pol=cut(s9,"\nMOD = p**5","\ndef taylor(")
exec(pol.replace("MOD = p**5","MOD = p**8")
        .replace("(4*j)","(6*j)").replace("&15","&63"))
num=cut(s10,"\ndef taylor(","\ndef tenth(")
exec(num.replace("4*(j-1)","6*(j-1)").replace("(4*j)","(6*j)")
        .replace("&15","&63").replace("items())%p**5","items())%p**7"))

def ambient(F,y):
    m=p**11
    f=F(y,p*m)
    q=r.divide(f,m)
    cols=[r.divide(tuple((a-b)%(p*m) for a,b in
            zip(F(r.add(y,r.unit(32,j),m),p*m),f)),m) for j in range(32)]
    A=r.Frame(list(zip(*cols)),32)
    h=A.solve(r.negative(q))
    if h is not None:
        assert not any(F(r.add(y,h,m),p*m))
        return h,None
    w=next(w for w in A.left if r.dot(w,q)%p)
    return None,([(j,t) for j,t in enumerate(w) if t],r.dot(w,q)%p)

def linepacket(raw,line):
    C={}
    for e in sorted(nodes((1,)+(2,)*5,11),key=sum):
        h,_=raw(line(e[0]),e[1:],12)
        for a in product(*(range(t+1) for t in e)):
            if a!=e:
                h=r.add(h,C[a],-prod(comb(x,y) for x,y in zip(e,a)))
        C[e]=tuple(t%p**12 for t in h)
    assert len(C)==924
    for e,c in C.items():
        assert all(t%p**max(4,2*sum(e[1:]))==0 for t in c)

    def at(j):
        P={}
        for e,c in C.items():
            q=comb(j,e[0])
            if q:
                a=e[1:]
                P[a]=r.add(P.get(a,(0,)*6),r.divide(c,p**4),q)
        terms=[(tuple((i,t) for i,t in enumerate(e) if t),c)
               for e,c in P.items() if any(t%p**8 for t in c)]
        def Q(v):
            X=[]
            for t in v:
                row=[1]
                for k in range(1,6):
                    row.append(row[-1]*(t-k+1)//k)
                X.append(row)
            f=(0,)*6
            for e,c in terms:
                f=r.add(f,c,prod(X[i][t] for i,t in e))
            return tuple(t%p**8 for t in f)
        return Q
    return at

def twelfth(Q,X,V,B,D,H,A11,A,shifted,q0,N,chi,raw,F,a,ctl,ev):
    K=B.right
    KT=list(zip(*K))
    d0=len(N)
    d=d0+len(H.right)
    U=restrict(A,q0,N)

    def project(P,m):
        return proj(proj(P,B.left,m),D.left,m)

    t=solve(divide(project(ev(U,p**7),p**7),p**6),H)
    for j,w in enumerate(H.right):
        t=tuple(add(x,{1<<(6*(d0+j)):y}) if y else x for x,y in zip(t,w))
    base=restrict(shifted,q0,N)
    shift=base[:chi]+plus(base[chi:],t,p*p)
    U=plus(plus(U,substitute(V,shift),1),substitute(V,base),-1)
    c=solve(divide(proj(ev(U,p**7),B.left,p**7),p**6),D)
    U=plus(U,proj(c,KT),p**4)
    U=plus(U,solve(divide(ev(U,p**7),p**6),B),p**5)
    P=unpack(proj(divide(project(ev(U,MOD),MOD),p**7),H.left,p),d)
    deg=max(map(sum,P),default=-1)
    assert deg<p
    m=len(H.left)

    def gate(q):
        return val(P,q,m)
    def carry(y):
        return r.matvec(D.left,r.matvec(B.left,r.divide(Q(y),p**7)))
    def get(q):
        return r.add(X,evalvec(U,q),p)
    def move(q,l):
        z=evalvec(shift,q)
        zz=r.add(z,(0,)*chi+l,p**3)
        return r.add(get(q),r.add(evalvec(V,zz),evalvec(V,z),-1),p)

    key=(B.rank,D.rank,H.rank,d)
    if key not in ctl["c12"]:
        q=(10,9,8,7,6,5,4,3,2,1)[:d]
        y=get(q)
        assert raw(a,y,12)[0]==tuple(p**4*t for t in Q(y))
        assert r.matvec(H.left,carry(y))==gate(q)
        for j in range(H.n):
            e=r.unit(H.n,j)
            diff=r.add(carry(move(q,e)),carry(y),-1)
            assert tuple(t%p for t in diff)==r.matvec(A11,e)
        ctl["c12"].add(key)

    n=0
    for q,N1,*_ in blocks(gate,d,P,m):
        n+=p**len(N1)
        if ctl["control"] and "+" not in ctl:
            y=move(q,H.solve(r.negative(carry(get(q)))))
            c=D.solve(r.negative(r.matvec(B.left,r.divide(Q(y),p**7))))
            y=r.shift(y,K,c,p**6)
            h=B.solve(r.negative(r.divide(Q(y),p**7)))
            y=raw(a,r.add(y,h,p**7),12)[1]
            assert len(F(y,p**12))==33 and not any(F(y,p**12))
            assert ambient(F,tuple(x%p**11 for x in y))[0] is not None
            ctl["+"]=(a,q0,q,y)
    if ctl["control"] and n<p**d and "-" not in ctl:
        q=next(q for q in r.indices(d,max(deg,0)) if any(gate(q)))
        y=raw(a,get(q),11)[1]
        assert len(F(y,p**11))==33 and not any(F(y,p**11))
        h,cert=ambient(F,y)
        assert h is None
        ctl["-"]=(a,q0,q,cert,y)
    return n*p**(25-3*B.rank-2*D.rank-H.rank)

# Keep the earlier partitions and evaluate the new gate only on
# the admitted affine subblocks.
x=cut(s11,"\ndef coords(","\nt10=")
x=x[:x.index("    n=0\n    for q,N2")]
x=x.replace("raw(a,y,11)[0]","raw(a,y,12)[0]")
exec(x+"""
    n=0
    for q,N2,*_ in blocks(gate,d,P,m):
        n+=p**len(N2)
        ctl["n12"]+=twelfth(Q,X,V,B,D,H,A10,A,shifted,q,N2,
                            chi,raw,F,a,ctl,ev)
    return n*p**(25-3*B.rank-2*D.rank-H.rank)
""")

x=cut(s10,"\ndef tenth(","\n# Keep the exact ninth-layer sections")
x=x[:x.index("    count=0\n    for q,N1")]
x=x.replace("raw(a,y,10)[0]","raw(a,y,12)[0]")
exec(x+"""
    n=0
    for q,N1,*_ in blocks(gate,d,P,m):
        n+=p**len(N1)
        ctl["n11"]+=eleventh(Q,X,V,B,D,H,A,U,w,N,chi,q,N1,raw,F,a,ctl,ev)
    return n*p**(25-3*B.rank-2*D.rank-H.rank)
""")

x=cut(s9,"\ndef nextblock(","\n# Reuse the exact eighth-layer partition.")
x=x[:x.index("    n=0\n    for w,N1")]
x=x.replace("4*(j-1)","6*(j-1)").replace("4*(chi+j)","6*(chi+j)")
x=x.replace("raw(a,y,9)[0]","raw(a,y,12)[0]").replace("%p**4 for j","%p**7 for j")
x=x.replace("F9=divide(proj(proj(ev(V,MOD),B.left),D.left),p**4)",
            "F9=divide(proj(proj(ev(V,p**5),B.left,p**5),D.left,p**5),p**4)")
exec(x+"""
    n=0
    for w,N1,*_ in blocks(gate,d,P,m):
        n+=p**len(N1)
        ctl["n10"]+=tenth(Q,X,V,B,D,P,chi,w,N1,raw,F,a,ctl,ev)
    return n*p**(20-2*B.rank-D.rank)
""")

x=cut(s8,"\ndef zero8(","\nfor i,u in")
x=x[:x.index('        if c and "+" not in ctl:')]
x=x.replace("raw(a,y,8)[0]","raw(a,y,12)[0]").replace("n7=n8=0","ev=None\n    n7=n8=0")
x=x.replace("c+=p**len(NN)","""c+=p**len(NN)
            if ev is None:
                ev=taylor(Q,X)
            ctl["n9"]+=nextblock(Q,X,B,D,r.shift(z,N,w),
                [r.lin(N,t,d) for t in NN],raw,F,a,ctl,ctl["checked9"],ev)""")
exec(x+"\n    return n7,n8\n")

old={12:[],14:[]}
new={12:[],14:[]}
families=((12,lambda j:(8,2+2*j,j,7)),
          (12,lambda j:(8,5+2*j,j,0)),
          (14,lambda j:(1,2+5*j,j,0)))
for g,(i,line) in enumerate(families):
    raw,F=build(i)
    at=linepacket(raw,line)
    ctl={k:set() for k in ("checked9","checked","checked11","c12")}
    checked8=set()
    for j in range(p):
        a=line(j)
        ctl.update(n9=0,n10=0,n11=0,n12=0,control=(j==(3 if i==14 else 0)))
        Q=at(j)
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
                for q in product(range(p),repeat=len(NN)):
                    v1=r.shift(v,N,r.shift(w,NN,q))
                    zero8(Q,B,v1,raw,F,a,ctl,H2,units,checked8)
        x=raw(a,O,2)[1]
        if ctl["n10"]:
            old[i].append((x,ctl["n10"],ctl["n11"]))
        if ctl["n11"]:
            new[i].append((x,ctl["n11"],ctl["n12"]))
    assert ctl["-"][3]=={0:([(14,1)],8),1:([(14,1)],5),2:([(15,1)],6)}[g]
    print("controls",g,{k:ctl[k] for k in "+-"},flush=True)

for i in (12,14):
    h11,h12=r.digest(sorted(old[i])),r.digest(sorted(new[i]))
    assert (h11,h12)=={
        12:("f1ba078c5db70b4256d28f4fbd0eb559525c2d75da09f1494e6ba48f235b9b84",
            "830e1abac3a78b1279864b39c75803276119e19741376059357ed58229d75e78"),
        14:("dfdabcd5239205e11dc5681028cff8d934bd1b001e4e725a463796b7d72582b5",
            "25c9d5019dea78ec397a71cc942f939949a3d2c776bc834f926319ed519064e0"),
    }[i]
    assert len(old[i])==len({x for x,_,_ in old[i]})=={12:22,14:11}[i]
    assert len(new[i])==len({x for x,_,_ in new[i]})=={12:17,14:11}[i]
    assert {x:b for x,_,b in old[i] if b}=={x:a for x,a,_ in new[i]}
    print(i,Counter((a,b) for _,a,b in new[i]),sum(b for _,_,b in new[i]),h11,h12)
