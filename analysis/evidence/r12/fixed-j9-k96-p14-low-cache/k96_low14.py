import re
import sys
from pathlib import Path

gate,reader,boot,stack=sys.argv[1:]
reader_text=Path(reader).read_text().split("\nfixtures=[",1)[0]
ns={}
sys.argv=[reader,boot,stack]
exec(compile(reader_text,"<frozen readers>","exec"),ns)
tail=("def short_tail("+
      reader_text.split("\ndef short_tail(",1)[1].split("\ndef read2829(",1)[0])
tail=tail.replace("def short_tail(","def wide_tail(",1)
tail=tail.replace("range(first,31)","range(first,33)")
tail=tail.replace("781 if depth==10 else 767","787 if depth==10 else 773")
exec(tail,ns)
sys.argv=[gate,stack]

src=Path(gate).read_text()
drop=("nodes((1,)+(2,)*5,12)","raw(line(e[0]),e[1:],13)",
      "t%p**13 for t in h","len(C)==1386","t%p**9 for t in c",
      "t%p**9 for t in f","s=s.replace('raw(a,y,13)[0]'")
src="\n".join(line for line in src.split("\n") if not any(x in line for x in drop))

def rep(x,y):
    global src
    assert x in src,x
    src=src.replace(x,y)

for x,y in [
    ("(310,179,29,5,9)","(259,153,24,4,9)"),
    ("(2,0,7)","(0,0,4)"),
    ("(34,35,2,0,7)","(7,21,0,0,4)"),
    ("(1,4,0,0,0,0)","(7,7,0,0,0,0)"),
    ("(10,1,0,0)","(6,3,0,0)"),
    ("(4,6,0,0,0,0,0)","(3,10,0,0,0,0,0)"),
    ("(4+5*idx)%p","(1+4*idx)%p"),
    ("L=(1,10,2,9,3)","L=(1,7,5,2,2)"),
    ("if idx==0 else","if idx==1 else"),
    ("bb447800e33466e92958568b12c56ac6529bf1912449c4e55c0d68f0027707b6",
     "a2336aa7594c870d57fef09b75e8396cee0ef8a8c487669ff8ea64086c8d74bf"),
    ("70fea54e44506fe59539c918f35ed76e316d29af3075bea39f9e5b3f391d26d9",
     "411a20909abc5bc8f0dc3eaed24fe33ddd7c2fec205950b90017fc42e968a60b"),
]:
    rep(x,y)
src,n=re.subn(r"(?m)^    if s(?:!=0)?:$", "    if s!=1:",src)
assert n==1
src=src.replace("        assert 7*s**2%p==10*(2*s)**2%p\n","")
rep("R[1]=={0:7*s**2%p}","R[1]=={0:2*(s-1)**2%p}")
start=src.index("    u,v,w=q[:3]")
stop=src.index("    if not a:",start)
src=src[:start]+"""    assert q[2]==0 and not any(q[4:])
    u,v,w=q[0],q[1],q[3]
    b=(u+6*v)%p
    assert a==(10+4*u+9*v+6*w)%p
    assert h==(6+7*u+3*v+5*w)%p
    assert (a,b) not in pairs
    pairs.add((a,b))
"""+src[stop:]
rep("    assert all(not any(c[2:]) for c in G.values())",
    "    assert all(not any(c[2:]) for c in G.values()),(s,q)\n"
    "    tailblocks.append((s,q,m))")
rep("    assert (a,X)==((1,47,9,0),(259,153,24,4,9))",
    "    assert (a,X)==((1,47,9,0),(259,153,24,4,9))\n"
    "    ev=local_ev(a,X,sys._getframe(1).f_locals['Q'])")

tailblocks=[]
low={}

