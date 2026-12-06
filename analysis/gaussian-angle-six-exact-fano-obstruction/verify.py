from fractions import Fraction
from itertools import product
from math import isqrt, prod

def rank(A):
    A=[list(map(Fraction,r)) for r in A]
    m=0
    for j in range(len(A[0])):
        i=next((i for i in range(m,len(A)) if A[i][j]),None)
        if i is None:
            continue
        A[i],A[m]=A[m],A[i]
        for i in range(m+1,len(A)):
            q=A[i][j]/A[m][j]
            A[i]=[x-q*y for x,y in zip(A[i],A[m])]
        m+=1
    return m

def rank2(A):
    basis={}
    for row in A:
        x=sum((v%2)<<i for i,v in enumerate(row))
        while x:
            j=x.bit_length()-1
            if j not in basis:
                basis[j]=x
                break
            x^=basis[j]
    return len(basis)

F=[[(x&y).bit_count()%2 for y in range(1,8)] for x in range(1,8)]
idx=(0,1,3)

def signs(row):
    inds=[i for i,v in enumerate(row) if v]
    for t in product((-1,1),repeat=len(inds)-1):
        a=[0]*len(row)
        for i,s in zip(inds,(1,*t)):
            a[i]=s
        yield a

def span(row,V):
    return all(row[j]==sum(row[i]*v[j] for i,v in zip(idx,V))
               for j in range(7))

tested=0
for V in product(*(tuple(signs(F[i])) for i in idx)):
    assert [[v[i] for i in idx] for v in V]==[
        [int(i==j) for i in range(3)] for j in range(3)]
    assert any(not any(span(row,V) for row in signs(F[j]))
               for j in (2,4,5,6))
    tested+=1
assert tested==512

B=[[-1,0,1,0,1,0,-1],
   [0,-1,1,0,0,1,-1],
   [-1,1,0,0,1,-1,0],
   [0,0,0,-1,1,1,-1],
   [-1,0,1,1,0,-1,0],
   [0,-1,1,1,-1,0,0],
   [-1,-1,0,-1,0,0,1]]
assert [[abs(v) for v in row] for row in B]==F
assert rank2(F)==3 and rank(B)==4
assert rank([F[i] for i in idx])==3

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

ps=(5,13,17,29,37,41,53)
pis=((2,1),(3,2),(4,1),(5,2),(6,1),(5,4),(7,2))
assert all(prime(p) and p%4==1 and a*a+b*b==p
           for p,(a,b) in zip(ps,pis))
ns=[prod(p**a for p,a in zip(ps,col)) for col in zip(*F)]
for i,n in enumerate(ns):
    x,y=1,0
    for j,(a,b) in enumerate(pis):
        if B[j][i]:
            b*=B[j][i]
            x,y=x*a-y*b,x*b+y*a
    assert x*x+y*y==n
print("Fano",tested,rank2(F),rank(B),ns)

def vp(n,p):
    a=0
    while n%p==0:
        a+=1
        n//=p
    return a

def actual(n,exps,coords,ps,r):
    hs=[3**a+5**b for a,b in exps]
    assert hs[0]<n<=2*hs[0]
    assert [h+x*x+y*y for h,(x,y) in zip(hs,coords)]==[n]*len(hs)
    vals=[[vp(n-h,p) for h in hs] for p in ps]
    assert all(prime(p) for p in ps)
    assert all(prod(p**z for p,z in zip(ps,col))
               ==(n-h)//2**vp(n-h,2) for h,col in zip(hs,zip(*vals)))
    assert rank2(vals)==r
    print("literal",n,hs,r)

actual(132,((4,0),(2,2),(0,2),(2,0)),
       ((5,5),(7,7),(5,9),(1,11)),(5,7,53,61),2)
actual(627,((0,4),(4,2),(4,0),(2,2),(0,2),(2,0),(0,0)),
       ((0,1),(11,20),(4,23),(8,23),(5,24),(16,19),(0,25)),
       (5,109,521,593,601,617),5)
