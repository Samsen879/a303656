#!/usr/bin/env python3
"""Exact native D=13 divisor gaps. Dependency: common-order bridge ZIP."""
from ast import literal_eval
from bisect import bisect_left,bisect_right
from collections import Counter
from hashlib import sha256
from io import BytesIO
from itertools import product
from math import gcd,isqrt,prod
from pathlib import Path
from zipfile import ZipFile
import json
import sys

def ih(n):
    return sha256(format(n,'x').encode()).hexdigest()

def pin(raw,expected):
    assert sha256(raw).hexdigest()==expected
    return raw

def unpack(raw):
    return ZipFile(BytesIO(raw))

packet=unpack(pin(Path(sys.argv[1]).read_bytes(),
    "47593b43b9001c0b91a80c76a91ccd1394d0e0c363806c3e520d0c57cd2a545e"))
old=unpack(pin(packet.read("D13_fixed_U_shallow_top_complement.zip"),
    "c686c22548706a5d53181d3f872c4e4558633696e5c46bac7bc1a76e72b8d88d"))
inventory=unpack(pin(packet.read("D13_fixed_U_linked_slopes_13adic.zip"),
    "8f55ecc4f4918dd58c170077f5e61442e8c028e9904e857fcc20eb07ac4f87b2"))
axes=pin(old.read("axes.json"),"9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88")
case=pin(old.read("bridge_case.json"),"a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6")
source=old.read("verify_top_layer.py").decode()
env={"fixtures":json.loads(axes),"sha256":sha256,"gcd":gcd,"isqrt":isqrt,"prod":prod}
# Replay the literal two anchors and source definitions, but not earlier searches.
exec(source[source.index("B, C ="):source.index('if "case"')],env)
assert [r[-1] for r in env["records"]]==[1694572635,337744603]
K,lo,hi,sigma=env["source_data"](json.loads(case),env["records"][0])
g,A,N0,C2,D3=(env[i] for i in ("g","A","N0","C2","D3"))
shallow=int(json.loads(old.read("shallow_case.json"))["rk"],16)
assert K%96==73 and lo<K<K+2**7627<hi and lo<shallow<hi
for k in (K,shallow):
    assert N0%k and all(t%27==9 for t in env["reading"](sigma,k))
assert ih(N0%shallow)=="3dc40b9585e8e83a17c4f800b8791395be4385f65ff1a165b987203d531230a2"
raw=pin(inventory.read("compact_stock.txt"),
        "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6")
q=[(int(p,16),e) for p,e in literal_eval(raw.decode())]
f=[p**e for p,e in q]
assert len(f)==37 and prod(f)==N0 and all(gcd(f[i],f[j])==1 for i in range(37) for j in range(i))
assert q[0]==(17,2) and all(e==1 for p,e in q[1:])
assert tuple(r for r in range(864) if r%96 in (1,17) and
             all(t%27==9 for t in env["reading"](sigma,r)))==(289,305)

def prime_small(n):
    return n==2 or n>2 and n%2==1 and all(n%p for p in range(3,isqrt(n)+1,2))

