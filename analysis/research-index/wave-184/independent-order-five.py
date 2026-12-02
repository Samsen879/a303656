"""Independently enumerate unsquared orbit roots, build and solve the mixed matrix."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from runpy import run_path

root = Path(__file__).resolve().parent
old = run_path(str(root / 'cipolla-orbit.py'))
E,S,BASE,J,Q,eligible,leg,power,mul,old_row,active_addresses,ps = (
    old[k] for k in ('E','S','BASE','J','Q','eligible','leg','power','mul','row','active_addresses','ps'))
assert (E % 27, S % 27)==(9,0)
assert all(power(BASE,n,p)==(1,0) for p in (113,433) for n in (E,S))
assert 48929==113*433
# Running exact powers here justifies the scope of the literal controls.
def exact(n):
    a,b=1,0
    for _ in range(n):
        a,b=BASE[0]*a+250*BASE[1]*b,BASE[1]*a+BASE[0]*b
    return a,b
for j in (9,36):
    for sg in (-1,1):
        D=2*exact(j)[0]+sg
        assert power(BASE,3*j,D)==(sg%D,0)
        for n,r in ((j,48929),(2*j,48929),(3*j,50000),(E,48929)):
            _,z=power(BASE,n,D)
            assert 10000*(100*z**4+36*z*z+5)%D==r
cols=list(range(672))
offset=672
for q in Q:
    width=len(eligible[q])
    cols.extend(range(offset,offset+width))
    offset+=2*width
assert len(cols)==2800
a,b=1,0
for _ in range(9):
    a,b=19*a+60*b,6*a+19*b
D0=(2*a)*(2*a+1)-1
assert D0==26957863112990890544619927881 and exact(9)[1]%D0==0
pairs=[(j,sg) for sg in (-1,1) for j in J if j%9==0]
assert len(pairs)==448

def added(p):
    x={j:power(BASE,j,p)[0] for j,sg in pairs if sg==-1}
    digits=[leg(2*x[j]+sg,p) for j,sg in pairs]
    assert all(digits)
    return sum((v<0)<<k for k,v in enumerate(digits))

from math import gcd, isqrt

R = 96455561
assert R == 9786**2+9786*71-71**2 and R%4==1
assert (E%5,S%5)==(2,0) and all(j%5 for j in J)
factors=[]
q=R
for p in ps:
    if p*p>q:
        break
    while q%p==0:
        factors.append(p)
        q//=p
if q>1:
    factors.append(q)
assert all(all(q%p for p in range(2,isqrt(q)+1)) for q in factors)

def representative(j,m):
    t=2*power(BASE,j,m)[0]
    if j%2==0:
        t=-t
    r=(2*pow(j,-1,5))%5
    return (t if r in (1,4) else -1-t)%m

def jacobi_direct(a,n):
    a%=n
    sign=1
    while a:
        v=(a&-a).bit_length()-1
        a>>=v
        if v%2 and n%8 in (3,5):
            sign=-sign
        if a%4==n%4==3:
            sign=-sign
        a,n=n%a,a
    return sign if n==1 else 0

def target_sign(j):
    u=representative(j,R)
    assert gcd(u*u+u-1,R)==1
    u=representative(j,8)
    D8=(u*u+u-1)%8
    # Exact sign follows from |2X_j|>9787 and the selected representative.
    flip=((j%2==1)==((2*pow(j,-1,5))%5 in (1,4)))
    def abs_ell_mod(m):
        return ((-1 if flip else 1)*(9786-71*representative(j,m)))%m
    depth=0
    while abs_ell_mod(2**(depth+1))==0:
        depth+=1
    z=abs_ell_mod(4*R*2**depth)
    odd,rem=divmod(z,2**depth)
    assert rem==0 and odd%2
    sign=(-1)**(int(flip and D8%4==3)+depth*int(D8 in (3,5))+
                 int(D8%4==3 and odd%4==3))
    for p in factors:
        sign*=leg(odd,p)
    assert abs(sign)==1
    return sign

targets=[target_sign(j) for j in J]
print('phase targets',dict(sorted(Counter(targets).items())),'R factors',factors,flush=True)
for j in J[:35]:
    x=exact(j)[0]
    tau=(-1)**(j+1)*2*x
    D=tau*tau+tau-1
    for r in (1,2,3,4):
        u=tau if r in (1,4) else -1-tau
        _,z=power(BASE,r*j,D)
        assert 10000*(100*z**4+36*z*z+5)%D==(48930-355*u)%D
    u=tau if (2*pow(j,-1,5))%5 in (1,4) else -1-tau
    _,z=power(BASE,E,D)
    actual=(100*z**4+36*z*z+5)%D
    assert jacobi_direct(actual,D)==targets[J.index(j)]
x=2*exact(3)[0]
D=x*x+x-1
assert D==242368275551395491826437665464375700519447053001 and targets[J.index(3)]==1

addresses=[]
for p in ps:
    if p%4==1 and p!=5:
        period,addr=active_addresses(p)
        if addr:
            addresses.append((p,period,addr))
P=[5]+[p for p,_,_ in addresses]
assert len(P)==1021 and P[-2:]==[805517,806177]
assert sha256(','.join(map(str,P[1:])).encode()).hexdigest()=='9f8034fcd35a7c23a872c2074b49136a00f2c0c2435d96411e0f607129a394fc'
for p,period,addr in addresses[-2:]:
    coord=power(BASE,E,p)
    step=power(BASE,S,p)
    brute=[]
    for t in range(period):
        z=coord[1]
        if (100*z**4+36*z*z+5)%p==0:
            brute.append((t,coord))
        coord=mul(coord,step,p)
    assert tuple(brute)==addr and coord==power(BASE,E,p)
    print('physical addresses',p,period,addr,flush=True)
assert addresses[-1]==(806177,134363,((86991,(600822,27680)),(104670,(600822,778497))))
print('active address multiplicities',sorted(Counter(len(a) for _,_,a in addresses).items()),flush=True)
rhs = added(113)^added(433)
old_rows=[]
rows=[]
for p in P:
    v=old_row(p)
    v=sum(((v>>j)&1)<<i for i,j in enumerate(cols))
    b=leg(D0,p)
    assert b
    v|=((b<0)<<2800)|((rhs if p==5 else added(p))<<2801)
    s=targets[J.index(3)] if p==5 else leg(D,p)
    assert s
    old_rows.append(v)
    rows.append(v|((s<0)<<3249))
basis={}
for i,v in enumerate(old_rows):
    h=1<<i
    while v:
        low=v&-v
        if low not in basis:
            basis[low]=v,h
            break
        a,b=basis[low]
        v,h=v^a,h^b
    if not v:
        assert i==1020 and h.bit_count()==499 and h%2==1
        assert sum((r>>3249)*((h>>j)&1) for j,r in enumerate(rows))%2==1
        relation=h
assert len(basis)==1020
minor_columns=[k.bit_length()-1 for k in sorted(basis)]+[3249]
minor=[sum(((v>>j)&1)<<i for i,j in enumerate(minor_columns)) for v in rows]
upper={}
for v in minor:
    while v and v.bit_length() in upper:
        v^=upper[v.bit_length()]
    assert v
    upper[v.bit_length()]=v
assert len(upper)==1021
print('extended determinant mod 2',1,'minor SHA256',sha256(b''.join(v.to_bytes(128,'little') for v in minor)).hexdigest(),flush=True)

matrix=[(v<<1)|int(i==0) for i,v in enumerate(rows)]
pivots=[]
for c in range(3250,0,-1):
    j=len(pivots)
    k=next((k for k in range(j,len(matrix)) if matrix[k]>>c&1),None)
    if k is None:
        continue
    matrix[j],matrix[k]=matrix[k],matrix[j]
    for k in range(j+1,len(matrix)):
        if matrix[k]>>c&1:
            matrix[k]^=matrix[j]
    pivots.append(c)
assert len(pivots)==1021
mask=0
for c,v in reversed(list(zip(pivots,matrix))):
    mask|=((v&1)^((mask&(v>>1)).bit_count()%2))<<(c-1)
assert [(mask&v).bit_count()%2 for v in rows]==[1]+[0]*1020
assert mask.bit_count()==506 and mask>>3249==1
digest=sha256(mask.to_bytes(407,'little')).hexdigest()
assert digest=='e6d96045c7e865404d6b1050f1c45e01af478c3b44e2a1d4bc728f6574d7c121'
print('old conflict 806177 with 499 rows; 506-entry mask',digest)
