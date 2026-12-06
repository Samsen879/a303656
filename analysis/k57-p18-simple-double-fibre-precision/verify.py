from pathlib import Path
src=Path("p16.py").read_text().split("def units(n):",1)[0]
for old,new in [
    ("p, m = 11, 11**16","p, m = 11, 11**18"),
    ("raw((1,47,9,0),v,16)","raw((1,47,9,0),v,18)"),
    ("116049bf75db0a17c0ac50156d2d2d18bf71c9f542659451e0acae41dfed2f0f",
     "4c02102796b75eabe43ac18d59e82a7756e0f4e7f4f1d04af7725e2250d2dfb7"),
]:
    assert src.count(old)==1
    src=src.replace(old,new)
exec(compile(src,"<p18 prelude>","exec"))

def div(f,k):
    assert all(c%p**k==0 for c in f.values())
    return {e:c//p**k for e,c in f.items()}

e5=[tuple(int(i==j) for i in range(5)) for j in range(5)]
a,b,k,one=({e:1} for e in [(1,0,0),(0,1,0),(0,0,1),(0,0,0)])
for s,y,want in [
    (0,0,((3,one),(10,a),(4,b))),
    (3,5,((2,one),(6,a),(8,b),(5,k))),
    (3,8,((1,one),(9,a),(9,b),(6,k))),
]:
    D=jet(u(A[s]),4)
    P=[{e:f[j] for e,f in D.items() if f[j]} for j in range(6)]
    H=[div(P[0],9),div(add((1,P[1]),(-6*p,P[0]),mod=m),11)]
    h=add((6*y,one),(-6,a),(-48,b),(p,k),mod=p**4)
    t=[a,add((-1,a),(-2,b),(p,h),mod=p**4),b]

    def section(d):
        q=p**d
        R,S=[[f.get(e,0)%q for e in e5] for f in H]
        nonlin=[{e:c%q for e,c in f.items() if sum(e)!=1 and c%q}
                for f in H]
        assert all(c%p==0 for f in nonlin for c in f.values())
        inv=pow(R[0]*S[4]-R[4]*S[0],-1,q)
        def solve(u,v):
            return [add((inv*S[4],u),(-inv*R[4],v),mod=q),
                    add((-inv*S[0],u),(inv*R[0],v),mod=q)]
        rhs=[add(*[(-r[j],t[j-1]) for j in (1,2,3)],mod=q)
             for r in (R,S)]
        l,w=solve(*rhs)
        z=[l,*t,w]
        for _ in range(d-1):
            l,w=solve(*[add((1,f),(-1,comp(g,z,q)),mod=q)
                        for f,g in zip(rhs,nonlin)])
            z=[l,*t,w]
        assert all(not comp(f,z,q) for f in H)
        return z

    z=section(3)
    z4=section(4)
    G=[]
    for j,w in enumerate((14,15,16,16),2):
        f=div(P[j],w)
        q=p**(18-w)
        v=comp(f,z,q)
        assert v==comp(f,z4,q)
        if w==14:
            for n in range(5):
                df={tuple(t-int(i==n) for i,t in enumerate(e)):c*e[n]%p
                    for e,c in f.items() if e[n]}
                assert not comp(df,z,p)
        G.append(div(v,17-w))
    assert G==[add(*want,mod=p),{},{},{}]
    print("gate",s,y,G[0])

rows=[
    (0,3,(15615504993392,389286931,72695256,14234982,196149459346)),
    (0,3,(16983670924326,389286931,74466817,14234982,251103281566)),
    (0,0,(9287542746016,389330854,69752415,14234982,234861610318)),
    (3,2,(8079514328376,97419795,23004021,3540727,80597297280)),
    (3,0,(21024514284891,97419795,30090265,3540727,74692684467)),
    (3,1,(8787497101192,97419795,25902939,3540727,75229467450)),
    (3,0,(4337268549874,97419795,41846988,3540727,96080740420)),
]
for i,j in ((3,4),(5,6)):
    assert all((x-y)%p**6==0 for x,y in zip(rows[i][2],rows[j][2]))
    assert any((x-y)%p**7 for x,y in zip(rows[i][2],rows[j][2]))

for s,c,v in rows:
    assert all((x-y)%p**4==0 for x,y in zip(v,A[s]))
    _,x,ff=out(v,True)
    assert [(i,f) for i,f in enumerate(ff) if f]==([(28,c*p**17)] if c else [])
    cols=[tuple((a-b)%m//p**17 for a,b in
                zip(original(x[:i]+(x[i]+p**17,)+x[i+1:],m),ff))
          for i in range(32)]
    Frame=N["r"].Frame
    assert Frame(list(zip(*cols)),32).rank==27
    assert Frame(list(zip(*cols,[f//p**17 for f in ff])),33).rank==27+bool(c)
    print("raw",s,c,sha256(repr(x).encode()).hexdigest())
