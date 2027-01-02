"""Here after both pilots: python3 -I -B -S code/mixed.py test"""
from pathlib import Path
import sys,subprocess
from math import ceil,lcm,gcd
from fractions import Fraction as F
from bisect import bisect_right
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cost39 import readcost,ray,cuts,inflate,fk,toy,profile,root
from mainterm import root_up
Q=2**18;betaunit=2**32;scale=2**44
def div(n,d):return -(-n//d)
def step(p):return (p**10).bit_length()
def fld(p):
    b=step(p)
    s=F(p*p-1,p*p-p-1);I=inflate(p);w=I*s
    eta=F(1,p-1+F(p*b,380))
    vals=[]
    for i in (p-I,p-1):
        z=i*s/p*(1+eta)/(1+w*eta)
        assert 0<z<1
        vals.append(ceil(z*betaunit))
    assert eta<=F(1,p-1)
    return b,vals
def vectors(groups,j):
    n=1200
    a=[min(scale,root_up(2**((45-j)*10+i),10),
                 div(10000*j*scale,10000+963*i)) for i in range(n+1)]
    for p in fk.primes_upto(min(Q,max(groups)))[1:]:
        b=step(p)
        # Forward recurrence in reverse-indexed array.
        t=a[::-1];v=[div(t[0],p-1)]
        for i in range(1,n+1):
            pos=max(i-b,0)
            v.append(div(t[pos]+v[pos],p))
        k=p*p-p-1
        x=[q+div(p*q,k) for q in reversed(v)]
        if p in groups:yield p,x
        if p<=31:a=[y+z+div(z,3) for y,z in zip(a,x)]
        else:a=[y+z+z for y,z in zip(a,x)]

def reference(groups,j):
    answer=[[0,0] for _ in cuts[:-1]]
    for q,x in vectors(groups,j):
        s=bisect_right(cuts,q)-1
        for row in groups[q]:
            r,w=ray(row)[0][2]
            # C++ handles r>30000001 by trial factors followed by spf.
            # Both stages process the factors in increasing order.
            divs=[(0,betaunit)]
            for p,a in sorted(fk.factorize(r).items()):
                b,y=fld(p)
                prev=divs[:]
                for i in range(1,a+1):
                    divs.extend((z+b*i,div(v*y[int(i>1)],betaunit)) for z,v in prev)
            assert all(a<400 for a,u in divs)
            m=sum(div(x[a]*u,betaunit) for a,u in divs)
            answer[s][int(row[0]>2**38)]+=w*m
    return answer
def compatible(r,s):
    assert list(r)==list(s)
    for i,v in r.items():assert all(s[i][k]==z for k,z in v.items())
def test():
    g=toy()
    with open('.work/mixrates.csv','w') as f:
        subprocess.run(['.work/mixed8_4_0_4','256','128','0','35','2','18','.work/mix'],
              stdout=f,stderr=subprocess.DEVNULL,check=True)
    a=readcost('.work/mixrates.csv')
    compatible(readcost('.work/mix.csv'),a)
    compatible(readcost('.work/cost8_4_0_4.csv'),readcost('.work/mixed8_4_0_4.csv'))
    pr=fk.primes_upto(Q)[1:]
    assert len(pr)==22999 and all(fld(p)[0] for p in pr)
    print('compatible; local factors through',pr[-1],'PASS',flush=True)
    for j in (38,39):
        z=reference(g,j)
        for i,row in a.items():
            assert [row[k+str(j)] for k in 'AB']==z[i],(i,row,z[i])
        print('mixed bound column',j,'PASS',flush=True)
def direct():
    # Independent sum over complete *finite* sets of orders, using an
    # upper step function for the payoff and every specified e divisor.
    qs=(3,5,7,11,13)
    m=2**51
    for j,b0 in ((38,5159),(39,6501)):
        assert b0**3<2**(j-1)
        many=0;cells=0
        for q,x in vectors(qs,j):
            es=[e for e in range(1,151,2) if all(p<q for p in fk.factorize(e))]
            dct=dict.fromkeys(es,0)
            def local(p):return F(p*p-1,p*p-p-1)
            def rec(r,i,u):
                nonlocal many
                d=q*r
                while d<=m:
                    many+=1
                    h=(d**30).bit_length()-1
                    v=F(30*j,max(30*j,30+h))*min(F(1),F(d,2**(j-1)))
                    # Upper round per term; compare against the infinite-sum bound.
                    z=ceil((1<<100)*u*local(q)*v/d)
                    for e in es:
                        if r%e==0:dct[e]+=z
                    d*=q
                for k in range(i,qs.index(q)):
                    p=qs[k];w=r*p
                    while q*w<=m:
                        rec(w,k+1,u*inflate(p)*local(p))
                        w*=p
            rec(1,0,F(1))
            for e,z in dct.items():
                a=0;y=betaunit;u=F(1)
                for p,k in sorted(fk.factorize(e).items()):
                    b,c=fld(p);a+=k*b;y=div(y*c[int(k>1)],betaunit)
                    u*=p**k/inflate(p)-p**(k-1)/inflate(p**(k-1))
                assert z*u/(1<<100)<=F(div(x[a]*y,betaunit),scale)
                cells+=1
        print(j,'orders',many,'(q,e)',cells,'PASS')
if __name__=='__main__':
    if sys.argv[1]=='test':test()
    elif sys.argv[1]=='direct':direct()
    else:raise ValueError
