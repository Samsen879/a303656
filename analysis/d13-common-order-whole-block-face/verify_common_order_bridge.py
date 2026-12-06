#!/usr/bin/env python3
"""Replay from the two preceding immutable archives; Python standard library."""
from ast import literal_eval
from bisect import bisect_left,bisect_right
from collections import Counter
from hashlib import sha256
from itertools import product
from math import gcd,isqrt,prod
from pathlib import Path
from zipfile import ZipFile
import json
import sys

def archive(path,pin):
    path=Path(path)
    assert sha256(path.read_bytes()).hexdigest()==pin
    return ZipFile(path)

def hexdigest(x):
    return sha256(format(x,'x').encode()).hexdigest()

old=archive(sys.argv[1],"c686c22548706a5d53181d3f872c4e4558633696e5c46bac7bc1a76e72b8d88d")
inv=archive(sys.argv[2],"8f55ecc4f4918dd58c170077f5e61442e8c028e9904e857fcc20eb07ac4f87b2")
raw=old.read("axes.json")
assert sha256(raw).hexdigest()=="9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88"
scope={"fixtures":json.loads(raw)}
source=old.read("verify_top_layer.py").decode()
exec("from hashlib import sha256\nfrom math import gcd,isqrt,prod\n"+
     source[source.index("B, C ="):source.index('if "case"')],scope)
case=old.read("bridge_case.json")
assert sha256(case).hexdigest()=="a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6"
records=scope["records"]
assert [r[-1] for r in records]==[1694572635,337744603]
K,lo,hi,sigma=scope["source_data"](json.loads(case),records[0])
old_shallow=int(json.loads(old.read("shallow_case.json"))["rk"],16)
N0,C2,D3,g,A=[scope[s] for s in ("N0","C2","D3","g","A")]
assert lo<K<K+2**7627<hi and K%96==73
assert lo<old_shallow<hi and gcd(C2,old_shallow)==289 and N0%old_shallow
assert hexdigest(N0%old_shallow)=="3dc40b9585e8e83a17c4f800b8791395be4385f65ff1a165b987203d531230a2"
for k in (K,old_shallow):
    assert all(F%27==9 for F in scope["reading"](sigma,k))

raw=inv.read("compact_stock.txt")
assert sha256(raw).hexdigest()=="5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6"
stock=[(int(z,16),e) for z,e in literal_eval(raw.decode())]
f=[p**e for p,e in stock]
assert len(f)==37 and prod(f)==N0
assert all(gcd(f[i],f[j])==1 for i in range(37) for j in range(i))
assert all(C2%x==0 or D3%x==0 for x in f)
top=(6,11,13,26,32,33,36)
assert tuple(i for i,x in enumerate(f) if D3%x==0)==top
W=f[36]
T=prod(f[i] for i in top[:-1])
n=C2*T
MOD=139536
assert D3==T*W and hi<W and N0==n*W
assert scope["phi3"](MOD)%W==0 and gcd(MOD,W)==1 and W%MOD==1
assert gcd(T,W)==1
assert gcd(records[0][2],D3)==f[6]*f[32]*f[33]
assert gcd(C2,old_shallow)==289 and C2%305 and C2%289==0

def ceil(x,y):
    return (x+y-1)//y

cut=ceil(lo,T)
assert cut.bit_length()==29364
assert hexdigest(cut)=="1399ec7c5f30cd330091b11c2831b864e448e3ac513dda5e5692a606842e8db7"
assert (W.bit_length(),T.bit_length())==(65710,8011)
assert (ceil(lo*f[35],n).bit_length(),ceil(lo*f[34]*f[35],n).bit_length())==(14416,21719)

