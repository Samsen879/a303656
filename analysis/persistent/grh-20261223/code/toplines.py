"""From here: python3 -I -B -S code/toplines.py >.work/toplines.csv"""
from pathlib import Path
import sys
from math import gcd
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from nearhalf import fk

N,A,E=1<<32,1024,512
def up(a,b):
    return -(-a//b)

def factor(d):
    lo,hi=N-1,2*N
    goal=1<<(32*E+d)
    while hi-lo>1:
        u=(lo+hi)//2
        if u**E<goal:lo=u
        else:hi=u
    assert (hi-1)**E<goal<=hi**E
    return hi

def table(kmax):
    w=[factor(i) for i in range(E)]
    def power(d):
        h,b=divmod(d,E)
        return w[b]<<h if h>=0 else up(w[b],1<<(-h))
    s=[0]*(kmax+1)
    for p in fk.primes_upto((1<<16)-1):
        if p>2:s[p.bit_length()-1]+=up(4*N,3*p) if p<=31 else up(2*N,p)
    for k in range(16,kmax+1):s[k]=up(4*N,k)
    Z=[[] for i in range(kmax+1)]
    for d in range(1,E):
        a=0
        for k in range(1,kmax+1):
            m=power((k+1)*d)-N
            h=N-power(k*(d-E))
            assert min(h,m)>0
            a+=up(A*s[k]*m*1000,N*h*693)
            Z[k].append(a)
    return Z

def threshold(k,b,top,row):
    gap=87+2*k.bit_length()+(2*b-k if top else k)
    if top and k>=86+2*b:return 0,0
    y,d=min((up((gap*A+(a<<b))*E,d*A),d) for d,a in enumerate(row,1))
    return y+(k+1 if top else 0),d

def verify():
    # Small physical zero points, allowing signed primitive directions.
    n=0
    for p in fk.inert_primes(7,25000):
        h,g=fk.periods(p);D=h*g//gcd(h,g)
        if D==1:continue
        q=max(fk.factorize(D))
        left={};a=1
        for x in range(min(h,50)):
            left[a]=x
            a=a*9%p
        points=[(left[z],y) for y in range(min(g,50)) if (z:=pow(25,y,p)) in left]
        for u,v in [(1,0),(0,1),(1,-1),(1,1),(1,2),(2,1),(2,-1),(1,-2)]:
            e=fk.order(pow(9,u,p)*pow(25,v,p)%p,p)
            assert D%e==0
            for x,y in points:
                assert (v*x+u*y)%(D//e)==0
                n+=1
        if h%q==0 and g%q!=0:assert D//g%q==0
    print('primitive line projections',n,file=sys.stderr)
    assert n>10000

if __name__=='__main__':
    verify()
    # Rational sufficient inequalities in sections 3 and 5--7.
    assert sum(F(1,j*j) for j in range(2,6))+F(1,5)<F(2,3)
    assert 2*sum(F(1,(2*j+1)*3**(2*j+1)) for j in range(3))>F(693,1000)
    assert 8*(1+F(7,12)+F(2,16))+F(1,16)<16 and F(7,12)**2>F(1,3)
    assert 2*F(100,271)**2*F(500,498)*(1+F(4,498))<F(28,100)
    assert 1-F(2+12*7,500)>F(8,10) and 18-2*(1+F(18,500))-6>9
    price=F(1415,2000*2047**2)+F(8,2**27)+F(7,2**80)+F(1,2**167)+F(654,10**11)+F(1,2**39)
    assert F(1,2**22)-price>F(3426,10**12)
    Z=table(144)
    print('b,k,plus,dplus,minus,dminus')
    for b in range(1,9):
        best=(0,0)
        for k in range(1,145):
            x=threshold(k,b,True,Z[k]);y=threshold(k,b,False,Z[k])
            best=max(best,(x[0],k))
            print(b,k,*x,*y,sep=',')
        print('b, max, last k',b,*best,file=sys.stderr)
