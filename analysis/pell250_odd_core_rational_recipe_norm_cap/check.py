from fractions import Fraction as Q
from functools import cache

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def pell(n,q):
    def mul(a,b):
        y,z=a
        u,v=b
        return (y*u+250*z*v)%q,(y*v+z*u)%q
    a,g=(1,0),(39480499,2496966)
    while n:
        if n&1:
            a=mul(a,g)
        g=mul(g,g)
        n//=2
    return a

def at(k,q):
    return pell(2*(R+M*k),q)

def raw(k,q):
    z=at(k,q)[1]
    return (500*z**4+180*z*z+2)%q

base=[(i,j) for j in range(2) for i in range(4)]

@cache
def red(i,j):
    if j>=2:
        return tuple((a-b)/250 for a,b in zip(red(i+2,j-2),red(i,j-2)))
    if i>=4:
        return tuple(-88*a-161*b for a,b in zip(red(i-2,j),red(i-4,j)))
    return tuple(Q((i,j)==x) for x in base)

def det(rows):
    A=[list(row) for row in rows]
    value=Q(1)
    for j in range(len(A)):
        i=next((i for i in range(j,len(A)) if A[i][j]),None)
        if i is None:
            return 0
        if i!=j:
            A[i],A[j]=A[j],A[i]
            value=-value
        v=A[j][j]
        value*=v
        for i in range(j+1,len(A)):
            m=A[i][j]/v
            for k in range(j+1,len(A)):
                A[i][k]-=m*A[j][k]
    return value

def cap(F):
    cols=[tuple(sum(c*red(i+a,j+b)[k] for c,a,b in F)
                for k in range(8)) for i,j in base]
    return det(zip(*cols))

assert cap(((1,2,0),(35**2,0,0)))==1392986**4
assert cap(((1,2,0),(1,0,2)))==Q(251**2*161+251*88+1,250**2)**4
assert 1392986==2*7*29*47*73

for p in (29,37):
    assert at(0,p)==pell(2*M,p)==(1,0)
    assert raw(0,p)==2
p=283
assert pell(2*M,p)==(1,0) and raw(0,p)==244
assert pow(122,141,p)==282 and pow(73,141,p)==1

k,p=23,73
Y,Z=at(k,p**3)
assert raw(k,p**3)==31*p*p
assert Y*pow(35,-1,p)%p==27
assert (Y*Y+35**2)%(p*p)==32*p
assert 4553%p==27 and (4553**2+1)%(p*p)==0
assert 55**2+48**2==p*p
assert (55*47+48*41,48*47-55*41)==(4553,1)

q=4259**2
assert pell(2*M,q)==(1,0)
assert (2*raw(k,q)+69)%q==4259*4017
print("Norm-algebra caps, partial Gaussian block, and e=73 verified")
