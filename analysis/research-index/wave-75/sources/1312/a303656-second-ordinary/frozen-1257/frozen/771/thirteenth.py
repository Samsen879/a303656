import sys
from pathlib import Path

mode = sys.argv.pop(1) if sys.argv[1].startswith("--") else ""
from hashlib import sha256
b12 = Path(sys.argv.pop(1)).read_bytes()
assert sha256(b12).hexdigest()=='5ee8e55418fa38d984d7c1ef73be5107e68b373d0c58155b491e56366f661c56'
s12=b12.decode('utf-8')
head = s12.split("\ndef twelfth(", 1)[0]

def replace_once(s, a, b):
    assert s.count(a) == 1, a
    return s.replace(a, b)

for a, b in (
    ('"MOD = p**8"', '"MOD = p**9"'),
    ("nodes((1,)+(2,)*5,11)", "nodes((1,)+(2,)*5,12)"),
    ("raw(line(e[0]),e[1:],12)", "raw(line(e[0]),e[1:],13)"),
    ("t%p**12 for t in h", "t%p**13 for t in h"),
    ("len(C)==924", "len(C)==1386"),
    ("range(1,6)", "range(1,7)"),
    ("t%p**8 for t in c", "t%p**9 for t in c"),
    ("t%p**8 for t in f", "t%p**9 for t in f"),
    ("m=p**11", "m=p**12"),
    ('"items())%p**7"', '"items())%p**8"'),
):
    head = replace_once(head, a, b)

head = replace_once(head, "exec(num.replace(", '''
num=num.replace("fact=(1,1,2,6)","fact=(1,1,2,6,24)")
num=num.replace("fall=((1,),(0,1),(0,-1,1),(0,2,-3,1))",
    "fall=((1,),(0,1),(0,-1,1),(0,2,-3,1),(0,-6,11,-6,1))")
num=num.replace("r.indices(5,3)","r.indices(5,4)")
num=num.replace("5 if sum(a)==3 else sum(a)",
                "8 if sum(a)==4 else 5 if sum(a)==3 else sum(a)")
exec(num.replace(''')
exec(compile(head, "<p13 line packet and separate ambient precision>", "exec"))

def thirteenth(Q,X,V,B,D,H,A12,U,shift,q0,N,chi,raw,F,a,ctl,ev):
    K=B.right
    KT=list(zip(*K))
    d0=len(N)
    d=d0+len(H.right)
    A=restrict(U,q0,N)
    def project(P,m):
        return proj(proj(P,B.left,m),D.left,m)

    rho=solve(divide(project(ev(A,p**8),p**8),p**7),H)
    for j,w in enumerate(H.right):
        rho=tuple(add(x,{1<<(6*(d0+j)):y}) if y else x for x,y in zip(rho,w))
    base=restrict(shift,q0,N)
    shifted=base[:chi]+plus(base[chi:],rho,p**3)
    A=plus(plus(A,substitute(V,shifted),1),substitute(V,base),-1)
    c=solve(divide(proj(ev(A,p**8),B.left,p**8),p**7),D)
    A=plus(A,proj(c,KT),p**5)
    A=plus(A,solve(divide(ev(A,p**8),p**7),B),p**6)
    P=unpack(proj(divide(project(ev(A,MOD),MOD),p**8),H.left,p),d)
    deg=max(map(sum,P),default=-1)
    assert deg<p
    m=len(H.left)

    def gate(q):
        return val(P,q,m)
    def carry(y):
        return r.matvec(D.left,r.matvec(B.left,r.divide(Q(y),p**8)))
    def get(q):
        return r.add(X,evalvec(A,q),p)
    def move(q,l):
        z=evalvec(shifted,q)
        zz=r.add(z,(0,)*chi+l,p**4)
        return r.add(get(q),r.add(evalvec(V,zz),evalvec(V,z),-1),p)

    key=(B.rank,D.rank,H.rank,d)
    if key not in ctl["c13"]:
        q=tuple((10-j)%p for j in range(d))
        y=get(q)
        assert raw(a,y,13)[0]==tuple(p**4*t for t in Q(y))
        assert gate(q)==r.matvec(H.left,carry(y))
        for j in range(H.n):
            e=r.unit(H.n,j)
            diff=r.add(carry(move(q,e)),carry(y),-1)
            assert tuple(t%p for t in diff)==r.matvec(A12,e)
        ctl["c13"].add(key)

    n=0
    for q,N1,*_ in blocks(gate,d,P,m):
        n+=p**len(N1)
        if "+" not in ctl:
            y=move(q,H.solve(r.negative(carry(get(q)))))
            c=D.solve(r.negative(r.matvec(B.left,r.divide(Q(y),p**8))))
            y=r.shift(y,K,c,p**7)
            h=B.solve(r.negative(r.divide(Q(y),p**8)))
            y=raw(a,r.add(y,h,p**8),13)[1]
            assert len(F(y,p**13))==33 and not any(F(y,p**13))
            assert ambient(F,tuple(x%p**12 for x in y))[0] is not None
            ctl["+"]=(a,q0,q,y)
    if n<p**d and "-" not in ctl:
        q=next(q for q in r.indices(d,max(deg,0)) if any(gate(q)))
        y=raw(a,get(q),12)[1]
        assert len(F(y,p**12))==33 and not any(F(y,p**12))
        h,cert=ambient(F,y)
        assert h is None
        ctl["-"]=(a,q0,q,cert,y)
    ctl["stats"][B.rank,D.rank,H.rank,d,deg,n]+=1
    if mode=="--probe14":
        assert a==(1,2,0,0) and (B.rank,D.rank,H.rank,d,deg,n)==(0,1,0,11,2,0)
        assert ctl["-"][3]==([(15,1)],4)
        print("probe14",a,r.digest(sorted(P.items())),ctl["-"])
        raise SystemExit
    return n*p**(25-3*B.rank-2*D.rank-H.rank)