def local_ev(a,X,Q):
    if low:
        assert low["X"]==X
        return low["ev"]
    p=11
    raw0,F0=ns["raw"],ns["F"]
    select,fc,pi,rs,heads=(ns[k] for k in ("selected","fc","pi","rs","heads"))
    i=X[0]%p
    assert i==6
    _,start=raw0(a,X,3)
    M=p**14
    H=p**3
    f=F0(start,H*H)
    cols=[]
    c0=7*(i+1)
    for k in range(32):
        y=list(start)
        y[k]+=H
        J=tuple((u-t)%(H*H)//H for u,t in zip(F0(y,H*H),f))
        assert ((J[14]-(p+p*p*c0)*J[13])%H,
                (J[15]-p*p*J[13])%H,J[30],J[31])==(0,0,0,0)
        if k in pi:
            cols.append(tuple(J[j] for j in rs))
    n=len(pi)
    B=[list(row)+[int(t==j) for j in range(n)]
       for t,row in enumerate(zip(*cols))]
    for j in range(n):
        k=next(k for k in range(j,n) if B[k][j]%p)
        B[k],B[j]=B[j],B[k]
        c=pow(B[j][j],-1,H)
        B[j]=[c*t%H for t in B[j]]
        for k in range(n):
            if k!=j:
                c=B[k][j]
                B[k]=[(u-c*t)%H for u,t in zip(B[k],B[j])]
    inv=[row[n:] for row in B]

    def physical(v):
        y=list(start)
        for j,h,t in zip(fc,heads,v):
            free=h+p*p*t
            assert (free-y[j])%p**3==0
            y[j]=free%p**11
        for e,b in ((3,6),(6,9),(9,11)):
            q,d=p**e,p**(b-e)
            data,count=select(y,q*d,rs)
            assert count==1116 and all(t%q==0 for t in data.values())
            f=tuple(data[j]//q for j in rs)
            for j,row in zip(pi,inv):
                y[j]+=q*(-sum(c*t for c,t in zip(row,f))%d)
        return tuple(y)

    # Row 31 is stable from p^10 on this literal free-head class.
    for v in (X,*(r.add(X,r.unit(5,j),p) for j in range(5))):
        _,x=raw0(a,v,4)
        polys=[[label]+list(x[8*j:8*j+8])
               for j,label in enumerate((1740,1722,1688,1362))]
        _,latent=ns["residual"](polys,p**4,twist=1,full=True)
        assert all(z[16]==0 for z in latent[:3])

    samples=[]
    def at(v):
        y=physical(v)
        z=tuple(t%p**10 for t in y)
        j,u=ns["prefix"](z)
        assert j==i
        hi=ns["wide_tail"](y,M,10)
        lo=ns["wide_tail"](z,M,10)
        pair=ns["corr"](i,lo,u)
        assert tuple(t%M for t in pair)==tuple(t%M for t in ns["corr"](i,hi,u))
        assert lo[31]==hi[31]

        f13=f14=f15=0
        for s,c in enumerate((705,-571,-189,55)):
            A,L,T=y[8*s+5:8*s+8]
            f13+=c*(2*A*T+L*L)
            f14+=2*c*L*T
            f15+=c*T*T
        r14=f14-(p+p*p*c0)*f13
        r15=f15-p*p*f13
        q=tuple(t%M for t in (r14,r15,*pair,hi[30],lo[31]))
        assert all(t%p**4==0 for t in q)
        z=tuple(t//p**4 for t in q)
        assert tuple(t%p**9 for t in z)==Q(v)
        samples.append((tuple(v),z))
        return z

    ev=taylor(at,X)
    assert len(samples)==len({v for v,z in samples})==126
    h=r.digest(samples)
    assert h=="b58c93f9f6c704126850ae18b114111db5700df611b7ba31a1367071bac5edb7"
    low.update(X=X,ev=ev)
    print("LOW-NODES",len(samples),h,flush=True)
    return ev

exec(compile(src,"<K9(6) low-cache coefficient replay>","exec"))
assert len(tailblocks)==len(set(tailblocks))==1331
assert Counter(s for s,_,_ in tailblocks)=={s:121 for s in range(p)}
print("TAIL-ZERO",4*len(tailblocks))
