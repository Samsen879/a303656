"""Recover exact Haar strata via finite-depth residues plus geometric tails."""
from collections import Counter
from fractions import Fraction as F

def val(n,p,k):
    j=0
    while j<k and n%p==0:
        j+=1
        n//=p
    return j

for p in (7,11):
    k=5
    m=p**k
    values=[val(a,p,k) for a in range(m)]
    even_at_tail=F(1,p+1)
    for j in range(k):
        h=p**j
        ee,ze,zz=0,0,0
        for a,v in enumerate(values):
            w=values[(a-h)%m]
            ze+=(v==0 and w<k and w%2==0)
            zz+=(v==0 and w==0)
            ee+=(v<k and w<k and v%2==0 and w%2==0)
        ee=F(ee,m)+2*even_at_tail/m*(j%2==0)
        ze=F(ze,m)+even_at_tail/m*(j==0)
        zz=F(zz,m)
        assert ee==F(p,p+1)*(1-F(1,p**(j+1)))
        assert ze==zz+F(j==0,p*(p+1))
        assert zz==1-F(2-(j>=1),p)
        assert ee-2*ze+zz>=0
        print(p,j,zz,ze,ee,'both-square-content',ee-2*ze+zz)

def cycle(a,m):
    v=1
    while True:
        yield v
        v=a*v%m
        if v==1:
            return

def collisions(m):
    x=list(cycle(pow(3,8,m),m))
    d=list(cycle(pow(5,216,m),m))
    xdiff=Counter((a-b)%m for a in x for b in x)
    x8,x80=pow(5,8,m),pow(5,80,m)
    ddiff=Counter((x80*b-x8*a)%m for a in d for b in d)
    return F(sum(c*ddiff[a] for a,c in xdiff.items()),len(x)**2*len(d)**2)

p=[collisions(m) for m in (7,19,133,11)]
assert p==[F(1,3),F(1,9),F(1,9),F(13,125)]
print('joint periods',p)
sigma216=p[0]/49+p[1]/361-p[2]/(49*361)
sigma1512=p[3]/121
assert sigma216>p[0]/49 and sigma1512==F(13,15125)
print('strict coefficient bounds',sigma216,sigma1512)

# Independently count physical shared depth-two pairs by residues, then scan.
X=5**2880
x=3*X//5+5
Y=216*8192+17
s=3**1000+5**224
for c,expected in ((1904,(0,0)),(1912,(0,0)),(1936,(119,120))):
    t=3**c+5**296
    valid=[a for a in range(343) if val(a-s,7,3)==val(a-t,7,3)==2]
    for r,e in zip((71,179),expected):
        z=tuple((a-r)*pow(216,-1,343)%343 for a in valid)
        lo,hi=(x-r)//216,(x+Y-r)//216
        floors=sum((hi-a)//343-(lo-a)//343 for a in z)
        assert floors==sum((r+216*j)%343 in valid for j in range(lo+1,hi+1))==e
    print('physical pair',c,expected)
