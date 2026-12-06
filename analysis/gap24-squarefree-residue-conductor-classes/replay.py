from math import isqrt,gcd,prod
from fractions import Fraction as F
def prime(q):return q>=2 and all(q%d for d in range(2,isqrt(q)+1))
def iroot(n,k):
    a,b=0,1
    while b**k<=n:b*=2
    while b-a>1:
        c=(a+b)//2
        if c**k<=n:a=c
        else:b=c
    return a
M=216*13**2
exp=127;p=2**exp-1
assert prime(exp)
ll=4
for i in range(exp-2):ll=(ll*ll-2)%p
assert ll==0
Ps=[j for j in range(17,578) if prime(j)]
assert prime(104959) and 104959 not in Ps
v=104959*prod(Ps);q=p*v
assert gcd(v,p)==1 and q%M==1
n=iroot(q//4,12);X,H=27*n**30,9*n**20
assert p**125<=2**125*X**7 and 2**125*p**125>=X**7
minc=3*q//5; c=minc+(1-minc)%(M*p)
while gcd(c,q)>1:c+=M*p
Q=c*c+q*q
assert c%p==1 and q<=2*c and 4*c<=3*q and X**4<=Q**5<=4**5*X**4
u=(c-1)//p
for h in (1,17,p):
    phasep=(-24*h*pow(v,-1,p))%p
    phasev=(-24*h*pow(p,-1,v)**2*pow(u+pow(p,-1,v),-1,v))%v
    assert (phasep*v+phasev*p+24*h*pow(c,-1,q))%q==0
    if h==1:assert phasep!=0
def count(lo,hi,D,L):return (hi-D)//L-(lo-1-D)//L if lo<=hi else 0
for phase,a0,b0 in ((73,223,199),(181,61,37)):
    offset=b0+M*(((-24*pow(c,-1,q)-b0)*pow(M,-1,q))%q)
    for sign in (-1,1):
        target=sign*7*n**15
        b=offset+(target-offset+M*q-1)//(M*q)*(M*q);a=(24+b*c)//q
        f=(a-q)**2+(b+c)**2; m=f//4
        assert a*q-b*c==24 and a%M==a0 and b%M==b0
        assert f%(4*216)==4*phase and f%13==0 and f%169
        assert 3*(m-H-1)>=X and m<=X
        D=a*c+b*q
        counts=[]
        for Z in (m-H-1,m-H,m-1,m):
            lo=isqrt(Q*(4*Z+48-Q)-576);hi=isqrt(Q*(4*(Z+H)+48-Q)-576)
            interval=(lo+1,hi) if sign==1 else (-hi,-lo-1)
            counts.append(count(*interval,D,M*Q))
        assert counts==[0,1,1,0]
Bp,P,Y,A=F(2,5),F(7,125),F(1,2),F(1,300)
N,W=Bp-P,Y-P;K=(3*N-W)/7;S=2*K
assert 0<K<S<N
assert N-K==N-S/2==3*N/4+(K+W+S-2*N)/4
assert Bp+A+N-K==F(199,300)<F(2,3)
print("Certified squarefree native row, nontrivial p-CRT factor and both phases/radial branches.")
print("Exact AP counts 0,1,1,0; balanced bound exponent 199/300.")
