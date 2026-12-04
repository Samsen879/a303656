from math import isqrt,gcd,prod
from fractions import Fraction as F

def prime(q):
    return q>=2 and all(q%d for d in range(2,isqrt(q)+1))
def iroot(n,k):
    a,b=0,1
    while b**k<=n:b*=2
    while b-a>1:
        c=(a+b)//2
        if c**k<=n:a=c
        else:b=c
    return a

p=17; mod=p*p
for h,s,l in [(1,1,0),(17,17,0)]:
    kept=[]
    for a in range(p):
        if not a*(a+s)%p:continue
        vals={(24*h*s*pow((a+p*t)*(a+p*t+s),-1,mod)+l*(a+p*t))%mod for t in range(p)}
        if len(vals)==1: kept.append((a,vals.pop()))
        else: assert len(vals)==p
    if h==1: assert kept==[(8,193)]
    else: assert len(kept)==16 and all(z==0 for a,z in kept)

M=216*13**2
exp=107; p=2**exp-1
assert prime(exp)
v=4
for i in range(exp-2):v=(v*v-2)%p
assert v==0  # Lucas-Lehmer certificate
Ps=[z for z in range(17,620) if prime(z)]
assert prime(42853) and 42853 not in Ps
q=p*p*42853*prod(Ps)
assert q%M==1
n=iroot(q//4,12); X,H=27*n**30,9*n**20
assert p**26>=X
target=3*q//5
c=target+(1-target)%M
while gcd(c,q)>1:c+=M
Q=c*c+q*q
assert q<=2*c and 4*c<=3*q and X**4<=Q**5<=4**5*X**4
def count(lo,hi,D,L):
    return (hi-D)//L-(lo-1-D)//L if lo<=hi else 0
for phase,a0,b0 in ((73,223,199),(181,61,37)):
    offset=b0+M*(((-24*pow(c,-1,q)-b0)*pow(M,-1,q))%q)
    for sign in (-1,1):
        r=sign*7*n**15
        b=offset+(r-offset+M*q-1)//(M*q)*(M*q);a=(24+b*c)//q
        mm=(a-q)**2+(b+c)**2; m=mm//4
        assert a*q-b*c==24 and a%M==a0 and b%M==b0
        assert mm%(4*216)==4*phase and mm%13==0 and mm%169
        assert 3*(m-H-1)>=X and m<=X
        D=a*c+b*q
        results=[]
        for Z in (m-H-1,m-H,m-1,m):
            hi=isqrt(Q*(4*(Z+H)+48-Q)-576)
            lo=isqrt(Q*(4*Z+48-Q)-576)
            left,right=(lo+1,hi) if sign>0 else (-hi,-lo-1)
            results.append(count(left,right,D,M*Q))
        assert results==[0,1,1,0]
assert F(1,26)-F(1,30)==F(1,195)
assert F(5,12)*F(2,25)==F(1,30)
print("Prime-square blocks: one nontrivial block of 17, versus 272 trivial exceptional residues.")
print("Certified native large-square row and both exact phase/branch counts 0,1,1,0.")
