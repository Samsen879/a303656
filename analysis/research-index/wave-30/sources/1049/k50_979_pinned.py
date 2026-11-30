import sys
from hashlib import sha256
from pathlib import Path
from collections import Counter

D=Path(sys.argv[1]).resolve()
for name,digest in [
    ("fourteenth.py","37a7a6eb0d6f22ca90677c4a603331df4236eda91382b90b7d312406211cf697"),
    ("thirteenth.py","f80d1282da8164e0d910abbdc9f848d76318236eef9ae2f8edab30407a6e8916"),
]:
    b=(D/name).read_bytes()
    assert sha256(b).hexdigest()==digest
s=b.decode().split("\nh12,h13=",1)[0]

def patch(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)

for old,new in [
    ('"MOD = p**9"', '"MOD = p**10"'),
    ('nodes((1,)+(2,)*5,12)', 'nodes((1,)+(2,)*5,13)'),
    ('raw(line(e[0]),e[1:],13)', 'raw(line(e[0]),e[1:],14)'),
    ('t%p**13 for t in h', 't%p**14 for t in h'),
    ('len(C)==1386', 'len(C)==1848'),
    ('t%p**9 for t in c', 't%p**10 for t in c'),
    ('t%p**9 for t in f', 't%p**10 for t in f'),
    ('items())%p**8', 'items())%p**9'),
    ('"%p**8 for j"', '"%p**9 for j"'),
]:
    patch(old,new)
s=s.replace('raw(a,y,13)[0]', 'raw(a,y,14)[0]')
patch('P=unpack(proj(divide(project(ev(A,MOD),MOD),p**8),H.left,p),d)',
      'P=unpack(proj(divide(project(ev(A,p**9),p**9),p**8),H.left,p),d)')
patch('groups=(2,) if mode=="--probe14" else (1,) if mode=="--thin" else (1,0)','groups=(2,)')
patch('    for j in (range(1) if mode=="--probe14" else range(p)):','    for j in (9,):')
patch('                    zero8(Q,B,v1,raw,F,a,ctl,H2,units,checked8)',
      '                    if v1==(143,84,13,2,5): zero8(Q,B,v1,raw,F,a,ctl,H2,units,checked8)')
patch('    n=0\n    for q,N1,*_ in blocks(gate,d,P,m):\n        n+=p**len(N1)\n        if "+" not in ctl:',
      '    parts=list(blocks(gate,d,P,m))\n    inspect13(a,X,q0,P,parts,V,A,shifted,B,D,H,chi,raw,F,ev,d)\n    n=0\n    for q,N1,*_ in parts:\n        n+=p**len(N1)\n        if "+" not in ctl:')
s=s.replace('    print("controls",g,{k:ctl[k] for k in "+-"},ctl["stats"],flush=True)','    pass')

led13=[]
led14=[]
controls=set()

def slices(PP,parts,d,nnew):
    groups={}
    for q,N,*_ in parts:
        groups.setdefault(tuple(N),[]).append(q)
    for N,qs in groups.items():
        K=[v+(0,)*nnew for v in N]+[r.unit(d+nnew,d+j) for j in range(nnew)]
        q0=qs[0]
        ids=[j for j in range(d) if any(q[j]!=q0[j] for q in qs)]
        J=[r.unit(d+nnew,j) for j in ids]
        shift=6*len(K)
        mask=(1<<shift)-1
        big=restrict(PP,q0+(0,)*nnew,K+J)
        jets=[[(e&mask,tuple((e>>(shift+6*j))&63 for j in range(len(J))),c)
               for e,c in g.items()] for g in big]
        for i,q in enumerate(qs):
            v=tuple(q[j]-q0[j] for j in ids)
            m=p**10
            out=[]
            cache={}
            for rows in jets:
                f={}
                for e,h,c in rows:
                    if h not in cache:
                        f0=1
                        for a,b in zip(v,h):
                            f0=f0*pow(a,b,m)%m
                        cache[h]=f0
                    f[e]=f.get(e,0)+c*cache[h]
                out.append({e:c%m for e,c in f.items() if c%m})
            out=tuple(out)
            if i in (0,len(qs)-1):
                assert out==restrict(PP,q+(0,)*nnew,K)
            yield q,K,out

