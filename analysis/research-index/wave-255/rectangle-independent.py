from fractions import Fraction as F
from math import gcd,lcm,prod

def frac_score(a,b):
    return (17*(a+b)+5*max(a,b))/20
alo,ahi,blo,bhi=(F(v,1000) for v in (430,431,572,573))
assert (ahi-alo)*(bhi-blo)==F(1,10**6)
assert (alo+blo,ahi+bhi)==(F(501,500),F(251,250))
raw=frac_score(ahi,bhi)
assert raw==F(19933,20000) and raw+F(1,800)==F(9979,10000)
assert F(399,400)<F(998,1000)<F(999,1000)
assert frac_score(F(370,1000),F(640,1000))>1

W,a=695533608,644012603
s,t=3**10+5**8,3**12+5**8
assert t-s==8*3**10 and W%(8*27)==0
assert gcd(a-s,W)==gcd(a-t,W)==gcd(a-s,t-s)==1
print('Native cell: determinant chamber g=1 throughout; raw rectangle exponent 9979/10000')

# CRT density by exact enumeration on a full period of a different native cell
# with both cell-fixed and free determinant primes.
s,t=3**6+5**2,3**10+5**12
g,u,v=67*4339,23,47
delta=(t-s)//g
assert (t-s)==g*delta and delta==840
z0,Wg=gcd(W,g),W//gcd(W,g)
assert (a-s)%z0==0
rho=((a-s)//z0)*pow(g//z0,-1,Wg)%Wg
assert gcd(rho,gcd(Wg,delta))==1 and gcd(u*v,Wg*delta)==gcd(u,v)==1
P=Wg*u*v
res=rho
while res%u: res+=Wg
while res%v!=delta%v: res+=Wg*u
period=lcm(P,2*3*5*7)
points=[z for z in range(res%P,period,P) if gcd(z,delta)==1]
density=prod(F(p-1,p) for p in (2,3,5,7) if Wg%p)
assert len(points)==F(period,P)*density
assert density==F(4,5)
print('Independent full-period determinant control: exact free-prime factor 4/5')

def mu_minus(n):
    count=0
    for p in range(2,n+1):
        if n%p==0:
            n//=p
            if n%p==0 or p%4!=3:
                return 0
            count+=1
        if n==1: break
    return (-1)**count

def mu(k):
    n=k
    ct=0
    for p in range(2,k+1):
        if n%p==0:
            n//=p
            if n%p==0: return 0
            ct+=1
        if n==1: break
    return (-1)**ct
U,V=range(20,81),range(55,121)
for M in (1,3,35,216):
    direct=sum(F(mu_minus(u)*mu_minus(v),u*v) for u in U for v in V
               if gcd(u*v,M)==gcd(u,v)==1)
    ans=0
    for k in range(1,81):
        if gcd(k,M)>1 or not mu_minus(k):
            continue
        ans+=F(mu(k),k*k)*prod(
            sum(F(mu_minus(u//k),u//k) for u in axis if u%k==0 and gcd(u//k,M*k)==1)
            for axis in (U,V))
    assert ans==direct
print('Literal signed coprimality inversion matches four exact finite ledgers')
