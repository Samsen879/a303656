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
D5=x*x+x-1
assert targets[J.index(3)]==1
from fractions import Fraction
from math import lcm

f=(1,3,-3,-4,1,1)
R11=288648974260519822359521

def trim(a):
    while a and not a[-1]:
        a.pop()
    return tuple(a)

def remainder(a,b):
    v=[Fraction(x) for x in a]
    for i in range(len(v)-1,len(b)-2,-1):
        q=v[i]/b[-1]
        for j,x in enumerate(b):
            v[i+1-len(b)+j]-=q*x
    return trim(v[:len(b)-1])

def convolution(a,b):
    return [sum(a[j]*b[k-j] for j in range(max(0,k+1-len(b)),min(k+1,len(a))))
            for k in range(len(a)+len(b)-1)]

def trace_polynomials():
    a,b=(2,),(0,1)
    for _ in range(5):
        p=convolution(b,b)
        p[0]+=176
        p=convolution(p,p)
        p[0]+=17600
        yield tuple(int(x) for x in remainder(p,f))
        n=[0]+list(b)
        for i,v in enumerate(a):
            n[i]-=v
        a,b=b,tuple(n)

G11=list(trace_polynomials())
def determinant(M):
    A=[[Fraction(x) for x in row] for row in M]
    det=Fraction(1)
    for i in range(len(A)):
        j=next(j for j in range(i,len(A)) if A[j][i])
        if i!=j:
            A[i],A[j]=A[j],A[i]
            det=-det
        diag=A[i][i]
        det*=diag
        for row in A[i+1:]:
            q=row[i]/diag
            for k in range(i,len(A)):
                row[k]-=q*A[i][k]
    return det

