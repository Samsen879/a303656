import sys
from pathlib import Path
from hashlib import sha256

b=Path(sys.argv[1]).read_bytes()
assert sha256(b).hexdigest()=="59b983f360f6810e15918351b6e5eb7a1ee2f1dac10dd3362a698e08b345466d"
z=b.decode()
up=[
 ('"MOD = p**13"','"MOD = p**14"'),
 ('nodes((1,)+(2,)*5,16)','nodes((1,)+(2,)*5,17)'),
 ('raw(line(e[0]),e[1:],17)','raw(line(e[0]),e[1:],18)'),
 ('t%p**17 for t in h','t%p**18 for t in h'),
 ('len(C)==4719','len(C)==6006'),
 ('t%p**13 for t in c','t%p**14 for t in c'),
 ('t%p**13 for t in f','t%p**14 for t in f'),
 ('items())%p**12','items())%p**14'),
 ('"%p**12 for j"','"%p**14 for j"'),
 ('raw(a,y,17)[0]','raw(a,y,18)[0]'),
]
def patch(a,b):
    global z
    assert z.count(a)==1,a
    z=z.replace(a,b)

patch('z = z[:i] + "\\nupgrade', 'extra += '+repr(
    "for a0,b0 in "+repr(up)+":\n assert a0 in s,a0\n s=s.replace(a0,b0)\n"
)+'\nz = z[:i] + "\\nupgrade')
patch('"f,x = raw(a,v,17)"','"f,x = raw(a,v,18)"')
patch('if ab in ((1,6),(6,2)): step17','if ab==(6,2): step17')
patch('\n    tail=ev(U,MOD)','\n    tail=ev(U,p**13)')
patch('\n        return proj(proj(f,B.left,MOD),D.left,MOD)\n',
      '\n        return proj(proj(f,B.left,p**13),D.left,p**13)\n')
patch('\n        return plus(ev(U1,MOD),tail,-1)\n',
      '\n        return tuple(add(f,g,-1,p**13) for f,g in zip(ev(U1,p**13),tail))\n')
patch('\n    a=(1,47,9,0)','\n    step18(G,V,U,zz,B,D,chi,ev)\n    a=(1,47,9,0)')

