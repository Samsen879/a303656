from pathlib import Path
root=Path(__file__).resolve().parent
src=root.parent/"a303656-second-ordinary/frozen-1257/source17.py"
from hashlib import sha256
assert sha256(src.read_bytes()).hexdigest()==(
    "96dd3134e583a8f1562da74a92ccfed4672ab8a7c11adf0758fe37eed4cfdc31")
for line in (src.parent/"SHA256SUMS").read_text().splitlines():
    h,name=line.split("  ",1)
    if name.startswith("frozen/"):
        assert sha256((src.parent/name).read_bytes()).hexdigest()==h,name
code=src.read_text().split("entries=[literal_eval",1)[0]
for old,new in [
    ("motion_text=sys.stdin.read()","motion_text=''"),
    ("m=p**17","m=p**19"),("raw(alpha,v,17)","raw(alpha,v,19)"),
    ("range(6),repeat=5) if sum(e)<=5","range(7),repeat=5) if sum(e)<=6"),
    ("falling(k) for k in range(6)","falling(k) for k in range(7)"),
    ("len(C)==252","len(C)==462"),
    ("fb24e986d3cccf9cd18d4fc423d73a608c7a97fc3aa7502abb5037ba4253c716",
     "cd470f736bafa274245132e7004f54a6c077f4f8229b15ecd2a087edfb163854"),
]:
    assert code.count(old)==1
    code=code.replace(old,new)
env={"__file__":str(src)}
exec(compile(code,str(src),"exec"),env)
globals().update({n:env[n] for n in (
    "p","m","C","X","A","N","out","original","product","polyadd",
    "polymul","comp","sha256","prod")})

def units(n):
    return [tuple(int(i==j) for i in range(n)) for j in range(n)]
