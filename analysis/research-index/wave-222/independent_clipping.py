"""Verify the tight fixed-cell fibre and literal integer controls."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
P=(7,19,31,11,71)
T=(43,127,271)
M=216*prod(P)
a,n=296245799,571673279333159
assert a%216==n%216==71 and n%M==a and all(a%p==3 for p in P)
assert M*prod(T)==1029341748021048 and tuple(n%p for p in T)==(23,13,85)

def shift(c,d,p):
    return (pow(3,c,p)+pow(5,d,p))%p

def classes(c,d):
    return {(u,v) for u,v in product(range(315),range(5))
            if all(shift(c+2*u,d+18*v,p)!=a%p for p in P)}

phases=[]
for c,d in product(range(2),range(18)):
    z=(n-pow(5,d,27))%27
    if (n-3**c-5**d)%4==1 and (z%3 or z in (9,18)):
        phases.append((c,d,classes(c,d)))
c,d,live=max(phases,key=lambda row:len(row[2]))
assert (c,d,len(live))==(0,8,1341)
def order(x,p):
    a=1
    for j in range(1,p):
        a=a*x%p
        if a==1: return j
for p,h in zip(T,(7,7,3)):
    assert order(pow(5,90,p),p)==h and 315%order(9,p)==0

def survived(u,v,j):
    return all(shift(c+2*u,d+18*(v+5*j),p)!=n%p for p in T)

js=[j for j in range(21) if survived(5,0,j)]
assert js==[2,4,5,10,11,13,16,17,19,20] and (5,0) in live
s=sum(survived(u,v,j) for (u,v),j in product(live,range(21)))
assert s==26326
for c,x,y in ((20,15803623,17941998),(24,18849662,14699697),(26,7938837,22496806)):
    h=3**c+5**8
    assert n-h==x*x+y*y and gcd(n-h,prod(P+T))==1
    assert 3**(2*c)>=n-1 and 4*max(3**c,5**8)<=n-1
assert F(2,3)*prod(F(p+1,p) for p in P+T)==F(410706247680,433224641423)
print("literal tight fibre:",len(js),s,F(s,72*33075),"and all three integer norms")
