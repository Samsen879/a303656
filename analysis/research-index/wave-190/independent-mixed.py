import ast
from hashlib import sha256
from math import prod
from pathlib import Path

here=Path(__file__).resolve().parent
p=ast.parse((here/'sources/1899/h91_crossphase.py').read_text())
names={}
for n in p.body:
    if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name):
        k=n.targets[0].id
        if k in ('E','S','BASE'):
            names[k]=ast.literal_eval(n.value)
E,S,BASE=(names[k] for k in ('E','S','BASE'))

def mul(a,b):
    x,y=a
    z,w=b
    return x*z+250*y*w,x*w+y*z

def pell(n):
    a=1,0
    for bit in bin(n)[2:]:
        a=mul(a,a)
        if bit=='1':
            a=mul(a,BASE)
    return a

def jac(a,m):
    a%=m
    s=1
    while a:
        v=(a&-a).bit_length()-1
        a>>=v
        if v%2 and m%8 in (3,5):
            s=-s
        if a%4==m%4==3:
            s=-s
        a,m=m%a,a
    return s if m==1 else 0

Q=(7,19,23,31)
P=prod(Q)
cases=[(0,7,2),(1,7,2),(2,7,3),(0,19,7)]
reads=[]
for i,q,c in cases:
    m=q*2**(6+i)
    X,Z=pell(m)
    D,rem=divmod(pell(q*m)[0],X)
    assert not rem and D%4==1 and D%5
    # Recurrence for the original Pell sine gives W directly.
    z,u=0,Z
    row=[]
    for j in range(q+1):
        z2=(z*z)%D
        row.append(jac((100*z2*z2+36*z2+5)%D,D))
        z,u=u,(2*X*u-z)%D
    assert all(row)
    def f(r,c):
        a=c*pow(2**(6+i),-1,q)%q
        if a%2!=(r==i):
            a+=q
        return row[min(a,2*q-a)]
    results=[[f(r,c) for c in range(q//2+1)] for r in (i,i+1)]
    signs=[f(r,k) for r in (i,i+1) for k in (0,c)]
    assert prod(signs)==-1 and f(i,0)==f(i+1,0)
    reads.append(results)
    print('full mixed',i,q,c,row,'literal rectangle',signs,flush=True)

signed={tuple((E//q+S//q*t)%q for q in Q):t for t in range(P)}
assert len(signed)==P
z=(0,)*4
def axis(q,c):
    return tuple(c if p==q else 0 for p in Q)

odd=[z]+[axis(q,c) for q in Q for c in range(1,q//2+1)]
index={v:i for i,v in enumerate(odd[1:])}

def gf2(rows):
    basis={}
    for v in rows:
        while v and (v&-v) in basis:
            v^=basis[v&-v]
        if v: basis[v&-v]=v
    return len(basis)

for L,start in ((3,0),(4,10**20+19)):
    M=P<<L
    labels=[(r,z) for r in range(L)]+[(i,axis(q,c)) for i,q,c in cases]+[(L,b) for b in odd]
    ts=[]
    rows=[]
    for r,b in labels:
        t=next(t for t in range(signed[b],M,P)
               if min(L,((E+S*t)&-(E+S*t)).bit_length()-7)==r)
        t=start+(t-start)%M
        ts.append(t)
        # Pure odd coordinates changed to affine simplex coordinates
        # by the invertible audited rank-39 transform of #1889.
        row=(1<<L)|((1<<(L+1+index[b])) if b!=z else 0)
        if r<L: row|=1<<r
        for j,((i,q,c),(oddrow,evenrow)) in enumerate(zip(cases,reads)):
            tag=b[Q.index(q)]
            if r==i and oddrow[tag]!=evenrow[tag]:
                row|=1<<(L+39+j)
        rows.append(row)
    assert len(set(ts))==len(ts)==gf2(rows)==L+43
    if (L,start)==(3,0):
        assert sha256(str(ts).encode()).hexdigest()=='a27a8a95cecb991dc33ddf78729dc57d2868efe5f68ed7de83cc52996b2fdc73'
    print('window',L,start,'rank',gf2(rows),flush=True)
