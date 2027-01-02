"""Here: python3 -I -B -S code/loggrid.py | cmp - code/receipts/loggrid.txt"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bisect import bisect_right
from math import ceil,prod,isqrt
from fractions import Fraction as F
from functools import lru_cache
from moments import logbounds,fk
from gapcover import powup,root,table,bound
R=1<<96
T=4
limit=608
lnlo=F(693,1000);lnhi=F(694,1000)
def up(a,b):return (a-1)//b+1
p0=fk.primes_upto(1<<17)[1:]
def constants():
    assert lnlo<logbounds(2)[0]<logbounds(2)[1]<lnhi
    # Harmonic mass over odd half intervals.
    H=[F(1),F(1,3),F(534,1000),F(455,1000),F(405,1000),F(377,1000),F(365,1000)]
    for i in range(1,128):
        assert sum(F(1,h)for h in range(i//2+1,i+1) if h%2)<=H[i.bit_length()-1]
    assert lnhi/2+F(2,128)<H[-1]
    assert sum(max(0,h-H[-1]) for h in H)==F(946,1000)
    # Sum of log l/l on Y/2 < l <= Y. Prime endpoints up to 131072.
    v=[0]
    for l in p0:
        v.append(v[-1]+up(lnhi.numerator*R*(l**32).bit_length(),32*l*lnhi.denominator))
    g=max(v[i+1]-v[bisect_right(p0,l//2)] for i,l in enumerate(p0))
    assert g*100<77*R
    # Using endpoints and integral in partial summation for larger Y.
    assert lnhi+F(45,100*16)*F(5,2)<F(77,100)
    assert F(5,6)**4<F(1,2)
    # Higher prime powers, b_1(l^a)<=2 for a>=2
    h=0
    for t in range(3,257,2):
        h+=2*logbounds(t,15)[1]*(2*t-1)/(t*(t-1)**2)
    # bound the rest on all integers by 4.1 log(t)/t^2
    assert 2*2*F(257,256)**2<=F(41,10)
    h+=F(41,10)*(8*lnhi+1)/256
    assert h+F(77*3,100)<5
    assert F(45,100)*(6+F(4,16*lnlo))/(16*16*lnlo)<F(17,1000)
    # measure comparison for q>V
    def H3(x):return 1+3*x+3*x*x/2+x**3/6
    assert H3(F(153,1000)*lnhi*96)<F(45,100)*H3(F(153,1000)*lnhi*256*F(64,100))
    assert H[-1]+F(946,1000)*5/(90*lnlo)<F(45,100)
    print('checks odd intervals, prime intervals',len(p0),'max x1e6',ceil(F(g*10**6,R)),
          'powers x1e6',ceil((h+F(77*3,100))*10**6))
def factor(w,j):
    return F(365,1000)+F(946*77,100000)*(2**w-1)/((j-6)*lnlo)
def mass(w,n=limit):
    # Coefficientwise majorant after shifting prime reciprocal masses left.
    t=n*T;B=2**w-1
    big=[0]*(t+1);g=[0]*(t+1);g[0]=R
    for p in p0:
        if p>=1<<16:break
        m=(p**T).bit_length()-1
        if p<=127:
            a,b=(4**w-3**w,3**w) if p<=31 else (B,1)
            for i in range(t,m-1,-1):
                g[i]+=up(g[i-m]*a,b*p)
        else:
            big[m]+=up(B*R,p)
    big[T*16]+=up(B*R*17,1000)
    for i in range(16*T,t+1):
        # alternating upper bound on log(1+1/i)
        big[i]+=up(B*R*(6*i*i-3*i+2),6*i**3)
    h=[0]*(t+1);h[0]=R
    small=next(i for i,x in enumerate(big) if x)
    v=[i*x for i,x in enumerate(big)]
    for i in range(1,t+1):
        h[i]=up(sum(v[k]*h[i-k] for k in range(small,i+1)),i*R)
    for i in range(1,t+1):h[i]+=h[i-1]
    return [up(sum(g[i]*h[j*T-i] for i in range(j*T+1)),R) for j in range(n+1)]
def moment(w,j,m):
    assert j>=256
    return F(365,1000)*18**w+F(m,R*(2**w))*factor(w,j)

params=[
(256,142,342),(264,143,341),(272,144,341),(280,145,341),
(288,146,340),(304,148,339),(320,150,338),(352,152,336),
(384,154,335),(416,156,334),(448,157,333),(512,159,331),(576,160,330)]
def piece(j,u,v,z,m):
    u,v,z=map(lambda x:F(x,1000),(u,v,z))
    assert j>=256 and F(14,100)<=u<=F(164,1000)
    assert F(329,1000)<=v<F(36,100) and v>=2*u and v>=F(1,4)+3*z/4
    assert j*(u-z)>2
    l=lnlo*j
    r=powup(-u*j)/l+F(32,10)*powup((2*u-F(1,2))*j)
    r+=20*powup((v-F(1,2))*j)/l
    first=F(21,2)*powup(z*j)*root(moment(5,j,m)*r**4,5)
    h=F(153,1000)*lnhi*j*(1-v)
    H=1+3*h+F(3,2)*h*h+h**3/6
    square=F(45,100)*F(134,10)*F(605,100)*H*min(F(j,255),1/v)/v
    square*=powup((u+z-v)*j)
    return first,square
def tiny(m):
    # Independent integer multiplications over all odd n <= 2^19,
    # with the five-moment weights, and the convolution b_1.
    L=19;B=1<<L
    t=[1]*(B//2)
    for p in range(3,B,2):
        if t[p//2]!=1:continue
        for n in range(p,B,2*p):t[n//2]*=p
    scale=3**50
    V=1<<64
    G=[0]*(L+1);E=G.copy();A=G.copy();H=G.copy()
    rad={1:(1,1,0,0)}
    for p in range(3,B,2):
        if t[p//2]!=p or p in rad:continue
        # A squarefree integer, find its smallest factor.
        k=next((r for r in p0 if r*r<=p and p%r==0),p)
        u,v,s,b=rad[p//k]
        if k<=31:
            rad[p]=(u*4**5,v*(4**5-3**5),s+1,b)
        else:
            rad[p]=(u*32,v*31,s,b+1)
    for i,d in enumerate(t):
        n=2*i+1;j=n.bit_length()
        a,b,x,y=rad[d]
        G[j]+=up(a*V,(3**(5*x))*n)
        if d==n:E[j]+=b*3**(50-5*x)*V//n
        # Compute b_1 directly and compare with I*tau.
        h=r=1;q=n
        for l in p0:
            if l*l>q:break
            if q%l:continue
            k=0
            while q%l==0:q//=l;k+=1
            r*=k+1
            h*=((5 if k==1 else 4) if l<=31 else (3 if k==1 else 2))
        if q>1:r*=2;h*=5 if q<=31 else 3
        H[j]+=h*V//(n*3**x)
        A[j]+=up(4**x*2**y*r*V,3**x*n)
    for j in range(7,L+1):
        # Contributions at n=1 are in bin 1.
        e=sum(E[:j+1])
        assert e+2**j<=m[j]*scale*V//R
        assert G[j]*scale<=e*factor(5,j)
        assert A[j]<=sum(H[:j+1])*(F(365,1000)+F(946,1000)*5/((j-6)*lnlo))
    print('odd integers',len(t),'support checks',L-6,'PASS')
def mktable():
    constants()
    # Also check the magnitude quoted for moment four.
    a=mass(4,256)
    print('moment4 j=256 <=',ceil(moment(4,256,a[256])))
    m=mass(5)
    assert m==sorted(m)
    tiny(m)
    print('j u v z ceil(moment5) x1e15 first and tangent (5000 times square)')
    s1=s2=0
    for i,(j,u,v) in enumerate(params):
        b=params[i+1][0] if i+1<len(params) else limit+1
        z=next(r[3]for r in table[::-1]if r[0]<=j)
        assert not any(j<r[0]<b for r in table)
        prices=[piece(t,u,v,z,m[t]) for t in range(j,b)]
        x=sum(ceil(t[0]*10**15) for t in prices)
        # Use at least 24 decimal places on the square.
        y=sum(ceil(r[1]*10**24)for r in prices)
        print(j,u,v,z,ceil(moment(5,j,m[j])),x,ceil(F(y,200000)))
        s1+=x;s2+=y
    for row in [(limit+1,*table[3][1:])]+table[4:]:
        j,u,v,z,w,s=row
        _,x,y=bound(row)
        print(j,u,v,z,'tail',ceil(x*10**15),ceil(y*5000*10**15))
        s1+=ceil(x*10**15);s2+=ceil(y*10**24)
    price=F(s1,10**15)
    sq=F(s2,10**24)
    print('upper first x1e15, square x1e24',s1,s2)
    print('tangent x1e12',ceil((F(1,20000)+5000*sq)*10**12))
    print('spent x1e12',ceil((price+F(1,20000)+5000*sq)*10**12))
    print('PASS')
if __name__=='__main__':mktable()