def inspect13(a,X,q0,P,parts,V,A,old,B,D,H,chi,raw,F,ev,d):
    if not parts:
        return
    assert a==(1,47,9,0)
    f=sys._getframe(1)
    path=[]
    for name,var in (("twelfth","q0"),("eleventh","q0"),
                     ("tenth","w"),("nextblock","z"),("zero8","v")):
        f=f.f_back
        assert f.f_code.co_name==name
        if name=="zero8":
            path.append(f.f_locals["w"])
        path.append(f.f_locals[var])
    anc=tuple(reversed(path))
    if anc[-1]!=(38,0,7,0,0,0,0):
        return
    assert anc==((143,84,13,2,5),(0,0),(70,44,7,0,0),
                 (36,4,0,0,0,0),(9,0,0,0),(38,0,7,0,0,0,0))
    assert q0==((4,5,8,2,9,7,7,9,2,8,5)[q0[1]],q0[1])+(0,)*7
    assert len(parts)==121
    assert (B.rank,D.rank,H.rank,len(H.right))==(0,1,0,4)
    assert B.right==[r.unit(5,j) for j in range(5)]
    assert D.pivots==[0] and D.ops==([2,0,0,0,0,0],)
    assert tuple(map(tuple,D.left))==tuple(r.unit(6,j) for j in range(1,6))
    h=r.digest(tuple(sorted(P.items())))
    signature=(B.rank,D.rank,H.rank,d,max(map(sum,P)),len(parts))
    n=sum(p**len(N) for _,N,*_ in parts)
    assert n==p**10
    led13.append((q0,h,signature,n,p**23))
    assert all(sum((e>>(6*j))&63 for j in range(chi,chi+4))<=1
               for f in V for e in f)
    eta=tuple({1<<(6*(d+j)):1} for j in range(4))
    eta=proj(eta,list(zip(*H.right)))
    zz=old[:chi]+plus(old[chi:],eta,p**4)
    U=plus(plus(A,substitute(V,zz),1),substitute(V,old),-1)

    def project(P,m):
        return proj(proj(P,B.left,m),D.left,m)

    tail=ev(U,p**10)

    def change(Y):
        return plus(ev(Y,p**10),tail,-1)

    dirs=[]
    for j in D.pivots:
        e=tuple({0:c} if c else {} for c in B.right[j])
        df=change(plus(U,e,p**6))
        assert all(c%p**8==0 for f in df for c in f.values())
        assert proj(divide(df,p**8),D.ops,p)==({0:1},)
        assert not any(project(df,p**9))
        dirs.append(df)
        df=change(plus(U,e,p**7))
        assert proj(divide(df,p**9),D.ops,p)==({0:1},)
        assert not any(project(df,p**10))

    for i in range(4):
        e=tuple({0:w} if w else {} for w in H.right[i])
        z=zz[:chi]+plus(zz[chi:],e,p**5)
        delta=plus(substitute(V,z),substitute(V,zz),-1)
        assert all(v%p**6==0 for f in delta for v in f.values())
        df=change(plus(U,delta,1))
        assert all(c%p**8==0 for f in df for c in f.values())
        w=proj(divide(df,p**8),D.ops,p)
        df=plus(df,tuple(mul(g,w[0],p**10) for g in dirs[0]),-1)
        assert all(c%p**9==0 for f in df for c in f.values())
        assert not any(project(df,p**10))

    tab=[]
    bundle=[]
    for q,K,T in slices(tail+dirs[0],parts,d,4):
        q1=q+(0,)*4
        m=len(K)
        uncorrected,df=T[:6],T[6:]
        low=tuple({e:c%p**9 for e,c in f.items() if c%p**9} for f in uncorrected)
        C=solve(divide(low,p**8),D)
        assert all(not f for j,f in enumerate(C) if j not in D.pivots)
        correction=C[D.pivots[0]]
        corrected=plus(uncorrected,tuple(mul(f,correction,p**10) for f in df),1)
        G=unpack(divide(project(corrected,p**10),p**9),m)
        assert max(map(sum,G),default=-1)<p

        def g(e,j):
            return G.get(e,(0,)*5)[j]

        O=(0,)*m
        assert m==12 and all(not any(c[2:]) and (e==O or c[1]==0)
                            for e,c in G.items())
        quad={e:c[0] for e,c in G.items() if sum(e)>=2}
        assert quad and all(sum(e)==2 for e in quad)
        i=next(i for i in range(m) if g(r.add(r.unit(m,i),r.unit(m,i)),0))
        a2=g(r.add(r.unit(m,i),r.unit(m,i)),0)
        J=tuple(1 if j==i else g(r.add(r.unit(m,i),r.unit(m,j)),0)*pow(2*a2,-1,p)%p
                for j in range(m))
        A2={r.add(r.unit(m,i),r.unit(m,j)):a2*J[i]*J[j]*(1+(i!=j))%p
            for i in range(m) for j in range(i,m) if J[i] and J[j]}
        assert quad==A2
        c=g(O,1)
        tab.append((q,c))
        assert g(r.unit(m,8),0)==1 and not J[8]
        if q0[1]==0:
            assert c==(1+3*(q[0]-2*q[4]))%p
        n=0 if c else p**11
        t=r.shift(O,[r.unit(m,8)],(-g(O,0)%p,))

        for positive in (False,True):
            if positive in controls:
                continue
            if positive and n:
                pass
            elif not positive:
                t=next((t for t in r.indices(m,max(map(sum,G),default=0))
                        if any(val(G,t,5))),None)
                if t is None:
                    continue
            else:
                continue
            v=r.add(X,evalvec(U,r.shift(q1,K,t)),p)
            v=r.add(v,B.right[D.pivots[0]],p**7*evalvec((correction,),t)[0])
            f,x=raw(a,v,14)
            assert len(F(x,p**14))==33 and not any(F(x,p**13))
            carry=r.divide(f,p**13)
            assert r.matvec(D.left,carry)==val(G,t,5)
            if positive:
                addv=r.lin(B.right,D.solve(r.negative(carry)),5)
                v=r.add(v,addv,p**8)
                f,x=raw(a,v,14)
                assert not any(F(x,p**14))
            print("RAW90",positive,q,t,v,r.digest(x),carry,x,flush=True)
            controls.add(positive)

        bundle.append((q,r.digest(tuple(sorted(G.items()))),n))

    row=(q0,h,signature,tuple(sorted(Counter(b[-1] for b in bundle).items())),
         sum(t[-1] for t in bundle),r.digest(sorted(bundle)))
    assert Counter(c for _,c in tab)=={j:11 for j in range(11)}
    Af=r.Frame([(1,)+tuple(t%p for t in q) for q,c in tab],12)
    C0=(1,0,2,7,4,4,7,2,0,1,5)[q0[1]]
    form=(C0,3,0,0,0,5) if q0[1]==0 else (C0,3,0,6,0,0)
    assert Af.solve([c for q,c in tab])==form+(0,)*6
    print("CARRY",q0[:2],form,flush=True)
    led14.append(row)
    print("C14",row,flush=True)

