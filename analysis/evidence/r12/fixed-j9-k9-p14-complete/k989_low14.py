# k989_low14.py
import sys
from hashlib import sha256
from pathlib import Path

P, S = map(Path, sys.argv[1:3])
i = int(sys.argv[3])
assert i in (8, 9)
for path, h in {
    P/"k96_low14.py": "bd7237fcdb594fab05de5bdccda58d7b8b1fc11137410cb8a7dcb536a9403464",
    P/"k92_14.py": "4d0b34592eeea25d51acd8d6551216696975e44ef4368af1b2965ee18bdba789",
    P/"read2829.py": "ba2405059d1a869adbf78a7d830a66d52da686fa7cea3d0d3755bb65aaf195a1",
    P/"read15.py": "cf0cf3808a5a28b730760b4abc0167e277b624729bd2d69019c682ec0b1b9168",
    S/"thirteenth.py": "f80d1282da8164e0d910abbdc9f848d76318236eef9ae2f8edab30407a6e8916",
    S/"fourteenth.py": "37a7a6eb0d6f22ca90677c4a603331df4236eda91382b90b7d312406211cf697",
}.items():
    assert sha256(path.read_bytes()).hexdigest() == h, path

base = ((259,153,24,4,9),(0,0,4),(7,21,0,0,4),
        (7,7,0,0,0,0),(6,3,0,0),(3,10,0,0,0,0,0))
if i == 8:
    anc = ((514,283,49,9,9),(10,0,8),(109,80,10,0,8),
           (7,0,0,0,0,0),(4,8,0,0),(6,8,0,0,0,0,0))
    addr = "(idx,1)+(0,)*8"
    live, dead, piv, scale = 5,6,1,9
    L, H, A = (0,1,2,8,9),(3,3,6,9),(4,1,0,1)
    W = {1:6,262144:2,16777216:10}
    old = "af59119fc881777a1dacf1e6b7b6eb087e1d6125b04594e037858422070ffc1b"
    total = "a3b8a42a0d0ae2a5923b193465a2c25ec982759c518db57d316bee91f3a223d4"
    nodes = "90ba35ddb9528bbbc9230ebee72859eb1e16520700a3f800744acc32c9f4c876"
else:
    anc = ((361,205,34,6,9),(4,0,10),(50,60,4,0,10),
           (4,9,0,0,0,0),(2,9,0,0),(10,3,0,0,0,0,0))
    addr = "(idx,0,(10+5*idx)%p)+(0,)*7"
    live, dead, piv, scale = 0,10,0,5
    L, H, A = (1,5,6,9,4),(1,5,2,1),(9,8,9,1)
    W = {4096:2,262144:1,16777216:6}
    old = "3c3de15bafaffeb5e6e7f4e24e1b44c8060defdaf6570ac5939f96e28affd3d2"
    total = "f2c3834172613f31f09f162a1bb98c5d80b049cb6cfb07e35eb0fd74b4e56f22"
    nodes = "1bf63b8616ac0ee14e987cb54df1d201bf72760a0ea2a86df7ee0af19eb761b7"

src = (P/"k96_low14.py").read_text()
def change(a,b):
    global src
    assert a in src, a
    src = src.replace(a,b)

for a,b in zip(base,anc):
    change(str(a).replace(" ",""), str(b).replace(" ",""))
for a,b in [
    ("if idx==1 else", f"if idx=={live} else"),
    ("assert i==6", f"assert i=={i}"),
    ("a2336aa7594c870d57fef09b75e8396cee0ef8a8c487669ff8ea64086c8d74bf",old),
    ("411a20909abc5bc8f0dc3eaed24fe33ddd7c2fec205950b90017fc42e968a60b",total),
    ("b58c93f9f6c704126850ae18b114111db5700df611b7ba31a1367071bac5edb7",nodes),
]:
    change(a,b)

law = r'''
LABELS=[]
def source_gate(G,q,s,m):
    packed=lambda e:sum(k<<(6*j) for j,k in enumerate(e))
    R=[{packed(e):c[j] for e,c in G.items() if c[j]} for j in range(6)]
    assert not any(R[2:])
    tailblocks.append((s,q,m))
    if s!=LIVE:
        assert m==14 and R[1]=={0:DEAD*(s-LIVE)**2%p}
        assert max(map(sum,G))==1
        return 0,(0,)*m
    assert m==15 and max(map(sum,G))==2 and not any(q[3:])
    v=lambda k:1<<(6*k)
    u0,u1,u2=q[:3]
    h=sum(x*y for x,y in zip(HFIT,(1,u0,u1,u2)))%p
    z={0:h,**{v(j):l for j,l in enumerate(L) if l}}
    assert R[1]=={k:BETA2*c%p for k,c in mul(z,z,p).items() if c%p}
    assert L[PIV]==1 and len(L)==5
    x0={0:-h%p,**{v(j):-l%p for j,l in enumerate(L) if j!=PIV and l}}
    T=tuple(x0 if j==PIV else {v(j):1} for j in range(m))
    f={k:c%p for k,c in substitute((R[0],),T)[0].items() if c%p}
    assert all(k==0 or k in [v(j) for j in range(m)] for k in f)
    a=f.get(v(5),0)
    assert a==sum(x*y for x,y in zip(AFIT,(1,u0,u1,u2)))%p
    pair=(a,(u0+2*u1+9*u2)%p)
    assert pair not in pairs
    pairs.add(pair)
    LABELS.append((q[:3],a))
    t=[0]*m
    t[PIV]=-h%p
    if a:
        t[5]=-f.get(0,0)*pow(a,-1,p)%p
    else:
        assert not f
        T=tuple({**x0,v(PIV):1} if j==PIV else {v(j):1} for j in range(m))
        W={k-v(PIV):c%p for k,c in substitute((R[0],),T)[0].items()
           if c%p and (k>>(6*PIV))&63==1}
        assert {k:c for k,c in W.items() if k}==WL
        singular.append(q)
    return p**(13 if a else 14),tuple(t)

'''
change("tailblocks=[]", f'''
LIVE,DEAD,PIV,BETA2={live,dead,piv,scale!r}
L,HFIT,AFIT={L,H,A!r}
WL={W!r}
singular=[]
rep("q0==(idx,(1+4*idx)%p)+(0,)*8","q0=={addr}")
rep("idx==6 and not raw6","idx=={live} and not raw6")
rep("if idx==6:","if idx=={live}:")
rep("len(raw6)==1","len(raw6)==2")
start=src.index("def source_gate(")
stop=src.index("def inspect13(",start)
src=src[:start]+{law!r}+src[stop:]
tailblocks=[]
''')
sys.argv = [str(P/"k96_low14.py"),str(P/"k92_14.py"),
            str(P/"read2829.py"),str(P/"read15.py"),str(S)]
e = {}
exec(compile(src,"<K9(8/9) low-cache>","exec"),e)
p = 11
labels = e["LABELS"]
assert len(e["singular"])==len(set(e["singular"]))==11
rays = [(1,j,k) for j in range(p) for k in range(p)]
rays += [(0,1,k) for k in range(p)] + [(0,0,1)]
def image(d):
    return len({(a,sum(x*y for x,y in zip(q,d))%p) for q,a in labels})
good = {d for d in rays if image(d)==121}
slope, intercept, miss = (4,1,0) if i==8 else (7,6,8)
expected = {(0,1,slope)}
expected |= {(1,v,(intercept+slope*v)%p) for v in range(p) if v!=miss}
assert good==expected
print("TRANSPORT",i,len(labels),len(good),image((1,6,3)),image((1,2,9)))