# Pocklington witnesses for the known pieces below 28. Every listed factor
# is used to exponent one and every witness base is 2.
proof_rows=(
 (66960241,279001),(669602411,66960241),(8035228933,669602411),
 (26226987237313,8035228933),(4192997,55171),(36075741132577,4192997,89),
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
 (8890490056837,262369,53279),(476085742543621351,8890490056837),
 (14282572276308640531,476085742543621351),
 (4551691,1061,13),(2230328591,4551691),(92911028443879,2230328591),
 (439354575872807875488135640535450946467869814072650387452813889,
  14282572276308640531,92911028443879),
 (1418632417,8363,31),
 (507451442443788899165240329482668362950054541832902585238747279444641,
  1418632417,530713,6481,769,757,577,97,73,41,37,19),
)
proven={p for p,e in q[:18] if prime_small(p)}
assert len(proven)==18
for n,*fs in proof_rows:
    for p in fs:
        if p not in proven:
            assert p<1000000 and prime_small(p)
            proven.add(p)
    a=prod(fs)
    assert len(set(fs))==len(fs) and (n-1)%a==0 and a*a>n
    assert pow(2,n-1,n)==1
    assert all(gcd(pow(2,(n-1)//p,n)-1,n)==1 for p in fs)
    proven.add(n)
assert all(p in proven for p,e in q[:28])

orders={28:912,29:2448,30:2736,31:5168,32:7344,33:8208,
        34:15504,35:46512,36:139536}
for i,o in orders.items():
    assert env["phi3"](o)%f[i]==0 and gcd(f[i],o)==1
possible=[]
for o in orders.values():
    for p in range(o+1,16418,o):
        if (prime_small(p) and pow(3,o,p)==1 and
            all(pow(3,o//a,p)!=1 for a in (2,3,17,19) if o%a==0)):
            possible.append(p)
assert min(possible)==16417
CAP=min(possible)**2-1
factor_lists={}
for i,o in orders.items():
    hits=[]
    for p in range(o+1,CAP+1,o):
        if pow(3,o,p)==1 and f[i]%p==0 and prime_small(p):
            assert f[i]%(p*p)!=0
            hits.append(p)
    factor_lists[i]=tuple(hits)
assert factor_lists=={i:{29:(1326817,),33:(2084833,)}.get(i,()) for i in orders}
print("ORDERS_AND_FACTOR_GAP",CAP,factor_lists,flush=True)
assert hi<f[36]

def ceil(a,b):
    return (a+b-1)//b

def prime_products(entries,bound):
    values=[(1,0)]
    for j,(p,e) in enumerate(entries):
        values=[(v*p**i,tag+i*3**j) for v,tag in values for i in range(e+1) if v*p**i<=bound]
    return sorted(values)

def square_wheel():
    mods=(256,81,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71)
    return [(p,g%p,sigma%p,52*A%p,{x*x%p for x in range(p)}) for p in mods]

alpha,beta=1326817,2084833
assert f[29]%alpha==f[33]%beta==0
menus=((1,alpha,f[29]//alpha,f[29]),(1,beta,f[33]//beta,f[33]))
states=[(i,j,menus[0][i]*menus[1][j]) for i,j in product(range(4),repeat=2) if i in (1,2) or j in (1,2)]
big=[i for i in range(18,36) if i not in (29,33)]
SM=prod(f[:18])
Bbits=[x.bit_length() for x in f]
ranges={ (i,j):[] for i,j,_ in states }
for mask in range(1<<len(big)):
    js=tuple(i for bit,i in enumerate(big) if mask>>bit&1)
    b1=sum(Bbits[j] for j in js)
    viable=[(i,j,s) for i,j,s in states if b1+s.bit_length()-len(js)-1<hi.bit_length()
              and b1+s.bit_length()+SM.bit_length()>=lo.bit_length()]
    if not viable:continue
    p0=prod(f[i] for i in js)
    for i,j,s in viable:
        p=p0*s; L,H=ceil(lo,p),min(SM,hi//p)
        if L<=H:
            ranges[i,j].append((mask,p,L,H))
print('boxes',[(key,len(rs)) for key,rs in ranges.items()],flush=True)
def ss(ent):
 return sorted((prod(a**v for (a,e),v in zip(ent,vs)),sum(v*3**i for i,v in enumerate(vs)))
                for vs in product(*(range(e+1) for a,e in ent)))
left,right=ss(q[:9]),ss(q[9:18])
rows=square_wheel()
cc=[]; controls={}; omitted34=Counter()
for key,boxes in ranges.items():
    h=sha256(); cnt=[0,0,0,0]; bad=Counter()
    for mask,p,L,H in boxes:
        E=N0//p; assert E*p==N0
        for a,ac in left:
            for b,bc in right[bisect_left(right,(ceil(L,a),)):bisect_right(right,(H//a,3**9))]:
                s=a*b;k=p*s;d=E//s
                assert lo<=k<=hi
                cnt[0]+=1; cnt[1]+=k%864 in (289,305)
                if not ((mask>>big.index(34))&1): omitted34[key]+=1
                for t,g0,S,A0,rs in rows:
                    R0=(g0*(k%t)-13*(d%t))%t
                    u=(S-R0*R0)%t; v=(u+A0)%t
                    if u not in rs or v not in rs:
                        h.update(f'{mask}:{ac}:{bc}:{t}:{u}:{v}\n'.encode())
                        bad[t]+=1
                        if t not in controls or (k%864 in (289,305) and controls[t][4] not in (289,305)):
                            assert k*d==N0
                            controls[t]=(key,mask,ac,bc,k%864,u,v,ih(k))
                        break
                else:
                    cnt[2]+=1
                    assert d*k==N0
                    a0=sigma-(g*k-13*d)**2;b0=a0+52*A
                    roots=(isqrt(a0),isqrt(b0))
                    ok=(roots[0]*roots[0]==a0,roots[1]*roots[1]==b0)
                    cnt[3]+=all(ok)
                    h.update(f'{mask}:{ac}:{bc}:exact:{int(ok[0])}:{int(ok[1])}\n'.encode())
    row=(key,len(boxes),tuple(cnt),tuple(sorted(bad.items())),h.hexdigest())
    print(row,flush=True);cc.append(row)
totals=[sum(z[2][i] for z in cc) for i in range(4)]
receipt=sha256(repr(cc).encode()).hexdigest()
assert totals==[171652,18959,0,0]
assert receipt=="012add08bd172ea62102bd1bb33437d68470fdbaa0ef2c3add7675631f26320f"
assert controls[max(controls)]==((0,1),61686,9113,9841,689,15,15,
      "9f979df676df3dea0496c1ae74b00e9d10ebe72acb62ec56fa9951d319f1d27d")
print("TERMINAL",totals,receipt,flush=True)
print("LITERAL_DIVISOR_NEGATIVE",max(controls),controls[max(controls)],flush=True)

# Independent complementary join on the subfamily omitting block 34.
rN=N0//(f[36]*f[34])
el,eh=ceil(rN,hi),rN//lo
assert el.bit_length()==eh.bit_length()==192
assert (ih(el),ih(eh))==(
    "d60e31a96c5320f8385fcd6f0af76cee845307d9ab28659f1718922b3649fc96",
    "1ff1f5b400a7c95e98f3a3985131e8e45f420d908b4d38b33fb3c8632bae9755")
aL,aR=prime_products(q[:14],eh//alpha),prime_products(q[14:28],eh//alpha)
sub={}
for exc,key in ((alpha,(2,3)),(beta,(3,2)),(alpha*beta,(2,2))):
    low,high=ceil(el,exc),eh//exc
    count=0
    for a,ac in aL:
        lo2,hi2=ceil(low,a),high//a
        i=bisect_left(aR,(lo2,))
        j=bisect_right(aR,(hi2,3**14))
        count+=max(0,j-i)
    sub[key]=count
assert sub=={(2,3):599,(3,2):597,(2,2):342}
assert sub==dict(omitted34)
print("INDEPENDENT_COMPLEMENT_COUNTS",sub,flush=True)

# A literal shallow negative moving both blocks, from the complementary join.
pL={tag:value for value,tag in aL}
pR={tag:value for value,tag in aR}
e=pL[1772527]*pR[2187]*alpha*beta
k,rem=divmod(rN,e)
d=e*f[34]*f[36]
assert rem==0 and k*d==N0 and lo<=k<=hi and k%864==289
assert gcd(k,f[29])==f[29]//alpha and gcd(k,f[33])==f[33]//beta
assert ih(k)=="336f089d04e633124544e9d7f66e8129ce123da441d248c03413ccb9ad0d0b2e"
R=g*k-13*d
L2,M2=sigma-R*R,sigma-R*R+52*A
for p,_,_,_,squares in rows:
    if L2%p not in squares or M2%p not in squares:
        assert (p,L2%p,M2%p)==(31,11,29)
        break
else:
    raise AssertionError("expected an original square failure")
print("SHALLOW_DOUBLE_SPLIT_NEGATIVE",k%864,31,11,29,ih(k),flush=True)

