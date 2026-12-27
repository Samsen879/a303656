# Replay: python3 -I -B -S code/multiwindow_limit.py
from itertools import product
from fractions import Fraction as F
from math import comb, gcd, lcm, isqrt
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from inverse_jets import basis,tri
from rms_window import lift,log
from decimal import Decimal, localcontext

def slope(m,c):
    p=1
    while 9**(p-1)<25**m:p+=2
    assert 9**(p-3)<25**m<9**(p-1)
    n=pow(p,-1,m);z=(p*n-1)//m
    for k in [m,2*m,3*m]:
        for j in range(1,k+1):
            for i in range(p*j//m-2,p*j//m+3):
                A=p*j-m*i;B=z*j-n*i
                assert B*B-2*A*A!=0
                # Check |j theta - i|>1/(20k) over Q(sqrt(2)).
                a=2*(20*k*A)**2+(20*k*B)**2-2*m*m-n*n
                b=2*((20*k)**2*A*B-m*n)
                assert (a>0 and (b>=0 or a*a>2*b*b)) or (b>0 and a*a<2*b*b)
                c['gaps']+=1
    return p,n,z

def system(a,b,q,c):
    for s,k in [(4,4),(6,5),(7,5)]:
        O=tri(k-1);E=tri(s-1)
        for m in (0,1,2):
            T=tri(s-m-1)
            if m:G={(m,0):b-1,(m-1,1):1-a}
            else:G={(0,0):1-a,(1,0):1}
            R=len(O)+len(T)-len(E)
            if R<=0:continue
            rows=[[comb(i,u)*comb(j,v) for i,j in O]+
                  [G.get((u-i,v-j),0) for i,j in T] for u,v in E]
            B=basis(rows)
            assert len(B)>=R
            for y in B:
                assert any(y[:len(O)])
                value=sum(d*a**i*b**j for d,(i,j) in zip(y,O))
                assert value%q**s==0
                c['kernel']+=1
                c['nonzero']+=int(bool(value))
            c['systems']+=1

def main():
    c=Counter()
    for m in (32,64,128,256):
        p,n,z=slope(m,c)
        for v,t in product((2,3,5,7),(3,5,11)):
            L=v*t
            a=9**L;q=9**t-1;f=25**(L-t)
            D=lcm(q,6)
            # Use Decimal to locate, then certify both comparisons by rational intervals.
            with localcontext() as ctx:
                ctx.prec=150
                r=Decimal(2).sqrt()
                start=int(Decimal(a)**((p*r+z)/(m*r+n)))+1
            b0=f*pow(f,-1,D)
            b=b0+(-((b0-start)//(f*D)))*f*D
            r=lift(2).root()
            val=log(a)*(p*r+z)/(m*r+n)
            assert log(b-f*D)<val and log(b)>val and b>25**L
            assert b%6==1 and gcd(a,b)==1 and b%f==0 and (b-1)%q==0
            c['CRT']+=1
            if m==32:system(a,b,q,c)
    for v in range(2,80):
        for k in [128*v,1000*v+1,10**12*v]:
            s=4*v*k
            n=lambda j:j*(j+1)//2
            for m in [0,1,k//(16*v)]:
                R=n(k)+n(s-m)-n(s)
                assert R*4>=k*k and n(s)<=36*v*v*R
                c['short']+=1
    assert 40*(F(1,10**6)+F(8,10**8))<F(1,100)
    print(dict(c))
if __name__=='__main__':main()
