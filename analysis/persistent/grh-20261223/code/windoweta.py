"""Here: python3 -I -B -S code/windoweta.py | cmp - code/receipts/windoweta.txt"""
from functools import cache
from fractions import Fraction as F
from math import prod,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from plainpower import costs,params,entries,raw,up2,L,power,Z
from ninthpower import extra,terms
from primecheck import strips
from charged import fk,floorroot
from complement import loghi,loglo
pr=fk.primes_upto(5000)[1:]
grid=64
units=2**80
@cache
def window(r,sigma,cut=541):
    t=[1]
    den=1
    for p in pr:
        if p>cut:break
        h=(p**grid).bit_length()-1
        b=F(4,3) if p<=31 else F(2)
        u=(b**r-1)/p
        v,w=u.numerator,u.denominator
        den*=w
        c=[a*w for a in t]+[0]*h
        for k,x in enumerate(t):c[k+h]+=x*v
        t=c
    assert sum(t)==den*prod(1+((F(4,3) if p<=31 else F(2))**r-1)/p for p in pr if p<=cut)
    nu=sigma/grid
    n=units**nu.denominator<<nu.numerator
    v=floorroot(n,nu.denominator)
    assert v**nu.denominator<=n<(v+1)**nu.denominator
    b=units
    total=0;x=0;arg=0
    for i,m in enumerate(t):
        total+=m
        if total*units**2>x*b*den*2:
            x=(total*units**2+b*den*2-1)//(b*den*2)
            arg=i
        b=(b*v)//units
    return F(x,units),arg,len(t)
@cache
def inv(p,s):
    l=(s+1).numerator;b=(s+1).denominator
    v=floorroot(10**(16*b)//p**l,b)
    assert v**b*p**l<=10**(16*b)<(v+1)**b*p**l
    return F(v,10**16),F(v+1,10**16)
@cache
def estimate(r,s,cut=541):
    t=4095
    z=sum(inv(n,s)[1] for n in range(1,t+1,2))+F(t,2)/s*inv(t,s)[1]
    U=(2**r-1)*loghi(z)
    for p in pr:
        l,h=inv(p,s)
        U+=(2**r-1)*loghi(1-l)
        if p>cut:U+=loghi(1+(2**r-1)*h)
    W,arg,size=window(r,s,cut)
    U+=loghi(W)
    rest=36**r*up2(-64*s-1)
    a=1
    while a**r<=rest or loglo(a**r-rest)<=U:a+=1
    print('moment',r,'sigma',s,'bins',size,'arg',arg,'W x1e4',ceil(W*10000),
          'log x1e10',ceil(U*10**10),'K',a,flush=True)
    return a
def main():
    kr=estimate(7,F(1,4));kn=estimate(9,F(23,50))
    v,_=strips()
    full=[]
    for J in raw:
        t,amt,base=min((F(sum(sum(v[b][:k]) for b in range(J,320)),10**28)+
                        F(kr,93)*costs(J,*params[0],shift=F(121-k,8))[0],k,
                        F(sum(sum(v[b][:k]) for b in range(J,320)),10**28)) for k in range(81))
        end=F(kr,93)*costs(320,*params[0])[0]
        t+=end
        print('J',J,'eighths',amt,'first x1e12',*(ceil(10**12*x) for x in [base,t-base-end,end,t]))
        for i,p in enumerate(params+extra):
            x,y,z=terms(J,*p)
            v1=x*F(kn,48);v2=y*F(kn,48)
            s,h,gc,gp=p
            assert s>=F(9,5) and 64+J*h<J
            last=5*294*up2(64*F(3,25)+64*(s-1))*gc*L(J,s-1,F(1,100))
            assert last<F(1,10**30)
            total=ceil(Z*(t+v1+v2+z+last))
            print('plan',i,'x1e12',*(ceil(10**12*a) for a in [v1,v2,z]),'due',total,
                  'left',*(x-total for x in entries(J)))
if __name__=='__main__':main()
