from hashlib import sha256
from itertools import product
from math import prod,gcd
from pathlib import Path
import json
import sys

base=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(base/'independent'))
from rebuild import A,C,S,reconstructed
J,K=18445783,32285041
P,Q=956353,5301533
menu=json.loads((base/'chart_audit/menu.json').read_text())['menu']
all_blocks=[(int(row['hex'],16),row['e']) for row in menu]
assert prod(x**a for x,a in all_blocks)==A//C and gcd(J*K,S)==1
m72=[(x,a) for x,a in all_blocks if x not in (2,P,Q,J)]
pos=m72.index((K,1))
m71=m72[:pos]+m72[pos+1:]
assert len(m72)==72 and len(m71)==71

def digits(x,m):
    out=[]
    for p,bound in m:
        a=0
        while x%p==0:
            x//=p
            a+=1
        assert a<=bound
        out.append(a)
    assert x==1
    return bytes(out)

def neighbors(word,m):
    yield word
    ups=[i for i,(a,(_,cap)) in enumerate(zip(word,m)) if a<cap]
    downs=[i for i,a in enumerate(word) if a]
    for i in ups:
        out=bytearray(word);out[i]+=1
        yield bytes(out)
        for j in downs:
            if i!=j:
                out[j]-=1
                yield bytes(out)
                out[j]+=1
    for j in downs:
        out=bytearray(word);out[j]-=1
        yield bytes(out)

parent=set()
joint=set()
for record,(a,*_) in reconstructed():
    body=a//3**record['phase']
    for p in (2,P,Q,J):
        while body%p==0:
            body//=p
    parent.update(neighbors(digits(body,m72),m72))
    if body%K==0:
        body//=K
    joint.update(neighbors(digits(body,m71),m71))
assert len(parent)==13672 and len(joint)==13308

prior={}
for word in parent:
    key=word[:pos]+word[pos+1:]
    assert key in joint
    prior[key]=prior.get(key,0)|(1 if word[pos]==0 else 1<<7)
assert set(prior)==joint
# Independent address layout: each J/K subset pair has eight old special bits.
def marks(js,ks):
    return sum(255<<(8*(8*j+k)) for j,k in product(js,ks))
jm=marks((1,2),(0,7))
km=marks((0,3),range(1,7))
bm=marks((1,2),range(1,7))
full=jm|km|bm
assert full.bit_count()==224
h0,h1,h2=sha256(),sha256(),sha256()
counts=[0,0,0]
old=0
for key in sorted(joint):
    keep=marks((1,2),[k for k in (0,7) if prior[key]>>k&1])
    assert keep&~jm==0
    for h,s in zip((h0,h1,h2),(keep,full,full^keep)):
        h.update(key+s.to_bytes(32,'little'))
    old+=keep.bit_count()
    for i,s in enumerate((jm,km,bm)):
        counts[i]+=(s&~keep).bit_count()
assert old==218752 and counts==[207104,1277568,1277568]
assert (h0.hexdigest(),h1.hexdigest(),h2.hexdigest())==(
    '4c05c167f03988aefd13e94bde95e5d06eaf17e76ab8e86c1ec539fcab30a116',
    '4874c77f46a5c42cb893cd486dc90ebb0daffb62b52ee03bf8babee9d1a66d75',
    '19f803291dc5f60e70e5501ae54d4f64768c73f0d81399901d6f4fdb360d0935')
print('Independent 72-to-71 coordinate inclusion and exact difference',counts)

# Exhaustively derive the dyadic bucket gate without using its parity filter.
for d in range(1,128,2):
    e=25*pow(d,-1,128)%128
    for r in range(1,64,2):
        assert ((4*r*r+64+d*d+e*e)%128==54)==(r*r%32==d**4%32)
    assert (32+d*d+e*e)%128!=54
print('Exact dyadic equality, with the valuation-(2,2) case excluded')