def div(f,k):
    assert all(c%p**k==0 for c in f.values()),(k,f)
    return {e:c//p**k for e,c in f.items()}
def key(v):
    return tuple(t%p**4 for t in v)
def value(f,z,q):
    return sum(c*prod(a**b for a,b in zip(z,e)) for e,c in f.items())%q
d0,d1=(64,2,74,6,33),(7,0,4,9,0)
E=units(7);O=(0,)*7
P5=units(5);Z=(0,)*5
one={Z:1}
def run(s,v):
    assert key(v)==key(A[s])
    assert not any(c%p**16 for c in out(v,True)[2])
    subs=[{O:(t-o)//p,E[0]:p*u,E[1]:p*p*w,E[j+2]:p**3}
          for j,(t,o,u,w) in enumerate(zip(v,X,d0,d1))]
    P=[comp({e:c[j] for e,c in C.items() if c[j]},subs,m) for j in range(6)]
    rows=[P[0],polyadd((1,P[1]),(-6*p,P[0]),mod=m),*P[2:]]
    H=[div(rows[0],9),div(rows[1],11)]
    lead=[{e:c%p for e,c in f.items() if c%p} for f in H]
    assert lead==[{e:c for e,c in zip(E,(0,0,5,5,3,7,10)) if c},
                  {e:c for e,c in zip(E,(2,7,6,6,8,4,8)) if c}]
    def heads(depth,I,J,t):
        q=p**depth
        R,S=[[f.get(e,0)%q for e in E[2:]] for f in H]
        high=[{e:c%q for e,c in f.items() if e not in E and c%q} for f in H]
        inv=pow(R[0]*S[4]-R[4]*S[0],-1,q)
        def solve(a,b):
            return (polyadd((inv*S[4],a),(-inv*R[4],b),mod=q),
                    polyadd((-inv*S[0],a),(inv*R[0],b),mod=q))
        rhs=[polyadd((-f.get(E[0],0),I),(-f.get(E[1],0),J),
                     *[(-r[j],t[j-1]) for j in (1,2,3)],mod=q)
             for r,f in zip((R,S),H)]
        l,w=solve(*rhs)
        z=[I,J,l,*t,w]
        for _ in range(depth-1):
            l,w=solve(*[polyadd((1,f),(-1,comp(g,z,q)),mod=q)
                        for f,g in zip(rhs,high)])
            z=[I,J,l,*t,w]
        assert all(not comp(f,z,q) for f in H)
        return z
    Wt=(14,15,16,16)
    tail=[div(rows[j],w) for j,w in enumerate(Wt,2)]
    def gate(z,level):
        return [div(comp(f,z,p**(level-w)),level-1-w)
                for f,w in zip(tail,Wt)]
    I,J,a,b,h=({e:1} for e in P5)
    q=p**5
    base_g=polyadd((7,I),(5,J),(1,a),(1,b),(2,h),mod=p)
    assert comp(tail[0],heads(1,I,J,[a,b,h]),p)==polyadd(
        (4,polymul(base_g,base_g,p)),mod=p)
    def section(I,J,a,b,h):
        return [a,polyadd((-7,I),(-5,J),(-1,a),(-2,b),(p,h),mod=q),b]
    [F17,g1,g2,g3]=gate(heads(5,I,J,section(I,J,a,b,h)),17)
    assert not(g1 or g2 or g3)
    L={e[:-1]+(0,):c*pow(4,-1,p)%p for e,c in F17.items() if e[4]==1}
    assert all(sum(e)<=1 for e in L)
    assert L.get(P5[1])==8 and L.get(P5[2])==1 and L.get(P5[3])==8
    Y=polyadd((2,h),(1,L),mod=p)
    delta=polyadd((1,F17),(-1,polymul(Y,Y,p)),mod=p)
    s0=(1-delta.get(P5[0],0)*pow(4,-1,p))%p
    W=polyadd((1,I),(9,J),(-s0,one),mod=p)
    assert delta==polyadd((2,polymul(W,W,p)),(4,W),mod=p)
    print("SHIFT",s,s0,"L",L,flush=True)
    K=[]
    for i,j in product(range(p*p),range(p)):
        k=key(t+p*p*a*i+p**3*b*j for t,a,b in zip(v,d0,d1))
        w=(i+9*j-s0)%p
        K.append((k,w,tuple(y for y in range(p) if (y*y+2*w*(w+2))%p==0)))
    ks={u[0] for u in K}
    assert len(ks)==1331 and sum(bool(t) for _,_,t in K)==726
    for w,y in product(range(p),repeat=2):
        if (y*y+2*w*(w+2))%p:
            continue
        J,D,a,b,k=({e:1} for e in P5)
        I=polyadd((w+s0,one),(-9,J),(p,D),mod=q)
        LL=comp(L,[I,J,a,b,{}],q)
        h=polyadd((6*y,one),(-6,LL),(p,k),mod=q)
        t=section(I,J,a,b,h)
        G18=gate(heads(3,I,J,t),18)
        f=G18[0]
        assert G18[1:]==[{},{},{}]
        pivot=4 if y else 2
        slope=f.get(P5[pivot],0)
        assert slope and all(not e[pivot] or e==P5[pivot] for e in f)
        assert (slope==4*y%p) if y else not any(e[4] for e in f)
        vars=[J,D,a,b,k]
        free={e:c for e,c in f.items() if e!=P5[pivot]}
        # Last slot of fresh parameters belongs to the old free k on a double root,
        # except that the solved digit uses a fresh correction. Swap a/k coordinates.
        if y:
            chosen=polyadd((-pow(slope,-1,p),free),(p,k),mod=q)
            h=polyadd((6*y,one),(-6,LL),(p,chosen),mod=q)
        else:
            a=polyadd((-pow(slope,-1,p),free),(p,k),mod=q)
            LL=comp(L,[I,J,a,b,{}],q)
            h=polyadd((6*y,one),(-6,LL),(p,uparam()),mod=q)
        t=section(I,J,a,b,h)
        z=heads(5,I,J,t)
        G19=gate(z,19)
        assert G19==gate(heads(4,I,J,t),19)
        v29=(5+3*w*(w+2)+5*(w+1)*y)%p
        assert v29 and G19[1:]==[{Z:v29},{},{}],(s,w,y,G19[1:])
        assert comp(tail[1],z,p**4)==comp(tail[1],heads(3 if y else 2,I,J,t),p**4)
        if (w,y)==(1,4):
            cand=[l for l in range(p) if value(G19[0],[0,0,0,0,l],p)==0]
            assert len(cand)==1
            vals=[0,0,0,0,cand[0]]
            xx=[value(f,vals,q) for f in z]
            i,j=xx[:2]
            # The computed section is strong enough for every tail row. Lift the two
            # normalized heads the rest of the way before calling the original evaluator.
            for e in range(5,10):
                r=-value(rows[0],xx,m)//p**(9+e)%p
                if e<8:
                    u=-value(rows[1],xx,m)//p**(11+e)%p
                    aa,bb=(8*r-10*u)*6%p,(5*u-6*r)*6%p
                else:
                    aa,bb=9*r%p,0
                xx[2]+=p**e*aa
                xx[6]+=p**e*bb
            vv=tuple(t+p*p*i*a+p**3*j*b+p**4*k for t,a,b,k in zip(v,d0,d1,xx[2:]))
            _,coords,ff=out(vv,True)
            assert [(i,r) for i,r in enumerate(ff) if r]==[(29,10*p**18)]
            F=N["r"].Frame
            Jx=[tuple((a-b)%m//p**18 for a,b in zip(original(
                coords[:i]+(coords[i]+p**18,)+coords[i+1:],m),ff)) for i in range(32)]
            assert F(list(zip(*Jx)),32).rank==27
            assert F(list(zip(*Jx,[c//p**18 for c in ff])),33).rank==28
            print("RAW",s,vv,key(vv),sha256(repr(coords).encode()).hexdigest(),flush=True)
    print("TRANSPORT",s,sha256(repr(sorted(K)).encode()).hexdigest(),flush=True)
    return ks

def uparam():
    return {P5[2]:1}
anchors=[
(1378216835134,389286931,72695256,14234982,439800993),
(2077813209072,230683475,43077910,8435562,421899648),
(2967380091573,347824862,64952598,12716531,1098776310),
(291235491092, 97419795, 18172491, 3540727, 682180570),
(711787638437, 283631249, 52966470, 10365358, 733762749),
(1410631524265, 170440787, 31826021, 6235496, 2262480742),
(2679650256950, 275163581, 51384648, 10057512, 16268444),
(2462948565040, 316840898, 59169249, 11575567, 53525070),
(1982004868631, 241189234, 45040266, 8814457, 285506996),
(2216705716100, 349958268, 65350908, 12792200, 1989875728),
(1308277962075, 93545672, 17467160, 3422554, 811482138),
]
seen=set()
for s,v in enumerate(anchors):
    ks=run(s,v)
    assert not seen&ks
    assert [i for i,v in enumerate(A) if key(v) in ks]==[s]
    seen|=ks
assert len(seen)==14641
print("UNION",len(seen),sha256(repr(sorted(seen)).encode()).hexdigest(),flush=True)
