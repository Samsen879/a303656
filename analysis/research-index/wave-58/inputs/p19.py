from pathlib import Path
src=Path("p16.py").read_text().split("def units(n):",1)[0]
for old,new in [
    ("p, m = 11, 11**16","p, m = 11, 11**19"),
    ("raw((1,47,9,0),v,16)","raw((1,47,9,0),v,19)"),
    ("product(range(6),repeat=5) if sum(e)<=5",
     "product(range(7),repeat=5) if sum(e)<=6"),
    ("J = [falling(k) for k in range(6)]",
     "J = [falling(k) for k in range(7)]"),
    ("len(C)==252","len(C)==462"),
    ("116049bf75db0a17c0ac50156d2d2d18bf71c9f542659451e0acae41dfed2f0f",
     "cd470f736bafa274245132e7004f54a6c077f4f8229b15ecd2a087edfb163854"),
]:
    assert src.count(old)==1
    src=src.replace(old,new)
exec(compile(src,"<p19 prelude>","exec"))

def div(f,n):
    assert all(c%p**n==0 for c in f.values())
    return {e:c//p**n for e,c in f.items()}

e5=[tuple(int(i==j) for i in range(5)) for j in range(5)]
b,d,k,one=({e:1} for e in ((1,0,0),(0,1,0),(0,0,1),(0,0,0)))
cases=[
    (0,0,8,(6,1,10,4),5,
     (272929631237160,390136109,15800330,14234982,373961036916)),
    (5,7,5,(3,4,10,0),3,
     (145727523520652,170850735,11123647,6235496,337351472331)),
    (9,8,2,(6,2,1,3),9,
     (243578785035439,350734241,21091165,12792200,2846923741579)),
]
for s,y,ell,aff,six,v in cases:
    D=jet(u(A[s]),4)
    P=[{e:f[j] for e,f in D.items() if f[j]} for j in range(6)]
    heads=[div(P[0],9),div(add((1,P[1]),(-6*p,P[0]),mod=m),11)]
    a=add((4,b),(-ell,one),(p,d),mod=p**5)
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

    z1,z2,z3,z5=(section(n) for n in (1,2,3,5))
    G=[]
    for j,w in enumerate((14,15,16,16),2):
        f=div(P[j],w)
        q=p**(19-w)
        val=comp(f,z5,q)
        assert val==comp(f,z3,q)
        if j==3:
            assert val==comp(f,z2,q) and val!=comp(f,z1,q)
            for n in range(5):
                df={tuple(x-int(i==n) for i,x in enumerate(e)):
                    e[n]*c%p**2 for e,c in f.items() if e[n]}
                assert not comp(df,z2,p**2)
        G.append(div(val,18-w))
    linear=add((1,b),(6,k),mod=p)
    g=add((5,mul(linear,linear,p)),*zip(aff,(one,b,d,k)),mod=p)
    assert G==[g,{(0,0,0):5},{},{}]

    assert all((x-y)%p**4==0 for x,y in zip(v,A[s]))
    _,x,ff=out(v,True)
    assert [(i,c) for i,c in enumerate(ff) if c]==[(29,5*p**18)]
    cols=[tuple((a-b)%m//p**18 for a,b in
                zip(original(x[:i]+(x[i]+p**18,)+x[i+1:],m),ff))
          for i in range(32)]
    Frame=N["r"].Frame
    assert Frame(list(zip(*cols)),32).rank==27
    assert Frame(list(zip(*cols,[c//p**18 for c in ff])),33).rank==28

    radial=sum((-1)**(6-i)*comb(6,i)*
               out(tuple(o+i*(t-o) for o,t in zip(X,v)))[3]
               for i in range(7))*pow(factorial(6),-1,m)%m
    assert radial==six*p**18
    print(s,sha256(repr(x).encode()).hexdigest(),six)
