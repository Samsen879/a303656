import re, sys
from pathlib import Path

file = Path(sys.argv[1])
s = file.read_text()
cert16 = "--cert" in sys.argv
sys.argv = [str(file), sys.argv[2]]

upgrade = """for a0,b0 in [
 ('"MOD = p**11"', '"MOD = p**12"'),
 ('nodes((1,)+(2,)*5,14)', 'nodes((1,)+(2,)*5,15)'),
 ('raw(line(e[0]),e[1:],15)','raw(line(e[0]),e[1:],16)'),
 ('t%p**15 for t in h','t%p**16 for t in h'),
 ('len(C)==2640','len(C)==3432'),
 ('t%p**11 for t in c','t%p**12 for t in c'),
 ('t%p**11 for t in f','t%p**12 for t in f'),
 ('items())%p**10','items())%p**11'),
 ('"%p**10 for j"','"%p**11 for j"'),
 ('raw(a,y,15)[0]','raw(a,y,16)[0]'),
 ('fact=(1,1,2,6,24)','fact=(1,1,2,6,24,120)'),
 ('(0,-6,11,-6,1))"','(0,-6,11,-6,1),(0,24,-50,35,-10,1))"'),
 ('"r.indices(5,4)"','"r.indices(5,5)"'),
 ('"8 if sum(a)==4 else 5 if sum(a)==3 else sum(a)"',
  '"11 if sum(a)==5 else 8 if sum(a)==4 else 5 if sum(a)==3 else sum(a)"'),
]:
 assert a0 in s,a0
 s=s.replace(a0,b0)
"""
for a,b in [
    ("needle='    ctl", upgrade+"needle='    ctl"),
    ("f,x = raw(a,v,15)", "f,x = raw(a,v,16)"),
    ("tail=ev(U,MOD)", "tail=ev(U,p**11)"),
]:
    assert s.count(a)==1,a
    s=s.replace(a,b,1)
m=re.search(r"(?m)^([ ]*)(new15|top15)\.append\(\(q0,q,\((a,b|u,v)\)\)\)$",s)
assert m
Pname="G" if m[2]=="new15" else "P15"
hook=f"if q==0: step16(q0,({m[3]}),{Pname},V,U,zz,B,D,chi,ev)"
s=s[:m.end()]+"\n"+m[1]+hook+s[m.end():]
m=re.search(r"(?m)^([ ]*)raise SystemExit\(0\)$",s)
assert m
s=s[:m.start()]+m[1]+"check16(a,raw,F)\n"+s[m.start():]

top16=[]
def step16(q,ab,P,V,U,moved,B,D,chi,ev):
    E=r.unit(15,14)
    T=tuple({1<<(6*j):1} for j in range(14))
    T+=({sum(z<<(6*j) for j,z in enumerate(k)):-8*c[0]%p
         for k,c in P.items() if k!=E and c[0]},)
    base=substitute(moved,T)
    U=substitute(U,T)
    eta=tuple({1<<(6*(14+j)):1} for j in range(4))
    zz=base[:chi]+plus(base[chi:],eta,p**6)
    U=plus(plus(U,substitute(V,zz),1),substitute(V,base),-1)
    c=solve(divide(proj(ev(U,p**11),B.left,p**11),p**10),D)
    U=plus(U,proj(c,list(zip(*B.right))),p**8)
    tail=ev(U,MOD)
    G=unpack(proj(divide(proj(tail,B.left,MOD),p**11),D.left,p),18)
    E=r.unit(18,17)
    assert G[E]==(7,0,0,0,0)
    assert all(not any(w[2:]) and (not e[17] or e==E)
               and (sum(e)<=1 or not w[1]) for e,w in G.items())
    enc=lambda e:sum(t<<(6*j) for j,t in enumerate(e))
    assert tail[2]=={enc(e):p**11*w[1] for e,w in G.items() if w[1]}
    assert not any(tail[3:])
    c=G.get((0,)*18,(0,)*5)[1]
    L=tuple(G.get(r.unit(18,i),(0,)*5)[1] for i in range(18))
    if ab==(6,2):
        assert c==0 and not any(L)
    else:
        assert any(L)
    A=(7,8,6,5,9,9,7,4)+(0,)*10
    B0=(9,10,6,10,9,9,7,1)+(0,)*10
    a,b=ab
    assert L==tuple(((a+4*b-3)*u+(a+b+3)*v)%p for u,v in zip(A,B0))
    if cert16:
        def delta(U1):
            return plus(ev(U1,MOD),tail,-1)
        def W(f):
            return proj(proj(f,B.left,MOD),D.left,MOD)
        Vz=substitute(V,zz)
        for i in range(4):
            ei=tuple({0:1} if j==i else {} for j in range(4))
            l=zz[:chi]+plus(zz[chi:],ei,p**7)
            U1=plus(plus(U,substitute(V,l),1),Vz,-1)
            assert not any(W(delta(U1)))
        for i in D.pivots:
            ei=tuple({0:c} if c else {} for c in B.right[i])
            f=delta(plus(U,ei,p**9))
            assert proj(divide(proj(f,B.left,MOD),p**11),D.ops,p)==({0:1},)
            assert not any(W(f))
    top16.append((q,ab,tuple(sorted(G.items())),c,L,p**(17-bool(any(L)))))

def check16(a,raw,F):
    assert len(top16)==21
    assert sum(row[-1]*p**23 for row in top16)==31*p**39
    assert r.digest(top16)=="3dca4286edee8c62b60fcdc655287525a181a7c30382d356b97eb1630543a010"
    assert r.digest([(q,ab,c,L,n) for q,ab,_,c,L,n in top16])==(
        "b0a7f157a9d0e6bd66c3b1966f742bbafef5014ee84e20351afb9f6a27269f9e"
    )
    for v,c in [
        ((8375149928879,236657057,44301876,8644515,58580494),6),
        ((20487372974989,7372152897,1380091540,269183651,9077706687),0),
        ((8523073620124,237453963,44454336,8668957,2090563623),0),
    ]:
        _,x=raw(a,v,16)
        f=F(x,p**16)
        assert len(f)==33 and all(z%p**15==0 for z in f) and f[28]==c*p**15
        if not c:
            assert not any(f)
        print("control16",c,r.digest(x))
    print("N16",31*p**39,r.digest(top16))

exec(s)
