"""Here: python3 -I -B -S code/bridgetrunc.py | cmp - code/receipts/bridgetrunc.txt"""
from math import ceil
from fractions import Fraction as F
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bridgebound import coef,small,root,prices,sqhi,loglo,ehi,fk,Q,moments
from mainterm import local,Y,large,norms
from damp import grid,high,G,B,H,damped
def rawmean(cut):
    # No log damping. For C>4095 the two columns get reductions 4096 and 256.
    p=Y;i=0
    y=[F()for _ in small]
    for q in fk.primes_upto(Q)[1:]:
        while q>=small[i]:i+=1
        l,h=local(q,False,True)
        y[i]+=F(ceil(p*h),Y)
        p=ceil(p*l)
    k=18
    for stop in large:
        w=F()
        while k<min(120,stop):
            p=ceil(p*ehi(F(7,k)))
            w+=F(p,Y*k*2**k)
            k+=1
        if stop>120:w+=F(3*p,Y*120*2**120)
        y.append(w)
    return [coef*(sqhi(x)/4096+41*sqhi(z)/(16*10321*256))for x,z in zip(y,cut,strict=True)]
def qmean(cut):
    # DAMP with the 26..28 group split off.
    g=grid(root/'damp_262144_5_200.csv')
    w,count=high(root/'dampband_26.csv')
    def tile(k):
        return F(sum(g[k,i,j]*w[26,i,j]*(1+(i!=j))for i in range(9) for j in range(i+1)),G*B)
    p=H;l=0
    for k in (26,27):
        p=ceil(p*ehi(F(7,k)))
        l+=F(p,H*k*2**k)*tile(k)
    d=damped()
    assert d[2]>=l
    d[:3]=[F(),F(),l]
    vals=norms(([F()]*len(small)+d,cut),F('1.846'))
    return [x if k>=len(small)+2 else F() for k,x in enumerate(vals)]
def square(z):return sum(x*x for x in z)
def bill(label,norms,m,targets):
    t,V,pk,_=m
    y=[x*x for x in norms[:len(small)]]+[square(norms[len(small):])]
    E=sum(y)+t
    v=(sqhi(V)+2*sqhi(sum(u*b for u,b in zip(pk,y,strict=True))))**2
    print(label,'mean expectation variance x1e21',*(ceil(x*10**21)for x in (sqhi(sum(y)),E,v)))
    print('radius x1e9 upper failure x1e15')
    for r in targets:
        a=F(r)
        if a*a<=E:
            print(r,'small');continue
        print(int(a*10**9),ceil(v/(v+(a*a-E)**2)*10**15))
def off(m,mv,u,uv):
    # Cost from deleting C>=4096 on either side. The diagonal uses Markov.
    def grouped(a):return a[:len(small)]+[sqhi(square(a[len(small):]))]
    e=2*sum(x*y for x,y in zip(m,u,strict=True))
    v=4*sum(x*x*b+y*y*a+min(a*d,b*c)
            for x,y,a,b,c,d in zip(grouped(m),grouped(u),mv[2],uv[2],mv[3],uv[3],strict=True))
    print('C>=4096 direct mean norm, diag mean, off mean, off variance x1e21',*(ceil(x*10**21)for x in (sqhi(square(u)),uv[0],e,v)))
    print('cost limit, diag charged x1e9. total fail ceil x1e12')
    for budget in (50,100,150,190,200,250,300,400,500,700,1000):
        def fail(k):
            a=F(k,10**6)
            b=F(budget-k,10**6)
            assert b>e
            return uv[0]/a+v/(v+(b-e)**2)
        f,k=min((fail(k),k) for k in range(1,budget-ceil(e*10**6)))
        print(budget*1000,k*1000,ceil(f*10**12))
def run():
    y,z=prices(root/'bridgecenter.csv',True)
    ms=[coef*(sqhi(x)+41*sqhi(b)/(16*10321))for x,b in zip(y[:len(small)],z)]
    lg=norms(([F()]*len(small)+damped(),z),F('1.846'))[len(small):]
    mv=moments()
    bill('full',ms+lg,mv,['.075','.08','.085','.09','.091','.092','.093'])
    uv=moments(12)
    um=rawmean(z)
    off(ms+lg,mv,um,uv)
    bill('q>2^26',qmean(z),moments(0,26),['.0015','.002','.0025','.003','.004'])
if __name__=='__main__':run()
