from collections import Counter
from fractions import Fraction as F
from math import lcm

def orbit(a,m):
    q=[1]
    while (v:=a*q[-1]%m)!=1:
        q.append(v)
    return q
def collision(b,m,n):
    M=b*m
    A,B=orbit(3,M),orbit(5,M)
    la=lcm(len(A),n)
    c=Counter(((A[i%len(A)]+j)%M,i%n) for i in range(la) for j in B)
    return F(sum(v*v for v in c.values()),(la*len(B))**2)
C=tuple(collision(b,8,4) for b in (1,13,29,377))
assert C==(F(1,8),F(7,288),F(2,343),F(1,882))
assert (C[0]-13*C[1]-29*C[2]+377*C[3])/377==F(6655,37241568)
print('PASS independently enumerated signed primitive tag')
