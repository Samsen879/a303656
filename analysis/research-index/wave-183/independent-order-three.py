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

addresses=[]
for p in ps:
    if p%4==1 and p!=5:
        period,addr=active_addresses(p)
        if addr:
            addresses.append((p,period,addr))
P=[5]+[p for p,_,_ in addresses]
assert len(P)==807 and P[-1]==609337
assert sha256(','.join(map(str,P[1:])).encode()).hexdigest()=='0525bc78e16048865dee8336ebcb7150d836c83c1c15804f4e49830060234206'
print('distinct active address multiplicities', sorted(Counter(len(a) for _,_,a in addresses).items()), flush=True)

for p in (578693,585413,609337):
    _,period,addr=next(row for row in addresses if row[0]==p)
    u=power(BASE,E,p)
    step=power(BASE,S,p)
    scan=[]
    for j in range(period):
        z=u[1]
        if (100*z**4+36*z*z+5)%p==0:
            scan.append((j,u))
        u=mul(u,step,p)
    assert tuple(scan)==addr and u==power(BASE,E,p)
    print('physical addresses',p,period,addr,flush=True)

base=[]
extended=[]
rhs=added(113)^added(433)
for p in P:
    row=old_row(p)
    v=sum(((row>>j)&1)<<i for i,j in enumerate(cols))
    s=leg(D0,p)
    assert s
    v|=(s<0)<<2800
    base.append(v)
    extended.append(v|((rhs if p==5 else added(p))<<2801))

assert sha256(b''.join(v.to_bytes(407,'little') for v in extended)).hexdigest()=='ada52482d99cf6e851c1b0645d6165f13ccabcce43e1fbb81e284bd32054e9c3'
basis={}
conflict=None
for i,value in enumerate(base):
    v,h=value,1<<i
    while v and v.bit_length() in basis:
        a,b=basis[v.bit_length()]
        v,h=v^a,h^b
    if v:
        basis[v.bit_length()]=v,h
    elif h%2 and conflict is None:
        conflict=P[i]
        landing=0
        for j,row in enumerate(extended[:i+1]):
            if h>>j&1:
                landing^=row>>2801
        assert h.bit_count()==347 and landing.bit_count()==217
        assert pairs[(landing&-landing).bit_length()-1]==(36,-1)
assert conflict==585413 and len(basis)==768
print('Old first conflict',conflict,'347 rows, 217 new columns read one',flush=True)

# Explicit augmented GF(2) elimination, selecting rightmost pivot columns.
matrix=[(v<<1)|int(i==0) for i,v in enumerate(extended)]
pivots=[]
for c in range(3249,0,-1):
    j=len(pivots)
    k=next((k for k in range(j,len(matrix)) if (matrix[k]>>c)&1),None)
    if k is None:
        continue
    matrix[j],matrix[k]=matrix[k],matrix[j]
    for k in range(j+1,len(matrix)):
        if matrix[k]>>c&1:
            matrix[k]^=matrix[j]
    pivots.append(c)
assert len(pivots)==len(extended)==807
mask=0
for c,v in reversed(list(zip(pivots,matrix))):
    mask|=((v&1)^((mask&(v>>1)).bit_count()%2))<<(c-1)
assert [(mask&v).bit_count()%2 for v in extended]==[1]+[0]*806
assert (mask.bit_count(),(mask>>2801).bit_count())==(425,126)
digest=sha256(mask.to_bytes(407,'little')).hexdigest()
assert digest=='479400491eaff09f1a671c53c903af19c8cd13b7b2faa0065c468ce61ddda8e4'
print('mixed rank 807, 425-column mask SHA256',digest)