sys.argv=["thirteenth.py",*[str(D/f) for f in
    "twelfth.py rankzero_sixth.py rankzero_seventh.py eighth.py ninth.py tenth.py eleventh.py base205".split()]]
patch('exec(mid)', '''mid = mid.replace('        ctl["n10"]+=tenth(Q,X,V,B,D,P,chi,w,N1,raw,F,a,ctl,ev)',
                  '        if z==(70,44,7,0,0) and w==(36,4,0,0,0,0): ctl["n10"]+=tenth(Q,X,V,B,D,P,chi,w,N1,raw,F,a,ctl,ev)')
exec(mid)''')
exec(s)

assert len(led14)==11 and {row[0][1] for row in led14}==set(range(11))
assert sum(row[-2] for row in led14)==p**13
h13=r.digest(sorted(led13))
h14=r.digest(sorted(led14))
assert h13=="2b871f840c3490281511a59cf78d64d6cc1edcb798d98c089139a5a141bfe5f9"
assert h14=="fd6737e20f10db81053a2369da09d39eca2b5e1aff25bdf7f38ec58e4b7ae5f7"
print("TOTAL",p**34,h13,p**36,h14,flush=True)

from fractions import Fraction
from itertools import product

def polyprod(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,j in product(range(len(a)),range(len(b))):
        out[i+j]+=a[i]*b[j]
    return out

def original(x):
    labels=(1740,1722,1688,1362)
    U=[(labels[i],)+x[8*i:8*i+8] for i in range(4)]
    V=[polyprod(u,u) for u in U]
    F=[sum(c*w[j] for c,w in zip((705,-571,-189,55),V)) for j in range(1,17)]
    for i,q in enumerate((405,25,91125),1):
        V[i][0]-=q

    def mix(row):
        return [Fraction(sum(c*V[i+1][j] for i,c in enumerate(row)),-22560)
                for j in range(17)]

    A=mix((100,-120,20))
    B=mix((-728,648,80))
    K=mix((-18100,-6480,2020))
    H=polyprod(A,B)
    H[:17]=[a-b for a,b in zip(H,K)]
    C=[609]
    for j in range(1,17):
        C.append((H[j]-sum(C[i]*C[j-i] for i in range(1,j)))/1218)
    D=polyprod(C,C)
    return F+[H[j]-D[j] for j in range(17,33)]+[x[0]-1]

def reduced(x,M):
    return [q.numerator*pow(q.denominator,-1,M)%M for q in original(x)]

raw,F=build(14)
a=(1,47,9,0)
for name,v in (("K0-", (2542229569,151578797,28490200,5544860,80756)),
               ("K0+", (26775637427,1084704177,203662747,39765112,579881)),
               ("K1-", (115453339,39343825,14105927,1691632,749901))):
    y=raw(a,v,14)[1]
    w=raw(a,r.add(v,r.unit(5,0),p**8),14)[1]
    m=p**14
    q=p**13
    f,g=reduced(y,m),reduced(w,m)
    assert len(f)==len(g)==33 and all(t%q==0 for t in f+g)
    assert tuple(f)==tuple(F(y,m)) and tuple(g)==tuple(F(w,m))
    A=[tuple((u-v)%m//q for u,v in zip(reduced(r.add(y,r.unit(32,j),q),m),f))
       for j in range(32)]
    print(name,r.digest(y),r.digest(w),[(j,t//q) for j,t in enumerate(f) if t],
          [(j,(b-a)%m//q) for j,(a,b) in enumerate(zip(f,g)) if a!=b],
          r.Frame(list(zip(*A)),32).rank,r.Frame(A+[tuple(t//q for t in f)],33).rank)
