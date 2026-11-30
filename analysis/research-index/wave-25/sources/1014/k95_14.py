import re
import sys
from pathlib import Path

src=Path(sys.argv[1]).read_text()
sys.argv=sys.argv[1:]

def rep(one,two):
    global src
    assert one in src,one
    src=src.replace(one,two)

for one,two in [
    ("(310,179,29,5,9)","(412,231,39,7,9)"),
    ("(2,0,7)","(6,0,2)"),
    ("(34,35,2,0,7)","(66,41,6,0,2)"),
    ("(10,1,0,0)","(8,8,0,0)"),
    ("(4,6,0,0,0,0,0)","(10,6,0,0,0,0,0)"),
    ("(4+5*idx)%p","(4+2*idx)%p"),
    ("L=(1,10,2,9,3)","L=(1,5,7,4,1)"),
    ("get(1,0)*8%p","get(1,0)*2%p"),
    ("R[1]=={a:9*c%p","R[1]=={a:3*c%p"),
    ("a==(3+2*u+7*v+w)%p","a==(3+7*u+10*v+w)%p"),
    ("h==(3+2*u+6*v+4*w)%p","h==(7*u+9*v+8*w)%p"),
    ("(5+10*a+2*b+3*b*b,8+2*a+10*b*b,8+7*b+b*b)",
     "(8+3*a+5*b+b*b,9+10*a+10*b+b*b,5+a+8*b+5*b*b)"),
    ("((u+3*w)%p,(6+4*u+8*v+4*w)%p,(10+3*u+8*v+3*w)%p)",
     "((10+u+v+9*w)%p,(6*u+6*v+8*w)%p,(4+10*u+8*v+4*w)%p)"),
    ("if idx==0 else","if idx==8 else"),
    ("bb447800e33466e92958568b12c56ac6529bf1912449c4e55c0d68f0027707b6",
     "9f772b291454652b6a8da69ac50c987a04173a1981cbfea3ae44098ba92abaa0"),
    ("70fea54e44506fe59539c918f35ed76e316d29af3075bea39f9e5b3f391d26d9",
     "9ed87a88bcb5a1a6e472a962a13247262bf78d035f9248db1614567c6f6740a4"),
]:
    rep(one,two)
src,n=re.subn(r"(?m)^    if s(?:!=0)?:$", "    if s!=8:",src)
assert n==1
src=src.replace("        assert 7*s**2%p==10*(2*s)**2%p\n","")
rep("R[1]=={0:7*s**2%p}","R[1]=={0:8*(s-8)**2%p}")
rep("    assert all(not any(c[2:]) for c in G.values())",
    "    assert all(not any(c[2:]) for c in G.values()),(s,q)\n"
    "    tailblocks.append((s,q,m))")
tailblocks=[]
exec(compile(src,"<K9(5) frozen six-row gate>","exec"))
assert len(tailblocks)==len(set(tailblocks))==1331
assert Counter(s for s,_,_ in tailblocks)=={s:121 for s in range(p)}
print("TAIL-ZERO",len(tailblocks)*4)

raw,F=build(14)
a=(1,47,9,0)
labels=(1740,1722,1688,1362)
w=(705,-571,-189,55)

def latent(x,M):
    polys=[[c]+list(x[8*j:8*j+8]) for j,c in enumerate(labels)]
    return residual(polys,M,twist=1,full=True)[1][:3]

for i in range(p):
    key=(i,(5-i)%p,(4-4*i)%p,(-3*i)%p,9)
    for v in (key,*(r.add(key,r.unit(5,j),p) for j in range(5))):
        _,x=raw(a,v,4)
        for z in latent(x,p**4):
            assert z[15]%p**3==z[16]%p**4==0

for v,bad in [
    ((639117880,220868813,75354164,9882605,3430381),[(14,3),(15,6)]),
    ((194478685,67153086,22909057,3003909,1042325),[]),
    ((151038552,52177444,17816101,2328135,819080),[]),
]:
    _,x=raw(a,v,14)
    f=F(x,p**14)
    assert len(f)==33 and all(t%p**13==0 for t in f)
    assert [(j,t//p**13) for j,t in enumerate(f) if t]==bad
    y=tuple(t%p**11 for t in x)

    H13=H14=H15=0
    for j,wj in enumerate(w):
        A,L,T=y[8*j+5:8*j+8]
        H13+=wj*(2*A*T+L*L)
        H14+=2*wj*L*T
        H15+=wj*T*T
    assert ((H14-(p+p*p*9)*H13)%p**14,
            (H15-p*p*H13)%p**14)==tuple(f[14:16])

    low=F(y,p**14)
    assert low[30:32]==f[30:32]
    assert F(tuple(t%p**10 for t in x),p**14)[31]==f[31]
    if v[0]==151038552:
        assert low[28]==p**13+p**12 and low[29]==7*p**13
        assert F(tuple(t%p**10 for t in x),p**14)[30]==9*p**13
        assert F(tuple(t%p**9 for t in x),p**14)[31]==6*p**13
        print("LOW11-FAIL",[(j,*divmod(low[j],p**13)) for j in (28,29)])
    print("RAW",v,bad,r.digest(x),x)

