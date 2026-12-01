import json,hashlib,sys
from pathlib import Path
from math import prod,isqrt
from functools import cache

def exact(a,b):
    q,r=divmod(a,b)
    if r: raise ArithmeticError("inexact division")
    return q

@cache
def cyclo(n):
    # Direct Möbius inversion of the integer powers, independent of recursive cyclotomic division.
    m=n;j=2;fs=[]
    while j*j<=m:
        if m%j==0:
            fs.append(j)
            while m%j==0:m//=j
        j+=1
    if m>1:fs.append(m)
    a,b=1,1
    for mask in range(1<<len(fs)):
        d=n
        for i,p in enumerate(fs):
            if mask>>i&1:d//=p
        if mask.bit_count()&1:b*=3**d-1
        else:a*=3**d-1
    return exact(a,b)

ctx=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent/'ten-receipts.json'
rows=json.loads(ctx.read_text())
B,C=3**92378,3**22610
A,S=(B-C)//2,(B+C)//2
N0=25+B*B
F=(73,1181,29,5501,53,956353,5301533)
I=(7,11,19,23,31,101399)
E=(20748,45220,13260,184756,15708,20020,12540)
assert len(rows)==10 and all(not any(p%i==0 for i in range(2,isqrt(p)+1)) for p in F+I)
D0=193*6529*prod(map(cyclo,(48,144,272,912,2448,2736,139536)))
Ds=[D0*prod(map(cyclo,L)) for L in ((304,432,7344),(304,432,5168),(8208,))]
faclist=(459,646,1224,3876,3672,4104,2907,7752,11628,8721,23256,69768)
stats={}
seen=set()
for r in rows:
    a=3**r['phase']*int(r["coefficient_hex"],16)*prod(cyclo(k) for k in faclist if k!=7752 or not r['cut_phi7752'])
    d=Ds[r['plus_index']]
    b,e=exact(A,a),exact(S,d)
    assert all(x>0 for x in (a,b,d,e)) and (a+b)%2==(d+e)%2==0
    U=exact(a*a+b*b+d*d+e*e,2)
    n=25+U*U
    x,y=(b-a)//2,(e-d)//2
    # Use the original two complex products, not the published expanded coordinate shortcut.
    norms=[4*((x*u-y*v)**2+(x*v+y*u)**2) for u,v in [(x+a,y+d)]]
    p,q=x+a,y
    norms.append(4*((p*x-q*(y+d))**2+(p*(y+d)+q*x)**2))
    assert norms==[n-25-3**E[3],n-25-3**E[1]]
    assert N0<n<=2*N0 and n*10000//N0==r['height_floor_10000']
    assert (U%64,U%3,U%2**32)==(27,2,r['tag']) and U not in seen
    seen.add(U)
    passes=[]
    for j,p in enumerate(F,1):
        v=[((U%p**2)**2-pow(3,k,p*p))%(p*p) for k in E]
        exacts=[2 if i==0 else 1 if i%p==0 else 0 for i in v]
        if exacts==[(i&j).bit_count()%2 for i in range(1,8)]:
            passes.append(p)
    assert passes==r['profile']==[p for p in F if p!=r['missing_row']]
    assert all((U*U-pow(3,k,p))%p!=0 for p in I for k in E)
    assert [U%(p*p) for p in F]==r['U_mod_p2'] and [U%p for p in I]==r['U_mod_inert']
    key=r['missing_row'];stats[key]=stats.get(key,0)+1
    print(r['tag'],r['height_floor_10000'],key,'six original physical rows; all 42 inert')
assert stats=={5301533:9,956353:1} and len(seen)==10
