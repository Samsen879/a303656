import re, sys
from pathlib import Path

z = Path(sys.argv[1]).read_text()
sys.argv = sys.argv[1:]
i = re.search(r"(?m)^upgrade\s*=", z).end()
i = z.index('\n"""', i)+4 if z[i:].lstrip().startswith('"""') else z.index('\n', i)
extra = """for a0,b0 in [
 ('"MOD = p**12"','"MOD = p**13"'),
 ('nodes((1,)+(2,)*5,15)','nodes((1,)+(2,)*5,16)'),
 ('raw(line(e[0]),e[1:],16)','raw(line(e[0]),e[1:],17)'),
 ('t%p**16 for t in h','t%p**17 for t in h'),
 ('len(C)==3432','len(C)==4719'),
 ('"range(1,8)"','"range(1,9)"'),
 ('t%p**12 for t in c','t%p**13 for t in c'),
 ('t%p**12 for t in f','t%p**13 for t in f'),
 ('items())%p**11','items())%p**12'),
 ('"%p**11 for j"','"%p**12 for j"'),
 ('raw(a,y,16)[0]','raw(a,y,17)[0]'),
]:
 assert a0 in s,a0
 s=s.replace(a0,b0)
"""
z = z[:i] + "\nupgrade += " + repr(extra) + z[i:]
for a,b in [
    ("f,x = raw(a,v,16)", "f,x = raw(a,v,17)"),
    ("\n    tail=ev(U,MOD)\n", "\n    tail=ev(U,p**12)\n"),
]:
    assert z.count(a)==1
    z=z.replace(a,b,1)
m=re.search(r"(?m)^([ ]*)top16\.append\(\(q,ab,tuple\(sorted\((G|P16)\.items\(\)\)\),.*$",z)
assert m
z=z[:m.end()]+"\n"+m[1]+(
    f"if ab in ((1,6),(6,2)): step17(q,ab,{m[2]},V,U,zz,B,D,chi,ev)"
)+z[m.end():]
done17=[]

def enc(e):
    return sum(t<<(6*j) for j,t in enumerate(e))

def step17(q0,ab,P,V,U,moved,B,D,chi,ev):
    L=tuple(P.get(r.unit(18,i),(0,)*5)[1] for i in range(18))
    k=next((i for i,t in enumerate(L) if t),None)
    free=[i for i in range(17) if i!=k]
    T=[None]*18
    for j,i in enumerate(free):
        T[i]={1<<(6*j):1}
    if k is not None:
        f=-pow(L[k],-1,p)
        T[k]={0:f*P.get((0,)*18,(0,)*5)[1]%p}
        T[k].update({1<<(6*j):f*L[i]%p for j,i in enumerate(free) if L[i]})
    T[-1]={}
    f={enc(e):-8*w[0]%p for e,w in P.items() if not e[-1] and w[0]}
    T[-1]={e:c%p for e,c in substitute((f,),tuple(T))[0].items() if c%p}
    U=substitute(U,tuple(T))
    base=substitute(moved,tuple(T))
    n=len(free)
    eta=tuple({1<<(6*(n+j)):1} for j in range(4))
    zz=base[:chi]+plus(base[chi:],eta,p**7)
    U=plus(plus(U,substitute(V,zz),1),substitute(V,base),-1)
    c=solve(divide(proj(ev(U,p**12),B.left,p**12),p**11),D)
    U=plus(U,proj(c,list(zip(*B.right))),p**9)
    tail=ev(U,MOD)
    def W(f):
        return proj(proj(f,B.left,MOD),D.left,MOD)
    def delta(U1):
        return plus(ev(U1,MOD),tail,-1)
    for j in range(4):
        e=tuple({0:1} if i==j else {} for i in range(4))
        zz1=zz[:chi]+plus(zz[chi:],e,p**8)
        U1=plus(plus(U,substitute(V,zz1),1),substitute(V,zz),-1)
        assert not any(W(delta(U1)))
    for j in D.pivots:
        e=tuple({0:c} if c else {} for c in B.right[j])
        f=delta(plus(U,e,p**10))
        assert proj(divide(proj(f,B.left,MOD),p**12),D.ops,p)==({0:1},)
        assert not any(W(f))

    d=n+4
    G=unpack(proj(divide(proj(tail,B.left,MOD),p**12),D.left,p),d)
    E=r.unit(d,d-1)
    assert G[E]==(7,0,0,0,0)
    assert all((not e[-1] or e==E) and not any(w[3:]) for e,w in G.items())
    a=(1,47,9,0)
    X=(41,32,3,0,5)
    def rawat(t):
        v=r.add(X,evalvec(U,t),p)
        f,x=raw(a,v,17)
        assert len(F(x,p**17))==33 and not any(F(x,p**16))
        assert r.matvec(D.left,r.matvec(B.left,r.divide(f,p**16)))==val(G,t,5)
        return v,f,x
    v,f,x=rawat((0,)*d)
    print("negative",ab,v,r.digest(x),r.divide(F(x,p**17),p**16))
    if ab==(1,6):
        assert q0==(2,8,1)+(0,)*8 and d==20
        assert tail[3]=={0:7*p**12} and G[(0,)*d][2]==7
        assert all(not w[2] for e,w in G.items() if sum(e))
        count=0
    else:
        assert ab==(6,2) and q0==(4,6,1)+(0,)*8 and d==21
        assert not any(tail[3:])
        form=lambda L,c:{0:c,**{1<<(6*j):t for j,t in enumerate(L)}}
        A=form((7,8,6,5,9,9,7,4),3)
        B0=form((9,10,6,10,9,9,7,1),8)
        P2=add(mul(A,B0,p),{0:3},1,p)
        assert tail[2]=={e:p**12*c for e,c in P2.items()}
        assert {enc(e):c[1] for e,c in G.items() if c[1]}==P2
        count=10*p**18
        t=(10,2)+(0,)*19
        t=r.add(t,E,-8*val(G,t,5)[0]%p)
        v,f,x=rawat(t)
        c=D.solve(r.negative(r.matvec(B.left,r.divide(f,p**16))))
        v=r.shift(v,B.right,c,p**11)
        _,x=raw(a,v,17)
        assert len(F(x,p**17))==33 and not any(F(x,p**17))
        print("positive",v,r.digest(x))
    done17.append((ab,q0,d,tuple(sorted(G.items())),count,p**23))
    if len(done17)==2:
        assert r.digest(done17)==(
            "c8c6be5d3e1743ef289a5f5d02d23bfee8eb010718572ebc04a269ae87b822c4"
        )
        print("counts",[(t[0],t[-2]*t[-1]) for t in done17])
        raise SystemExit(0)

exec(z)
