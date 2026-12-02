from itertools import combinations, product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import ast
import json

def det(rows):
    if not rows:
        return 1
    if len(rows)==1:
        return rows[0][0]
    return sum((-1)**j*x*det([row[:j]+row[j+1:] for row in rows[1:]])
               for j,x in enumerate(rows[0]) if x)

def minor(mat, rs, cs):
    return det([[mat[r][c] for c in cs] for r in rs])

def minima(mat,row_count,col_count,n):
    return (minor(mat,rs,cs) for rs in combinations(range(row_count),n)
            for cs in combinations(range(col_count),n))

small_cases=0
switches=0
for bits in product((0,1),repeat=9):
    A=[list(bits[i:i+3]) for i in range(0,9,3)]
    if abs(det(A))>1:
        assert all(sum(r)==2 for r in A) and all(sum(col)==2 for col in zip(*A))
        ij=next((i,j) for i in range(3) for j in range(3) if A[i][j])
        A[ij[0]][ij[1]]=-1
        assert det(A)==0
        switches+=1
    J=[[int(i==j) for j in range(3)]+A[i] for i in range(3)]
    assert all(abs(d)<=1 for n in (1,2,3) for d in minima(J,3,6,n))
    supports={}
    for word in range(1,8):
        row=tuple(sum(J[i][j] for i in range(3) if word>>i&1)%2 for j in range(6))
        supports[frozenset(j for j,v in enumerate(row) if v)]=row
    lift={}
    for S in supports:
        if any(T<S for T in supports):
            continue
        zero=set(range(6))-S
        for c1,c2 in combinations(sorted(zero),2):
            v=[minor(J,range(3),(c1,c2,j)) for j in range(6)]
            if any(v):
                assert frozenset(j for j,x in enumerate(v) if x)==S
                lift[S]=v
                break
        else:
            raise AssertionError(S)
    for S,r in supports.items():
        active=S
        R=[0]*6
        while active:
            T=next(T for T in lift if T<=active)
            R=[a+b for a,b in zip(R,lift[T])]
            active-=T
        assert tuple(x%2 for x in R)==r and max(map(abs,R))==1
        assert all(R[j]==sum(R[i]*J[i][j] for i in range(3)) for j in range(6))
    small_cases+=1
assert (small_cases,switches)==(512,6)
print("TU",small_cases,switches)

F=[[((i&j).bit_count()&1) for j in range(1,8)] for i in range(1,8)]
pivots=(0,1,3)
assert [[F[i][j] for j in pivots] for i in pivots]==[[1,0,0],[0,1,0],[0,0,1]]
assert all(F[i][j]==sum(F[i][k]*F[k][j] for k in pivots)%2
           for i,j in product(range(7),repeat=2))
B=[[-1,0,1,0,1,0,-1],[0,-1,1,0,0,1,-1],[-1,1,0,0,1,-1,0],
   [0,0,0,-1,1,1,-1],[-1,0,1,1,0,-1,0],[0,-1,1,1,-1,0,0],[-1,-1,0,-1,0,0,1]]
assert [[abs(t) for t in r] for r in B]==F
assert not any(minima(B,7,7,5))
witness=next((rows,cols,minor(B,rows,cols))
             for rows in combinations(range(7),4) for cols in combinations(range(7),4)
             if minor(B,rows,cols))
print("FANO_MINORS",*witness)

q=(3,5,7,11,13,17,19)
ps=(73,1181,29,5501,53,956353,5301533)
exponents=[4*prod(q[i] for i in range(7) if F[i][j]) for j in range(7)]
assert exponents==[20748,45220,13260,184756,15708,20020,12540]
def isprime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))

x=1302372216223483287184420452005880777734497320335
y=6203201577401429554772436340171567850249761071521
labels=[3**c+25 for c in exponents]
H=max(labels)
target=H+x*x+y*y
assert len(set(labels))==7 and H==labels[3] and H<target<2*H
M=prod(p*p for p in ps)
assert 0<x<M and 0<y<M and 2*M*M<H
def v_p(n,p):
    v=0
    while not n%p:
        n//=p
        v+=1
    return v

def factor(n):
    factors=set()
    for p in range(2,isqrt(n)+1):
        if n%p==0:
            factors.add(p)
            while n%p==0:
                n//=p
        if p*p>n:
            break
    if n>1:
        factors.add(n)
    return factors

def order(a,p):
    assert gcd(a,p)==1
    d=p-1
    for r in factor(d):
        while d%r==0 and pow(a,d//r,p)==1:
            d//=r
    return d

vals=[]
for i,(q0,p) in enumerate(zip(q,ps)):
    assert isprime(p) and p%4==1 and p>max(q) and order(3,p)==4*q0
    assert v_p(3**(4*q0)-1,p)==1 and target%(p*p)==26
    row=[v_p(target-h,p) for h in labels]
    assert row==F[i]
    vals.append(row)
    print("VALUATIONS",p,*row)
assert sum(map(sum,vals))==28 and sum(map(len,vals))==49
print("NATIVE",H.bit_length(),x,y)

params={}
for s in ast.parse(Path("sources/pr-1436/verify.py").read_text()).body:
    if isinstance(s,ast.Assign) and isinstance(s.targets[0],ast.Name) and s.targets[0].id in {"R","M"}:
        params[s.targets[0].id]=ast.literal_eval(s.value)
R,M=params["R"],params["M"]
def pell(n,m):
    y,z=1,0
    for bit in bin(n)[2:]:
        y,z=(y*y+250*z*z)%m,(2*y*z)%m
        if bit=="1":
            y,z=(y*39480499+250*z*2496966)%m,(y*2496966+z*39480499)%m
    return y,z

ps=(3,7,11,19,23,31,4259,463)
orders=[order(457**2,p) for p in ps]
assert orders==[1,3,5,1,11,5,2129,33]
qper=lcm(*orders)
assert qper==351285 and 2107710==6*qper
sq={p:{x*x%p for x in range(p)} for p in ps}
rows={}
for p,d in zip(ps,orders):
    m=p*p
    assert pell(M,m)==(1,0)
    Y,Z=pell(2*R,m)
    t=(500*Z**4+180*Z*Z)%m
    if p==463:
        assert (Y,Z,t+40)==(37902,22284,463*319)
        assert Z*Z%p==359
    elif p==4259:
        assert (2*t+73)%m==4259*4017
    def scalar(j):
        x=17*pow(457,2*j,p)%p
        return (11*x*x+(100*Z*Z+18)*x-4)%p
    rows[p]=[scalar(j) for j in range(d)]
assert rows[463][1]==171 and 171 not in sq[463]
def accepted(a,p):
    return rows[p][a%len(rows[p])] in sq[p]

count_before=count_after=0
for a in range(qper):
    if all(accepted(a,p) for p in ps[:-1]):
        count_before+=1
        count_after+=accepted(a,463)
assert (count_before,count_after)==(50736,22197)
left=[a for a in range(33) if all(accepted(a,p) for p in (7,23,463))]
assert left==[0,6,7,18,22,28,30]
control=[rows[p][40%len(rows[p])] for p in ps]
assert control==[1,4,5,4,12,9,3427,136]
assert all(v and v in sq[p] for v,p in zip(control,ps))
print("CORRIDOR",orders,qper,count_before,count_after,left,control)
