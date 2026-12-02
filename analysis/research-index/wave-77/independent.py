from ast import literal_eval
from collections import Counter
from hashlib import sha256
from itertools import product
from math import isqrt
from pathlib import Path
from runpy import run_path
import re

root=Path(__file__).resolve().parent
p=11
v0=(2417842081807,41258171,7671102,1491850,529727313)
d0=(64,2,74,6,33)
d1=(7,0,4,9,0)
assert (d0[0]*d1[1]-d0[1]*d1[0])%p
def key(i,j):
    return tuple((x+p*p*i*a+p**3*j*b)%p**4 for x,a,b in zip(v0,d0,d1))

ij=tuple(product(range(121),range(11)))
assert len({key(i,j) for i,j in ij})==1331
cols=((41,9),(88,0),(73,3),(114,0),(63,5))
decompositions=Counter((sum(d*c[0] for d,c in zip(ds,cols))%121,
                        sum(d*c[1] for d,c in zip(ds,cols))%11)
                        for ds in product(range(11),repeat=5))
assert set(decompositions)==set(ij) and sum(decompositions.values())==11**5
nodes=Counter((i,j) for i,j in product(range(5),repeat=2) for z in product(range(4),repeat=5)
              if 4*i+5*j+6*sum(z)<=18)
assert sum(nodes.values())==128

rows=[]
for i,j in ij:
    u=(9+i-2*j)%p
    assert u==(9-2*(j-6*i))%p
    c=2*(u*u-1)
    ys=tuple(y for y in range(p) if (y*y+c)%p==0)
    assert all((4+7*c+5*u*y)%p for y in ys)
    rows.append((i,j,key(i,j),ys))
assert Counter(len(r[-1]) for r in rows)=={0:605,1:242,2:484}
assert sha256(repr(rows).encode()).hexdigest()=="c800426791f9f4cb22d05735f21d8b9e7c7c1c5bebd4739770cd220a916fa2bd"
assert [1331*p**37,1210*p**39,1210*p**41]==[p**40,10*p**41,10*p**43]

old_native=root/"sources/prior/1189-zero-9.stdout"
assert sha256(old_native.read_bytes()).hexdigest()=="23628dfd0e74ccb8b2dfe0fd39b0eb926cb3417902e25b7a53af8575bfdb0935"
fit,=[literal_eval(line[4:]) for line in old_native.read_text().splitlines() if line.startswith("FIT ")]
assert fit[0]=="188cc9d9d9ebe5914968ccee5ed25711aa604321b49095474631ff806267c4d0" and fit[4]==(9,5)
upstream=root/"sources/1324/root-replay.txt"
assert (root/"receipts/frozen-1324.stdout").read_bytes()==upstream.read_bytes()
base=root/"sources/1324/a303656-k59-fixed-key/verify17.py"
ns=run_path(str(base))
raw,alpha,ev=ns["raw"],ns["a"],ns["e"]
controls={}
for line in upstream.read_text().splitlines():
    if not line.startswith("RAW19"):
        continue
    m=re.fullmatch(r"RAW19 (\d+) (\d+) (\d+) (\d+) (\(.*\)) (\[.*\]) ([a-f0-9]+)",line)
    assert m
    I,J,y,k=map(int,m.groups()[:4])
    v=literal_eval(m[5])
    residual=literal_eval(m[6])
    assert tuple(x%p**4 for x in v)==key(I,J)
    for depth in (16,17,18,19):
        _,node=raw(alpha,v,depth)
        f=tuple(ev["original"](node,p**depth))
        assert f==ev["F"](node,p**depth)
        if depth<19:
            assert not any(f)
        else:
            assert all(x%p**18==0 for x in f)
            assert [(j,x//p**18) for j,x in enumerate(f) if x]==residual
            assert sha256(repr(node).encode()).hexdigest()==m[7]
    controls[I,J,y,k]=residual
assert len(controls)==8
addr=(root/"receipts/native-address-retry.stdout").read_text().splitlines()
assert "NATIVE-MOTION (21, 1, 0, 9, 0, 0, 0, 0, 0, 0, 0) (9, 5) [(41, 9), (88, 0), (73, 3), (114, 0), (63, 5)] (0, 0) 1331" in addr
assert f"NATIVE-ROOT-COUNT {p**40} 5ff56f18d9fb9e7325228eeb5b60f6c88f2d4f867baaea2745b398de5945490a" in addr

print("K59 footprint",Counter(len(r[-1]) for r in rows),"representative_orig_layers",len(controls)*4,
      "native_digit_counts_min_max",(min(decompositions.values()),max(decompositions.values())))

def factor(m):
    d={}
    for r in range(2,isqrt(m)+1):
        if r*r>m:
            break
        while m%r==0:
            m//=r
            d[r]=d.get(r,0)+1
    if m>1:
        d[m]=1
    return d

tags=(3206,62174)
diff=(tags[1]-tags[0])//9
assert diff==6552
for X,n,expected in ((2**24,17624315,[(False,True),(True,True)]),
                      (2**37,171377602643,[(False,True),(False,True)])):
    Y=isqrt(X)//4
    result=[]
    for s in tags:
        f=factor((n-s)//9)
        odd=[r for r,e in f.items() if r<=Y and r%4==3 and e%2]
        result.append((not odd,all(f[r]>=3 for r in odd)))
    assert result==expected

# The same-prime overlap is genuinely possible for a different pair of native labels.
q=11
order=next(j for j in range(1,q**3) if pow(3**6,j,q**3)==1)
assert order==55
s=3**4+5**5
t=3**(4+6*order)+5**5
h=(t-s)//9
assert h%q**3==0 and all((3**(4+6*i)+5**5-s)%q**3 for i in range(1,order))
# Derive actual CRT endpoints. These are valuation marks, not full-gate claims.
Q=1512
a=next(i for i in range(11,Q,216) if i%7==2)
x=3**(2*(4+6*(order+1)))
mark=next(r for r in range(1,11) if (r-h//q**3)%11)
Resid=s+9*q**3*mark
mod=q**4
Resid += mod*((a-Resid)*pow(mod,-1,Q)%Q)
width=mod*Q
N=x+1+(Resid-x-1)%width
assert x<N<=2*x and (N%216,N%7)==(11,2)
assert all((N-a0)%(9*q**3)==0 and (N-a0)%(9*q**4)!=0 for a0 in (s,t))
assert all(diff%r**3 for r in (11,19))
print("valuation overlap controls", "published shift",diff,"same_prime_order",order,
      "two exact exponent-three marks PASS")
