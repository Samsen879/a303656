"""Enumerate physical tags, then row-reduce in the actual 1025-prime quotient."""
import ast
from collections import Counter
from hashlib import sha256
from itertools import product
from pathlib import Path
from runpy import run_path
from math import gcd,prod

root=Path(__file__).resolve().parent
pinned=ast.parse((root/'sources/1877/check.py').read_text())
specs=next(ast.literal_eval(n.value) for n in pinned.body
           if isinstance(n,ast.Assign) and ast.unparse(n.targets[0])=='SPECS')
old=run_path(str(root/'independent-order-eleven.py'))
E,S,BASE,exact,power,mul,jacobi,P,rows,mask=(
    old[k] for k in ('E','S','BASE','exact','power','mul','jacobi_direct','P','rows','mask'))
d=gcd(E,S)
def W(z):
    return 100*z**4+36*z*z+5
def add(b,v):
    while v:
        l=(v&-v).bit_length()
        if l not in b:
            b[l]=v
            return True
        v^=b[l]
    return False

tables={}
denominators=[]
raw=[]
for q,block in specs.items():
    assert d%q==0 and d%(q*q) and (S//q)%q
    k=q//2
    readings=[]
    for j,sign in block:
        assert j%q==0 and d%j==0
        # U_r=(eta^(r+1)-eta^(-r-1))/(eta-eta^(-1));
        # its Pell coefficient ratio gives U_r(X_j) directly.
        num=exact((k+1)*j)[1]+sign*exact(k*j)[1]
        D,rem=divmod(num,exact(j)[1])
        assert not rem and D>0 and gcd(D,10)==1
        assert power(BASE,j*q,D) in ((1,0),(D-1,0))
        signs=[]
        for r in range(k+1):
            a=r*pow(j//q,-1,q)%q
            b=min(a,q-a)
            u,z=power(BASE,j*b,D)
            assert gcd(W(z),D)==1
            signs.append(jacobi(W(z),D))
        raw.append(sum((x<0)<<r for r,x in enumerate(signs)).to_bytes(2,'little'))
        denominators.append((q,j,D))
        readings.append(signs)
    tables[q]=[sum((z[r]<0)<<i for i,z in enumerate(readings)) for r in range(k+1)]
    pivs={}
    for v in tables[q][1:]:
        assert add(pivs,v^tables[q][0])
    assert len(pivs)==k
    print('phase family',q,'difference rank',len(pivs),flush=True)
assert sha256(b''.join(raw)).hexdigest()=='5354ec4694f1758659221c4685c13aec201fc864f53310be42b870a5b527d563'

def label(t):
    return tuple(min(a,q-a) for q in tables if (a:=((E//q)+(S//q)*t)%q)>=0)
def fingerprint(lab):
    a=0
    shift=0
    for q,v in zip(tables,lab):
        a|=tables[q][v]<<shift
        shift+=q//2
    return a

period=prod(tables)
tmap={}
for t in range(period):
    tmap.setdefault(label(t),t)
fps={l:fingerprint(l) for l in tmap}
assert period==94829 and len(fps)==len(set(fps.values()))==7680
e0=(0,)*4
labels=[e0]+[tuple(r if i==j else 0 for i in range(4))
             for j,q in enumerate(tables) for r in range(1,q//2+1)]
assert len(labels)==39
piv={}
for l in labels:
    assert add(piv,1|(fps[l]<<1))
assert len(piv)==39
# Read all modular denominators at the literal frozen origin class and
# at each q singleton selected by exhaustive CRT, independent of its table.
i=0
shift=0
for index,(q,block) in enumerate(specs.items()):
    for j,sign in block:
        q0,j0,D=denominators[i]
        assert (q,j)==(q0,j0)
        for r in range(q//2+1):
            l=tuple(r if k==index else 0 for k in range(4))
            t=tmap[l]
            n=(E+S*t)%(2*q*j)
            obs=jacobi(W(power(BASE,n,D)[1]),D)
            assert (1 if (fps[l]>>(shift+i-sum(x//2 for x in list(tables)[:index])))&1==0 else -1)==obs
        i+=1
    shift+=q//2

# Old prime rows are themselves independent, and the old target is
# independent of them. Append actual new prime Jacobi columns and test
# independence after adjoining all 39 sampled target vectors.
width=3251
B={}
for p,row in zip(P[1:],rows[1:]):
    bits=0
    for i,(_,_,D) in enumerate(denominators):
        s=pow(D%p,(p-1)//2,p)
        assert s in (1,p-1)
        bits|=(s==p-1)<<i
    assert add(B,row|(bits<<width))
assert len(B)==1025
for l in labels:
    assert add(B,rows[0]|(fps[l]<<width))
assert len(B)==1064

def reduce(v):
    for k,w in sorted(B0.items()):
        if v>>(k-1)&1:
            v^=w
    return v
# The new rows leave the old low-pivot span injective, so their nonzero
# difference coordinates cannot be masked by a small-side combination.
B0=dict(sorted(B.items())[:1025])
assert all(k<=width for k in B0)
# Build the small basis alone, avoiding the late inserted target pivot.
B0={}
for v in rows[1:]:
    assert add(B0,v)
assert reduce(rows[0])!=0
assert len(set(reduce(rows[0])|(v<<width) for v in fps.values()))==7680
print('actual tags',len(fps),'unconditional rank',len(piv),
      'small rank',len(B0),'extended quotient rank',len(B)-len(B0),flush=True)