def step18(G,V,U,zz,B,D,chi,ev):
    p,d,m=11,22,11**14
    def enc(e):
        return sum(t<<(6*j) for j,t in enumerate(e))
    def addv(a,b,c=1):
        return tuple(add(s,t,c,m) for s,t in zip(a,b))
    def unit(n,j):
        return tuple({0:1} if i==j else {} for i in range(n))
    def W(f):
        return proj(proj(f,B.left,m),D.left,m)

    E=r.unit(21,20)
    assert G[E]==(7,0,0,0,0)
    assert all((not e[-1] or e==E) and not any(w[2:]) for e,w in G.items())
    R={enc(e):-8*w[0]%p for e,w in G.items() if e!=E and w[0]}
    A=(7,8,6,5,9,9,7,4)
    C=(9,10,6,10,9,9,7,1)
    form=lambda L,c:{0:c,**{1<<(6*j):t for j,t in enumerate(L)}}
    product28=add(mul(form(A,3),form(C,8),p),{0:3},1,p)
    assert {enc(e):w[1] for e,w in G.items() if w[1]}==product28
    eta=tuple({1<<(6*(18+j)):1} for j in range(4))
    rows=[]
    for lam in range(1,p):
        aR=form(tuple(-x%p for x in A[2:]),(lam-3)%p)
        bR=form(tuple(-x%p for x in C[2:]),(8*pow(lam,-1,p)-8)%p)
        t0=add({e:-5*w%p for e,w in aR.items()},bR,4,p)
        t1=add({e:-w%p for e,w in aR.items()},bR,2,p)
        T=(t0,t1)+tuple({1<<(6*j):1} for j in range(18))+({},)
        T=T[:-1]+({e:c%p for e,c in substitute((R,),T)[0].items() if c%p},)
        Z=substitute(zz,T)
        ZZ=Z[:chi]+plus(Z[chi:],eta,p**8)
        Y=addv(substitute(U,T),addv(substitute(V,ZZ),substitute(V,Z),-1))
        c=solve(divide(proj(ev(Y,p**13),B.left,p**13),p**12),D)
        Y=plus(Y,proj(c,list(zip(*B.right))),p**10)
        hi=ev(Y,m)
        assert not any(hi[3:])
        for j in range(4):
            Z1=ZZ[:chi]+plus(ZZ[chi:],unit(4,j),p**9)
            Y1=addv(Y,addv(substitute(V,Z1),substitute(V,ZZ),-1))
            delta=addv(ev(Y1,m),hi,-1)
            assert not any(W(delta)) and not any(delta[3:])
        for j in D.pivots:
            e=tuple({0:t} if t else {} for t in B.right[j])
            delta=addv(ev(plus(Y,e,p**11),m),hi,-1)
            assert proj(divide(proj(delta,B.left,m),p**13),D.ops,p)==({0:1},)
            assert not any(W(delta)) and not any(delta[3:])

        P=unpack(proj(divide(proj(hi,B.left,m),p**13),D.left,p),d)
        e=r.unit(d,d-1)
        assert P[e]==(7,0,0,0,0) and all(not a[-1] or a==e for a in P)
        assert all(not any(c[2:]) for c in P.values())
        H28={a:c[1] for a,c in P.items() if c[1]}
        assert hi[2]=={enc(a):p**13*c for a,c in H28.items()}
        assert max(map(sum,H28))<=2
        hd=[[0]*d for _ in range(d)]
        for a,c in H28.items():
            if sum(a)==2:
                i,j=[i for i,t in enumerate(a) for _ in range(t)]
                hd[i][j]=(hd[i][j]+c)%p
                hd[j][i]=(hd[j][i]+c)%p
        K=r.Frame(hd,d)
        L=tuple(H28.get(r.unit(d,i),0) for i in range(d))
        w=((1,0) if lam in (5,6) else (4,1))+(0,)*20
        slope=sum(a*b for a,b in zip(w,L))%p
        assert not any(sum(a*b for a,b in zip(row,w))%p for row in hd)
        assert (K.rank,slope)==((0 if lam in (5,6) else 1),
                               (4,10,7,10,1,10,1,4,1,7)[lam-1])

        t=r.add((0,)*d,w,-H28.get((0,)*d,0)*pow(slope,-1,p)%p)
        t=r.add(t,e,-8*val(P,t,5)[0]%p)
        assert not any(val(P,t,5))
        def get(t):
            v=r.add((41,32,3,0,5),evalvec(Y,t),p)
            f,x=raw((1,47,9,0),v,18)
            assert len(F(x,p**18))==33 and not any(F(x,p**17))
            assert r.matvec(D.left,r.matvec(B.left,r.divide(f,p**17)))==val(P,t,5)
            return v,f,x

        v,f,x=get(t)
        c=D.solve(r.negative(r.matvec(B.left,r.divide(f,p**17))))
        v=r.shift(v,B.right,c,p**12)
        _,x=raw((1,47,9,0),v,18)
        assert len(F(x,p**18))==33 and not any(F(x,p**18))
        if lam==1:
            vn,_,xn=get((0,)*d)
            print('NEG18',vn,r.digest(xn),
                  [(i,c//p**17) for i,c in enumerate(F(xn,p**18)) if c])
            print('POS18',v,r.digest(x))
        print('LAM',lam,K.rank,slope,flush=True)
        rows.append((lam,tuple(sorted(P.items())),((),(),())))
    h=r.digest(rows)
    assert h=="871990a2dcae546c7fa7a008a26e4c9737775b2e5f54bdda80346039ff8697f3"
    print('ROWS18',h,10*p**43)
    raise SystemExit(0)

sys.argv=sys.argv[1:]
exec(z)
