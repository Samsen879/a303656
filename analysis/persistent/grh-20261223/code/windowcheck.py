"""Here: python3 -I -B -S code/windowcheck.py | cmp - code/receipts/windowcheck.txt"""
from fractions import Fraction as F
from math import isqrt,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from plainpower import up2,entries
from primecheck import strips
from complement import loglo,loghi
from charged import floorroot
from ninthpower import params,extra
from windoweta import inv
r=Path(__file__).parent/'receipts'
pr=[i for i in range(3,5001,2) if all(i%j for j in range(3,isqrt(i)+1,2))]
def upper(m,s,K,cap):
    # Independent convolution: reverse order and round each intermediate coefficient up.
    Q=1<<512
    w=[Q]
    for p in reversed(pr):
        if p>541:continue
        h=(p**64).bit_length()-1
        assert 2**h<p**64<2**(h+1)
        a,b=(4**m-3**m,p*3**m) if p<32 else (2**m-1,p)
        n=len(w);w.extend([0]*h)
        for i in range(n-1,-1,-1):
            w[i+h]+=(w[i]*a+b-1)//b
    assert len(w)==46590
    R=1<<95
    k=s.denominator*64
    d=1+floorroot(R**k//(2**s.numerator),k)
    assert (d-1)**k<<s.numerator<R**k<=d**k<<s.numerator
    v=Q;z=0;t=0
    for x in w:
        z+=x;t=max(t,z*v)
        v=(v*d+R-1)//R
    assert t*10000<=2*Q*Q*cap,(cap,ceil(F(t*10000,2*Q*Q)))
    # A second tail with a longer partial sum.
    n=8191
    b=2**m-1
    zeta=sum(inv(i,s)[1] for i in range(1,n+1,2))+inv(n,s)[1]*n/(2*s)
    lg=loghi(F(cap,10000))+b*loghi(zeta)
    for p in pr:
        a,c=inv(p,s)
        lg+=b*loghi(1-a)
        if p>541:lg+=loghi(1+b*c)
    assert lg<loglo(K**m-36**m*up2(-64*s-1))
    print('verified',m,'cap x1e4',cap,'log x1e10',ceil(lg*10**10),'K',K)
def verify():
    upper(7,F(1,4),60,339519323058)
    upper(9,F(23,50),32,165066861038644)
    # Independent directed upper bounds of the final prices with integer-root bisection.
    def powup(q,x):
        s=10**45
        y=F(q)**x.numerator*s**x.denominator
        return F(floorroot(y.numerator//y.denominator,x.denominator)+1,s)
    U=10**48;pool=[2*U]
    for k in range(120):pool.append(1+isqrt(pool[-1]*U))
    def twoup(x):
        n=x//1;d=ceil((x-n)*2**120);a=U
        for k in range(121):
            if (d>>(120-k))&1:a=(a*pool[k]+U-1)//U
        return F(2)**n*F(a,U)
    def series(j,x,d=0):
        assert x>d
        return twoup(-j*x)/(1-twoup(d-x))
    def first(j,k):
        return 300*powup(F(351,693*j),F(6,7))*F('.8641')*twoup(F(3*(121-k),32))*series(j,F(5,56))
    v,_=strips();count=0
    for line in (r/'windoweta.txt').read_text().splitlines():
        z=line.split()
        if z[0]=='J':
            j=int(z[1]);k=int(z[3])
            assert 226<=j<=256 and 0<=k<=80
            start=F(sum(sum(v[t][:k]) for t in range(j,320)),10**28)+first(320,0)+first(j,k)
        if z[0]!='plan':continue
        i=int(z[1])
        s,h,gc,gp=(params+extra)[i]
        w=F(8,9);a=F(23,450);b=w*s-1+a
        x=160*powup(F('1.27'),w)*F('.273')*series(j,w/2-a-F(827,450)*h)
        y=160*powup(F(1,18)/b+F('0.00001'),F(1,9))*powup(gc,w)*series(j,b*h-a,w/100)
        nz=5*294*45*gp*twoup(F(11,75))*series(j,F(11,75),F(1,100))
        pay=ceil(10**8*(start+x+y+nz+F(1,10**30)))
        assert int(z[7])==pay
        assert [a-pay for a in entries(j)]==list(map(int,z[9:]))
        count+=1
    assert count==28
    print('all budgets',count,'PASS')
if __name__=='__main__':verify()
