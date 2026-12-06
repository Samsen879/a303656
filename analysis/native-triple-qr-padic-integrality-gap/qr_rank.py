import sys
from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
assert all(v % 2 == 0 for v in (C,K,U,W))
assert C > K+U and 2*(U+W) < C-1
assert F(3,5)**100 < F(1,10**6)
assert 170000 < U//2 and 2*36800 < min(U//2,W//2)
T=(U+W)//2+2*36800+170000+2
assert T==78013467664127 < C//2

def log_interval(n):
    x=F(n-1,n+1)
    lo=sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
    return lo,lo+2*x**257/(257*(1-x*x))

_,u2=log_interval(2)
l3,u3=log_interval(3)
l5,u5=log_interval(5)
exps=((0,0),(C//2,0),(0,C//2),((K+U)//2,0),
      (0,U//2),(K//2,0),(0,(U+W)//2))
intervals=[]
for ix in cw(range(7),6):
    a=sum(exps[i][0] for i in ix)
    b=sum(exps[i][1] for i in ix)
    intervals.append((a*l3+b*l5,a*u3+b*u5))
intervals.sort()
assert len(intervals)==924
assert min(y[0]-x[1] for x,y in zip(intervals,intervals[1:]))>38000*u2

rows=sys.stdin.read().splitlines()
assert len(rows)==11 and rows[-1]=='det=5^170000'
assert all(len(row.split())==10 for row in rows[:-1])
A=[[F(y) for y in map(int,row.split())]+[F(i==j) for j in range(10)]
   for i,row in enumerate(rows[:-1])]
for k in range(10):
    j=next(j for j in range(k,10) if A[j][k])
    A[j],A[k]=A[k],A[j]
    A[k]=[x/A[k][k] for x in A[k]]
    for j in range(10):
        if j!=k:
            A[j]=[x-A[j][k]*y for x,y in zip(A[j],A[k])]
u=max(sum(map(abs,row[10:])) for row in A)
assert u < F(1,2**400)
assert u/(1-10*u) < 1
print("PASS: 924 separated monomials, determinant 5^170000, short kernel empty")

Y,R=5,1
labels=(3**6+Y**2,3**6+1,3**2+5**2)
q1,q2=(labels[0]-h-Y**2 for h in labels[1:])
Q=F(5*q1+20*R**2-q2,4)
V=F(q1+9*R**2,2)
coords=[((R*Q+Y*V+7*R*Y**2+a*Y**3)/Y**2,
         (Y*Q+(5-a)*R*Y**2+b*Y**3)/Y**2)
        for a,b in ((0,7),(1,7),(5,5))]
assert (Q,V)==(-170,4) and R*Q+Y*V==-150
assert coords==[(1,6),(6,5),(26,-9)]
assert all(h+x*x+y*y==791 for h,(x,y) in zip(labels,coords))
assert labels[0]<791<=2*labels[0]
print("PASS: 791", [tuple(map(int,z)) for z in coords])
