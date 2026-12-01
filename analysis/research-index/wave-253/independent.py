"""Independent physical CRT and N6 control replay."""
from fractions import Fraction as F
from math import gcd,isqrt,lcm,floor
from pathlib import Path
import json
import sys

def crt(rows):
    a,m = 0,1
    for b,n in rows:
        g = gcd(m,n)
        if (b-a)%g:
            return None
        a += m*(((b-a)//g)*pow(m//g,-1,n//g)%(n//g))
        m = lcm(m,n)
        a %= m
    return a,m

a,b,k = F(430,1000),F(573,1000),F(1,400)
assert F(17,20)*(a+b)+b/4 == F(4979,5000)
assert F(17,20)*(a+b)+b/4+k/2 == F(19941,20000)
for exp,delta,expected in (
    (F(51,100),F(1,20),F(3983,4000)),
    (F(52,100),F(1,12),F(479,480)),
):
    assert k/2+exp*(2-delta) == expected < 1-F(1,500)
assert F(1,2)*(F(505,1000)+F(527,1000))+F(11,12)*F(527,1000) < 1

W,addr,s,t = 695533608,644012603,754,244199674
g,u,v = 67*4339,23,47
r,L = crt(((addr,W),(s,g*u),(t,g*v)))
lo,hi = 96285579424425202,533443410198489563
ns = [r+j*L for j in range((lo-r)//L+1,(hi-r)//L+1)]
assert [gcd(n-s,n-t) for n in ns] == [g,5*g,g]
assert gcd(u,v) == 1
print("#2143 three physical points, exactly two in the remainder-gcd chamber")

addr_g,Wg = crt(((addr,W),(s,43**3)))
assert addr_g == (addr+W*((s-addr)*pow(W,-1,43**3)%43**3))
W1 = W*43**3
r1,L1 = crt(((addr,W),(s,43**3*67*23),(t,67*47)))
assert (r1,L1) == (3444840007541134667,4005197931704358312)
assert crt(((addr,W),(s,43**3*67*23),(449674,67*47))) is None
r2,L2 = crt(((addr,W),(s,43**3*23),(449674,43*47)))
assert (r2,L2) == (1819746784164851,59779073607527736)
for r,L,u,v,t in ((r1,L1,67*23,67*47,244199674),(r2,L2,23,47,449674)):
    h = gcd(u,v)
    m,n = u//h,v//h
    j0 = (addr_g-s)*pow(h*m,-1,W1)%W1
    a = ((t-s)//h)*pow(W1*m,-1,n)%n
    for end in (F(r)-F(1,7),F(r),F(r)+F(1,7),F(r+L)):
        endpoint = F(end-s,L)-F(a,n)-F(j0*pow(n,-1,W1),W1)
        assert floor(endpoint)-floor(F(end-r,L)) == floor(F(r-s,L)-F(a,n)-F(j0*pow(n,-1,W1),W1))
assert gcd(r1+L1-s, r1+L1-244199674) == 335 != gcd(43*67*23,67*47)
print("#2144 signed floors agree at and beside true endpoints; divisor gcd and remainder gcd differ")

for D in range(1,216,24):
    for r0 in (71,179):
        assert all(gcd((r0-81-v)%216,24)==1 for v in (1,25))
    assert all(sum(D*j*j%216==a for j in range(216))==4
               for a in (124,100,16,208)),D
assert F(1,2)/(1-F(1,9))/(1-F(1,49)) > F(9,16)
print("#2142 all allowed D classes give four square-offset roots per side in each fixed slice")

archive = Path(sys.argv[1]).resolve()
sys.path.insert(0,str(archive/'independent'))
from rebuild import reconstructed,A,S,B,C,EXPONENTS
p,q,j = 956353,5301533,18445783
menu = [(int(x['hex'],16),x['e']) for x in
        json.loads((archive/'chart_audit/menu.json').read_text())['menu']]
assert j==613*30091 and dict(menu)[j]==1
assert all(all(x%d for d in range(2,isqrt(x)+1)) for x in (613,30091))
assert gcd(j,S)==1 and all(gcd(j,x)==1 for x,_ in menu if x!=j)
record,(a0,*_) = next(pair for pair in reconstructed() if pair[0]['tag']==1696183643)
a0 //= 3**record['phase']
for f in (2,p,q,j):
    while a0%f==0:
        a0//=f
removed,inserted = 1743831169,3391809627362115990942509466241
assert a0%removed==0 and a0%inserted!=0 and (A//C)%inserted==0
a=a0//removed*inserted*2*30091
b,rem=divmod(A,a)
assert not rem and a%30091==b%613==0 and a%613 and b%30091
d0=1
code=439080712
for row in json.loads((archive/'chart_audit/plus_menu.json').read_text())['menu']:
    code,digit=divmod(code,row['e']+1)
    d0*=int(row['hex'],16)**digit
assert code==0
H=B*B+25
hits=[]
for k in range(1292):
    values=[]
    for prime in (p,q):
        d=d0*pow(3,k,prime)%prime
        e=(S%prime)*pow(d,-1,prime)%prime
        values.append((a*a+b*b+d*d+e*e)*pow(2,-1,prime)%prime)
    if all(x in (1,prime-1) for x,prime in zip(values,(p,q))):
        hits.append(k)
assert hits==[248,894]
def physical(k):
    d=d0*3**k
    e,rem=divmod(S,d)
    assert not rem
    U=(a*a+b*b+d*d+e*e)//2
    return d,e,U,H<U*U+25<=2*H
assert physical(282)[0]**2<S<physical(284)[0]**2
assert all(not physical(k)[3] for k in (248,894,282,284))
d,e,U,passes=physical(283)
assert passes and (U%64,U%3,U%2**32,U%p,U%q)==(27,2,3061855195,438557,3478936)
x,y=(b-a)//2,(e-d)//2
z4=(2*(x*(x+a)-y*(y+d)),2*(x*(y+d)+y*(x+a)))
z2=(2*((x+a)*x-y*(y+d)),2*((x+a)*(y+d)+y*x))
assert sum(z*z for z in z4)==U*U-3**EXPONENTS[3]
assert sum(z*z for z in z2)==U*U-3**EXPONENTS[1]
print("#2147 independently reconstructed split control, joint phases 248/894 and height phase 283")