chains=[]
for g in G11:
    columns=[remainder((0,)*i+g,f) for i in range(5)]
    assert determinant([[c[j] if len(c)>j else 0 for c in columns] for j in range(5)])==R11
    orient=1 if g[-1]>0 else -1
    a,b=f,tuple(orient*c for c in g)
    path=[]
    while len(b)>1:
        lead=b[-1]
        exponent=len(a)-len(b)+1
        assert exponent%2==0
        rem=remainder(a,b)
        scale=lcm(*(q.denominator for q in rem))
        integral=tuple(int(q*scale) for q in rem)
        divisor=gcd(*integral)*(1 if integral[-1]>0 else -1)
        c=tuple(q//divisor for q in integral)
        signed_content=Fraction(lead**exponent*divisor,scale)
        assert signed_content.denominator==1 and signed_content
        path.append((a,b,c,lead,int(signed_content)))
        a,b=b,c
    assert b==(1,)
    chains.append((orient,path))

def ev(a,x):
    s=0
    for c in reversed(a):
        s=s*x+c
    return s

lo=2*exact(11)[0]
assert lo>max(sum(abs(i) for i in p[:-1]) for _,path in chains for row in path for p in row[:3])

def odd(a,j):
    def residue(m):
        return ev(a,2*power(BASE,j,m)[0])%m
    d=0
    while residue(2**(d+1))==0:
        d+=1
    return d,lambda m:residue(m*2**d)//2**d

def swap(a,b):
    return -1 if a%4==b%4==3 else 1

def sign11(j,r):
    if gcd(ev(f,2*power(BASE,j,R11)[0]),R11)!=1:
        return None
    s,path=chains[r-1]
    vg,g=odd(path[0][1],j)
    vd,D=odd(f,j)
    assert not vd
    value=jacobi_direct(s*2**(vg%2),D(8))*swap(g(4),D(4))
    for A,B,C,L,c in path:
        va,aa=odd(A,j)
        vb,b=odd(B,j)
        vc,cc=odd(C,j)
        k=abs(c)
        t=(k&-k).bit_length()-1
        k>>=t
        if gcd(b(L),L)>1 or gcd(b(k),k)>1:
            return None
        value*=jacobi_direct((-1 if c<0 else 1)*2**((t+vc-va)%2),b(8))
        value*=jacobi_direct(b(k),k)*swap(k,b(4))*swap(cc(4),b(4))
    return value

assert (E%121,S%121)==(99,0)
eligible=[]
for j in J:
    if j%11==0:
        r=9*pow(j//11,-1,11)%11
        r=min(r,11-r)
        sign=sign11(j,r)
        if sign is not None:
            eligible.append((j,r,sign))
assert [sum(r==i for j,r,s in eligible) for i in range(1,6)]==[68,58,56,59,68]
print('resultant',R11,'eligible 309 of 336, by class 68 58 56 59 68',flush=True)

j=66
x=2*exact(j)[0]
D=ev(f,x)
assert len(str(D))==2607 and (j,4,1) in eligible
phase=[]
for n in [j,2*j,3*j,4*j,5*j,E]:
    z=power(BASE,n,D)[1]
    W=(100*z**4+36*z*z+5)%D
    r=(n//j)%11
    r=min(r,11-r)
    assert 10000*W%D==ev(G11[r-1],x)%D
    phase.append(jacobi_direct(W,D))
assert phase==[1,-1,1,1,-1,1]
print('literal phase + frozen',phase,flush=True)

addresses=[]
for p in ps:
    if p%4==1 and p!=5:
        period,addr=active_addresses(p)
        if addr:
            addresses.append((p,period,addr))
P=[5]+[p for p,period,addr in addresses]
assert len(P)==1026 and P[-1]==811493
assert sha256(','.join(map(str,P[1:])).encode()).hexdigest()=='3f9cc4ea9aa5234bd13152c535791890feec141c2ca1cc90b2715c529dcc1dfb'
print('distinct address multiplicities',sorted(Counter(len(a) for _,_,a in addresses).items()),flush=True)
p,period,addr=addresses[-1]
coord=power(BASE,E,p)
step=power(BASE,S,p)
scan=[]
for i in range(period):
    z=coord[1]
    if (100*z**4+36*z*z+5)%p==0:
        scan.append((i,coord))
    coord=mul(coord,step,p)
assert period==18443 and tuple(scan)==addr==((8064,(188952,370458)),(13861,(188952,441035)))
print('physical addresses',p,period,addr,flush=True)

basis={}
rows=[]
rhs=added(113)^added(433)
for i,p in enumerate(P):
    a=old_row(p)
    v=sum(((a>>c)&1)<<j for j,c in enumerate(cols))
    s=leg(D0,p)
    t=1 if p==5 else leg(D5,p)
    u=1 if p==5 else leg(D,p)
    assert s and t and u
    v|=((s<0)<<2800)|((rhs if p==5 else added(p))<<2801)|((t<0)<<3249)
    rows.append(v|((u<0)<<3250))
    h=1<<i
    while v:
        low=v&-v
        if low not in basis:
            basis[low]=v,h
            break
        a,b=basis[low]
        v,h=v^a,h^b
    if not v:
        assert i==1025 and h.bit_count()==491 and h%2==1
        assert sum((r>>3250)*((h>>j)&1) for j,r in enumerate(rows))%2==1
assert len(basis)==1025

matrix=[(r<<1)|int(i==0) for i,r in enumerate(rows)]
pivots=[]
for c in range(3251,0,-1):
    j=len(pivots)
    k=next((k for k in range(j,len(matrix)) if matrix[k]>>c&1),None)
    if k is None:
        continue
    matrix[j],matrix[k]=matrix[k],matrix[j]
    for k in range(j+1,len(matrix)):
        if matrix[k]>>c&1:
            matrix[k]^=matrix[j]
    pivots.append(c)
assert len(pivots)==1026
mask=0
for c,v in reversed(list(zip(pivots,matrix))):
    mask|=((v&1)^((mask&(v>>1)).bit_count()%2))<<(c-1)
assert [(mask&v).bit_count()%2 for v in rows]==[1]+[0]*1025
assert mask.bit_count()==502 and mask>>3250==1
digest=sha256(mask.to_bytes(407,'little')).hexdigest()
assert digest=='c3a652746f3b4f6117aaa3ee6b9736970b412e2eae7a2bcf16a94494439d0358'
print('rank 1026, old 491-row conflict, 502-mask',digest)
