# Here, after compiling common_cf.cpp: python3 -I -B -S code/check_common_cf.py
from fractions import Fraction as F
from subprocess import check_output, DEVNULL

# Independent bounds via the power series for 2 atanh.
def logbox(a):
    x=F(a-1,a+1)
    s,p=F(0),x
    for j in range(2048):
        s+=2*p/(2*j+1)
        p*=x*x
    return s,s+2*p/(4097*(1-x*x))
a,b=logbox(3)
c,d=logbox(5)
lo,hi=a/d,b/c
assert 0<lo<hi<1 and hi-lo<F(1,1<<2200)
def standard(n):
    f=(lo * (1<<(2*n)))//1
    assert f==(hi*(1<<(2*n)))//1
    a,b=1<<(2*n),f
    q,r,u,v=1,0,0,1
    mx,s=0,0
    while a.bit_length()>n+4 and b:
        k,t=divmod(a,b)
        a,b=b,t
        mx=max(mx,k)
        s+=1
        q,r=k*q+r,q
        u,v=k*u+v,u
    assert abs(q*f-u*(1<<(2*n)))==b
    return [n,q.bit_length(),u.bit_length(),b.bit_length(),q%1000000007,u%1000000007,s,mx]
cases=[512,495,401,310,278,201,128,100,80,65,64]
lines=check_output([".work/common_cf",*map(str,cases)],stderr=DEVNULL,text=True).splitlines()
assert len(lines)==len(cases)
for n,line in zip(cases,lines):
    assert list(map(int,line.replace("residual bits","rb").split()[1:16:2]))==standard(n), (line,standard(n))
M=1<<128
l,r=(M*lo)//1,(M*hi)//1+1
for m in range(1,20001):
    v=(m*r+M//2)//M
    assert (abs(m*l-v*M)-m*(r-l))*(m<<26)>M
assert F(1,52136342)-F(16,2**34)>F(1,2**26)
assert F(455,1000)*F(159,100)*(1<<27)+2<100000000-17
assert 3**100<2**159
assert 2**30*(3**16)**2 < 3**(3**16//100)
assert 2**26*4*4 == 2**30
print('GMP vs rational atanh and exact Euclid',len(cases),'denominators brute checked',20000)
# Check worst cases for the explicit AGM comparison, without logarithms.
for n in [64,65,126,512,10**3,10**6,10**8,1<<28]:
    j=(2*(n+80)+2)//3
    k=(n+81)//2
    assert 3*j>=2*(n+80) and 2*k>=n+80
    assert max(j,k)<=n+80
    assert 4*(1+2*(n+81))*16 < 2**50
    assert 2*(2*200+1)<2**18
print('endpoint checks',8)
