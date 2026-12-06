from pathlib import Path
src=Path("p19.py").read_text().split("\ncases=[",1)[0]
exec(compile(src,"<p19 frozen prelude>","exec"))

a,b,d,one=({e:1} for e in ((1,0,0),(0,1,0),(0,0,1),(0,0,0)))
cases=[
 (5,(4,1,5),(2,3,6,5),7,
  (130764296233897,97419795,108038949,3540727,2785046375831)),
 (8,(9,4,4),(3,6,3,6),10,
  (371891738213750,97419795,139282843,3540727,2217804944558)),
]
D=jet(u(A[3]),4)
P=[{e:f[j] for e,f in D.items() if f[j]} for j in range(6)]
heads=[div(P[0],9),div(add((1,P[1]),(-6*p,P[0]),mod=m),11)]

for y,coeff,aff,c,v in cases:
    k=add(*zip(coeff,(one,a,b)),(p,d),mod=p**5)
    h=add((6*y,one),(-6,a),(-48,b),(p,k),mod=p**5)
    t=[a,add((-1,a),(-2,b),(p,h),mod=p**5),b]

    def section(depth):
        q=p**depth
        R,S=[[f.get(e,0)%q for e in e5] for f in heads]
        H=[{e:c%q for e,c in f.items() if sum(e)!=1 and c%q}
           for f in heads]
        assert all(c%p==0 for f in H for c in f.values())
        inv=pow(R[0]*S[4]-R[4]*S[0],-1,q)
        def solve(a,b):
            return (add((inv*S[4],a),(-inv*R[4],b),mod=q),
                    add((-inv*S[0],a),(inv*R[0],b),mod=q))
        rhs=[add(*[(-r[j],t[j-1]) for j in (1,2,3)],mod=q)
             for r in (R,S)]
        l,w=solve(*rhs)
        z=[l,*t,w]
        for _ in range(depth-1):
            l,w=solve(*[add((1,f),(-1,comp(g,z,q)),mod=q)
                        for f,g in zip(rhs,H)])
            z=[l,*t,w]
        assert all(not comp(f,z,q) for f in heads)
        return z

    z2,z3,z4,z5=(section(n) for n in (2,3,4,5))
    G=[]
    for j,w in enumerate((14,15,16,16),2):
        f=div(P[j],w)
        q=p**(19-w)
        v5=comp(f,z5,q)
        assert v5==comp(f,z4,q)
        assert (v5==comp(f,z3,q))==(j!=2)
        if j==3:
            assert v5!=comp(f,z2,q)
        G.append(div(v5,18-w))
    L=add((1,a),(7,b),mod=p)
    want=add((5,mul(L,L,p)),*zip(aff,(one,a,b,d)),mod=p)
    assert G==[want,{(0,0,0):c},{},{}]

    assert all((x-y0)%p**4==0 for x,y0 in zip(v,A[3]))
    _,x,ff=out(v,True)
    assert [(i,r) for i,r in enumerate(ff) if r]==[(29,c*p**18)]
    cols=[tuple((a0-b0)%m//p**18 for a0,b0 in
                zip(original(x[:i]+(x[i]+p**18,)+x[i+1:],m),ff))
          for i in range(32)]
    Frame=N["r"].Frame
    assert Frame(list(zip(*cols)),32).rank==27
    assert Frame(list(zip(*cols,[r//p**18 for r in ff])),33).rank==28
    print(y,c,sha256(repr(x).encode()).hexdigest())
