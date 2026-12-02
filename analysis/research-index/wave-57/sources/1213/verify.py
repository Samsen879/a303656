from pathlib import Path

src = Path("p16.py").read_text().split("def units(n):", 1)[0]
for old,new in [
    ("p, m = 11, 11**16", "p, m = 11, 11**17"),
    ("raw((1,47,9,0),v,16)", "raw((1,47,9,0),v,17)"),
    ("116049bf75db0a17c0ac50156d2d2d18bf71c9f542659451e0acae41dfed2f0f",
     "fb24e986d3cccf9cd18d4fc423d73a608c7a97fc3aa7502abb5037ba4253c716"),
]:
    assert src.count(old)==1
    src=src.replace(old,new)
exec(compile(src,"<pinned p17 prelude>","exec"))

def div(f,k):
    assert all(c%p**k==0 for c in f.values())
    return {e:c//p**k for e,c in f.items()}

e5=[tuple(int(i==j) for i in range(5)) for j in range(5)]
t=[{(1,0,0):1},{(1,0,0):-1,(0,1,0):-2,(0,0,1):p},{(0,1,0):1}]
Y={(1,0,0):1,(0,1,0):8,(0,0,1):2}
q=p*p
mus=(0,0,3,7,1,5,10,6,8,1,0)
ks=(0,5,9,7,7,5,3,10,9,9,4)

for s,v in enumerate(A):
    D=jet(u(v),4)
    P=[{e:f[j] for e,f in D.items() if f[j]} for j in range(6)]
    head=[div(P[0],9),div(add((1,P[1]),(-6*p,P[0]),mod=m),11)]
    R,S=[[f.get(e,0)%q for e in e5] for f in head]
    H=[{e:c%q for e,c in f.items() if sum(e)!=1 and c%q} for f in head]
    assert all(c%p==0 for f in H for c in f.values())
    det=pow(R[0]*S[4]-R[4]*S[0],-1,q)
    def solve(a,b):
        return (add((det*S[4],a),(-det*R[4],b),mod=q),
                add((-det*S[0],a),(det*R[0],b),mod=q))

    a,b=[add(*[(-r[j],t[j-1]) for j in (1,2,3)],mod=q) for r in (R,S)]
    l,w=solve(a,b)
    z=[l,*t,w]
    l,w=solve(*[add((1,f),(-1,comp(g,z,q)),mod=q)
                for f,g in zip((a,b),H)])
    z=[l,*t,w]
    assert all(not comp(f,z,q) for f in head)
    G=[]
    for j,k in enumerate((14,15,16,16),2):
        f=div(P[j],k)
        if k==14:
            for n in range(5):
                df={tuple(x-(i==n) for i,x in enumerate(e)):e[n]*c%p
                    for e,c in f.items() if e[n]}
                assert not comp(df,z,p)
        G.append(div(comp(f,z,p**(17-k)),16-k))
    want=add((1,mul(Y,Y,p)),(6*mus[s],Y),(ks[s],{(0,0,0):1}),mod=p)
    assert G==[want,{},{},{}]
    assert out(v)[2]==p**16*ks[s]
    print(s,(9*mus[s]**2-ks[s])%p)

pair=[
    (3995538772144,389286931,72695256,14234982,14587487139),
    (2344577753525,389286931,72856307,14234982,11554574707),
]
assert all((a-b)%p**5==0 for a,b in zip(*pair))
assert any((a-b)%p**6 for a,b in zip(*pair))
for h,v in enumerate(pair):
    assert all((a-b)%p**4==0 for a,b in zip(v,A[0]))
    _,x,ff=out(v,True)
    assert [(j,c) for j,c in enumerate(ff) if c]==([(28,4*p**16)] if h else [])
    cols=[tuple((a-b)%m//p**16 for a,b in
                zip(original(x[:i]+(x[i]+p**16,)+x[i+1:],m),ff))
          for i in range(32)]
    Frame=N["r"].Frame
    assert Frame(list(zip(*cols)),32).rank==27
    assert Frame(list(zip(*cols,[c//p**16 for c in ff])),33).rank==27+h
    print("RAW",h,sha256(repr(x).encode()).hexdigest())
