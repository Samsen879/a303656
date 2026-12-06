from verify_nine import power,R,M,mul
from math import gcd,isqrt
from fractions import Fraction as F

def val(y,w,a,p,j=2):
    q=p**j
    z=2*y*w%q
    return (500*z**4+180*z*z+a)%q

def pvalue(k,a,p):
    j=1
    while not val(*power(R+k*M,p**j),a,p,j):
        j+=1
    return j-1

p,d=4679,2339
q=p*p
assert p%4==3 and all(p%j for j in range(2,isqrt(p)+1))
assert pow(250,(p-1)//2,p)==1
assert power(R+205*M,q)==(841448,2899715)
assert val(*power(R+205*M,q),8,p)==541*p
assert power(d*M,q)==(1,3017*p)
g=power(M,p);initial=power(R,p);t=initial
hits=[]
for k in range(d):
    assert k==0 or t!=initial
    if not val(*t,8,p,1):hits.append(k)
    t=mul(t,g,p)
assert t==initial and hits==[180,205]
for k,c,s,root in ((180,3259,690,4342),(205,541,3989,211)):
    a,b=[val(*power(R+n*M,q),8,p) for n in (k,k+d)]
    assert a==c*p and (b-a)//p%p==s and (-c*pow(s,-1,p))%p==root
assert gcd(d*p,79*41*83*76283*10374487)==1
assert F(30864081051063,2595782383381120)*(1-F(2*p,d*(p+1)))==F(1442587412122249159,121430699894568793600)
passes=[]
for k in range(301):
    v=[pvalue(k,a,p) for a,p in ((9,79),(9,83),(9,10374487),(8,4679))]
    if not (v[0]%2 or v[1]%2):
        passes.append((k,tuple(v)))
assert passes==[(47,(2,0,1,0)),(205,(2,0,0,1)),(284,(2,0,0,0))]
print('First four-gate candidate 284; actual k=205 fails offset 8 by valuation one.')