x=cut(s12,"\ndef twelfth(","\n# Keep the earlier partitions")
x=x[:x.index("    n=0\n    for q,N1")]
x=x.replace("raw(a,y,12)[0]","raw(a,y,13)[0]")
exec(x+"""
    n=0
    for q,N1,*_ in blocks(gate,d,P,m):
        n+=p**len(N1)
        ctl["n13"]+=thirteenth(Q,X,V,B,D,H,A11,U,shift,q,N1,
                               chi,raw,F,a,ctl,ev)
    return n*p**(25-3*B.rank-2*D.rank-H.rank)
""")

mid=cut(s12,"\nx=cut(s11,","\nold={12:")
mid=mid.replace("raw(a,y,12)[0]","raw(a,y,13)[0]")
mid=mid.replace('"%p**7 for j"','"%p**8 for j"')
exec(mid)

old,new=[],[]
groups=(2,) if mode=="--probe14" else (1,) if mode=="--thin" else (1,0)
families=((12,lambda j:(8,2+2*j,j,7)),
          (12,lambda j:(8,5+2*j,j,0)),
          (14,lambda j:(1,2+5*j,j,0)))
for g in groups:
    i,line=families[g]
    raw,F=build(i)
    at=linepacket(raw,line)
    ctl={k:set() for k in ("checked9","checked","checked11","c12","c13")}
    ctl["stats"]=Counter()
    checked8=set()
    for j in (range(1) if mode=="--probe14" else range(p)):
        a=line(j)
        ctl.update(n9=0,n10=0,n11=0,n12=0,n13=0)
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
        if ctl["n11"]:
            old.append((x,ctl["n11"],ctl["n12"]))
        if ctl["n12"]:
            new.append((x,ctl["n12"],ctl["n13"]))
    print("controls",g,{k:ctl[k] for k in "+-"},ctl["stats"],flush=True)

h12,h13=r.digest(sorted(old)),r.digest(sorted(new))
if mode=="--thin":
    assert (h12,h13)==(
        "fe8c8ed5df2e06b13eaf6602ac1a165100b0e06486ca4e01783313e4395659e5",
        "e00aa13676451e2b5bd5f91802cdb7aab7a323f0421da9d21ec53aafd5171880")
    assert len(old)==6 and len(new)==3
else:
    assert (h12,h13)==(
        "830e1abac3a78b1279864b39c75803276119e19741376059357ed58229d75e78",
        "4cdd0ae568cd0362a876495b946921d89f222fea4dbe5b75cc8fe6bcd781af10")
    assert len(old)==17 and len(new)==14
assert {x:b for x,_,b in old if b}=={x:a for x,a,_ in new}
assert len(new)==len({x for x,_,_ in new}) and all(b for _,_,b in new)
print(Counter((a,b) for _,a,b in new),sum(b for _,_,b in new),h12,h13)