M17=(17,17**2,17**3)
M19=19
sq17={x*x%17 for x in range(17)}
sq19={x*x%19 for x in range(19)}
assert n%17**3==289 and (g%17,A%17,sigma%17)==(9,8,9)
assert (sigma+52*A)%17**3==289
assert gcd(n,19)==1 and (sigma%19,(sigma+52*A)%19)==(8,8)
def read17(j,x):
    y=(n//289)*pow(x,-1,17)%17
    if j==1:
        return (1-(g*x-13*y)**2)%17 in sq17
    r=g*x if j==0 else -13*y
    return ((sigma-r*r)%17 in sq17
            and (sigma+52*A-r*r)%17 in sq17)

def read19(z):
    r=g*z-13*n*pow(z,-1,19)
    return ((sigma-r*r)%19 in sq19
            and (sigma+52*A-r*r)%19 in sq19)

tab17=tuple(tuple(x for x in range(1,17) if read17(j,x)) for j in range(3))
tab19=tuple(x for x in range(1,19) if read19(x))
assert tab17==((1,2,6,7,10,11,15,16),
               (1,2,3,4,8,9,13,14,15,16),
               (4,6,7,8,9,10,11,13))
assert tab19==(1,2,5,6,7,8,9,10,11,12,13,14,17,18)
assert all((1-(9*x-13*pow(x,-1,17))**2)%17 for x in range(1,17))

def projected(c,h):
    j=2 if c%289==0 else (1 if c%17==0 else 0)
    return read17(j,c//17**j*h%17),read19(c*h%19)

def direct(c,h,w):
    assert C2%c==T%h==W%w==0
    k=c*h*w
    d=N0//k
    assert d*k==N0
    R=g*k-13*d
    L=sigma-R*R
    M=L+52*A
    if c%17==0 and c%289:
        assert M%289==0 and L%17==9
        a=M//289%17 in sq17
    else:
        a=L%17 in sq17 and M%17 in sq17
    return a,L%19 in sq19 and M%19 in sq19

projection_controls=set()
for c in (1,17,289):
    for es in product((0,1),repeat=6):
        h=prod(f[i] for i,e in zip(top,es) if e)
        gate=projected(c,h)
        assert gate==direct(c,h,1)==direct(c,h,W)
        projection_controls.add((c,gate))
assert projected(289,T)==(False,False)
assert projected(289,T//1155169)==(True,True)
assert len(projection_controls)>=9

# The original highest-order divisor complementary to the component in k.
def w_bounds(c,m):
    L,H=ceil(lo*m,c*T),min(W,hi*m//(c*T))
    return 1+MOD*ceil(L-1,MOD),1+MOD*((H-1)//MOD)
m_min=1155169
seen=[m for m in range(1,m_min+1,864) if T%m==0]
assert seen==[1,16417,m_min]
assert [m for m in seen if all(projected(289,T//m))]==[m_min]
wl,wh=w_bounds(289,m_min)[0],w_bounds(289,T)[1]
assert (wl.bit_length(),wh.bit_length(),ceil(W,wh).bit_length(),(W//wl).bit_length())==(29376,37366,28344,36334)
assert (hexdigest(wl),hexdigest(wh))==(
    "5abbad2de8223dee0f2e29eb2683f41f5f5a59b6229012c37f3b82ded5e9c39a",
    "b60e6bcf60962696f9b9440be210f5e0ba479c9a5a277e281e1cb622f0ceca2d")
edge=w_bounds(289,m_min)[1]
m_cap=289*T*edge//lo
assert m_cap==1180012
assert [i for i in range(1,m_cap+1,864) if T%i==0]==seen
assert (edge-wl+1).bit_length()==29370
assert ((edge-wl)//MOD+1).bit_length()==29353
assert hexdigest(edge)=="668feeb34c4e288a92d8773c1b5bbd902a01fb5e8f61400e06750517825fee83"

# These high and low pieces have a common *prime-order* modulus, even when
# only proper divisors of a piece enter k.
fan=((31,5168),(34,15504),(35,46512),(36,139536))
assert all(scope["phi3"](l)%f[i]==0 and gcd(f[i],l)==1 for i,l in fan)
assert tuple(f[i]%864 for i,l in fan)==(209,1,1,1)
J=prod(f[i] for i,l in fan)
n1=N0//J
assert gcd(n1,J)==1 and J%323==1
assert n1//289%17==n//289%17 and n1%19==n%19
J3=f[34]*f[35]*f[36]
assert J3%864==1
crt=scope["crt"]
fan_modulus=864*323
def lanes(u,remove_31):
    allowed=(1,17) if remove_31 else (1,)
    return tuple(crt(r*pow(u,-1,864)%864,864,1,323)[0]
                 for r in (289,305) if r*pow(u,-1,96)%96 in allowed)
for u in range(1,864):
    if u%96 not in (1,17):
        continue
    for remove_31 in (False,True):
        got=lanes(u,remove_31)
        assert len(got)==1+remove_31
        assert all(r%323==1 and u*r%864 in (289,305) for r in got)
print("FAN",tuple(i for i,l in fan),fan_modulus,"lanes",2,1,"first complement cap",m_cap,flush=True)
print("PROJECTION",tab17,tab19,"c289 mmin",m_min,"w-bounds",hexdigest(wl),hexdigest(wh),flush=True)

M=prod(f[:18])
for p,e in stock[:18]:
    assert p%2 and p>2 and all(p%d for d in range(3,isqrt(p)+1,2))

# Deterministic Pocklington certificates for these nine further blocks.
# Each line is n: exponents are all one, and common witness is 2.
proof_rows=(
 (66960241,279001),(669602411,66960241),(8035228933,669602411),
 (26226987237313,8035228933),
 (4192997,55171),(36075741132577,4192997,89),
 (762637039,1609,401),(56227703611393,762637039),
 (2670091735108484737,23993,631,569),
 (1259921027963069,41737,12517),(531361830881617455845869,1259921027963069),
 (1938407959056140478925730113,531361830881617455845869),
 (16383509,32251),(2302159,383693),(301739541567449,16383509,2302159),
 (1981703105982814843334309489,301739541567449),
 (190440683,981653),(52600021106309607127,190440683,26083),
 (4135411976177385910417311937,52600021106309607127),
 (137646199,8923,857),(411614440565621,137646199),
 (73036866319,1033,751),(2490986599034861378063403196359889393,411614440565621,73036866319),
 (60766904630267024548278138793713910203082194253185796129,2490986599034861378063403196359889393),
 (1418632417,8363,31),
 (507451442443788899165240329482668362950054541832902585238747279444641,
  1418632417,530713,6481,769,757,577,97,73,41,37,19),
)
proven={p for p,e in stock[:18]}
for p,*qs in proof_rows:
    for q in qs:
        if q not in proven:
            assert q<1000000 and q>1 and all(q%d for d in range(2,isqrt(q)+1))
            proven.add(q)
    u=prod(qs)
    assert (p-1)%u==0 and u*u>p and len(set(qs))==len(qs)
    assert pow(2,p-1,p)==1 and all(gcd(pow(2,(p-1)//q,p)-1,p)==1 for q in qs)
    proven.add(p)
assert all(f[j] in proven for j in (*range(18,26),27))
print("UNRESOLVED_PARTIAL_INDICES",(26,28,*range(29,37)),flush=True)

big=range(18,36)
block_bits=[x.bit_length() for x in f]
boxes=[]
for mask in range(1<<len(big)):
    js=tuple(i for i in big if (mask>>(i-18))&1)
    bits=sum(block_bits[j] for j in js)
    if bits-len(js)>=hi.bit_length() or bits+M.bit_length()<lo.bit_length():
        continue
    p=prod(f[j] for j in js)
    L,H=ceil(lo,p),min(M,hi//p)
    if L<=H:
        boxes.append((js,p,L,H))
assert len(boxes)==1542

def small_stock(left,right):
    inp=stock[left:right]
    return sorted((prod(p**v for (p,e),v in zip(inp,vs)),vs)
                  for vs in product(*(range(e+1) for p,e in inp)))

left,right=small_stock(0,9),small_stock(9,18)
# Keep the left order of the first independent literal replay for its SHA.
left.sort(key=lambda iv:iv[1])
mods=(256,81,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71)
rows=[(m,g%m,sigma%m,52*A%m,{x*x%m for x in range(m)}) for m in mods]
residues=tuple(i for i in range(864) if i%96 in (1,17) and
               (sigma*i*i-(g*i*i-13*N0)**2)%27==9)
assert residues==(289,305)
ledger=[]
deaths=Counter()
controls={}
for js,p,L,H in boxes:
    complement=N0//p
    v=[0]*8
    for u,us in left:
        lo2,hi2=ceil(L,u),H//u
        for z,zs in right[bisect_left(right,(lo2,)):bisect_right(right,(hi2,(2,)))]:
            small=u*z
            assert L<=small<=H
            k=p*small
            d=complement//small
            assert lo<=k<=hi
            shallow=k%864 in residues
            v[0]+=1
            v[1]+=shallow
            for m,g0,s0,a0,squares in rows:
                r=(g0*(k%m)-13*(d%m))%m
                a=(s0-r*r)%m
                b=(a+a0)%m
                if a not in squares or b not in squares:
                    deaths[m]+=1
                    if m not in controls:
                        controls[m]=(js,us+zs,k%864,a,b,hexdigest(k))
                        assert k*d==N0
                    break
            else:
                L2=sigma-(g*k-13*d)**2
                M2=L2+52*A
                Lpass=isqrt(L2)**2==L2
                Mpass=isqrt(M2)**2==M2
                v[2]+=1
                v[3]+=Lpass
                v[4]+=Mpass
                v[5]+=Lpass and Mpass
                v[6]+=shallow
                v[7]+=shallow and Lpass and Mpass
    ledger.append((js,tuple(v)))
assert [sum(v[i] for _,v in ledger) for i in range(8)]==[58121,6371,0,0,0,0,0,0]
assert sorted(deaths.items())==[(11,5104),(17,1105),(19,539),(23,1155),(29,413),
                               (31,159),(37,45),(41,9),(43,2),(47,2),(53,2),(81,49586)]
assert controls[53][2:]==(305,46,39,"3ed12230f33091dbe59ce6ee1149ccfed0d9e05ffaf30f78376e0edc6f63a379")
receipt=sha256(repr(ledger).encode()).hexdigest()
assert receipt=="6c44473c192a727330422667c93cd182680246db54c08ad9292bed8b15dd3b69"
print("ATOMIC_FULL_BRIDGE",len(boxes),58121,6371,0,receipt)
print("LITERAL_NEGATIVE_CONTROL",controls[53])
