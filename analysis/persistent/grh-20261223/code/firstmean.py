"""Here: python3 -I -B -S code/firstmean.py test .work/firstmean_105_4_113_10_test.csv
Here: python3 -I -B -S code/firstmean.py report code/receipts/firstmean_255255_12_30000000_16.csv
"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd,lcm,prod,ceil
from collections import Counter
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from center_tables import tail,fk
from rays import invI,fac
from blend import up,sq
from nonzerovar import S,rows
A=2**52;base=F(5001,10000)
def discount(d):
    parts=sorted(fac(d).items())
    if parts[-1][0]>97:return 0
    value=base
    for i,(l,k) in enumerate(parts):
        e=prod(r**n for r,n in parts[:i+1])
        point=(F(1,2)+F(84*e*e,10**6))*invI(e)
        limit=base*F(866026 if i+1<len(parts) and parts[i+1][0]<=31 else 707107,10**6)
        value=min(value,max(limit,point))
    return int(A*(base-value)/invI(d)/d)
def small(path):
    it=rows(path)
    R,N=105,48
    assert next(it)==['setup',R,4,113,10,N,A]
    prev=[ceil(base*A)*int(i==0 and gcd(2*a+1,R)==1) for i in range(N+1) for a in range(R)]
    total=0;checked=0;slack=0;ds=0
    for k,l in enumerate(fk.primes_upto(113)[1:],1):
        loss=[0]*len(prev)
        if l==97:
            count=0
            for d in range(3,2**10,2):
                if max(fac(d))>97:continue
                count+=1
                z=discount(d)
                if not z:continue
                i=min(N,sum(b*(p**4).bit_length() for p,b in fac(d).items()))
                assert next(it)==['discount',d,i,z]
                ds+=1
                for a in range(R):
                    if gcd(2*d*a+1,R)==1:
                        for h in range(i+1):loss[h*R+a]+=z
            assert next(it)==['covered',count,ds]
            check=next(it);assert check[:5]==['cut',97,R,k,0]
        post=[];step=[]
        for i in range(N+1):
            for a in range(R):
                kind,p,h,t,v,x=next(it)
                assert (kind,p,h,t)==('step',l,i,a)
                post.append(v);step.append(x)
        if l==97:assert post[1]==check[5]
        # Direct inverse sums on the preceding integer table, with exact geometric tails.
        b=(l**4).bit_length();r=1
        while pow(l,r+1,R)!=l%R:r+=1
        f=F(4,3) if l<=31 else F(2)
        for i in range(N+1):
            first=max(1,ceil(F(i,b)))
            den=l**(first-1)*(l**r-1)
            values=[(R*max(0,i-b*v),pow(l,v,R),
                      den//l**v if v<first else l**(first+r-1-v)) for v in range(1,first+r)]
            for a in range(R):
                n=i*R+a
                y=sum(prev[j+(m*a)%R]*u for j,m,u in values)
                delta=step[n]*den-y
                assert 0<=delta<4*den
                slack=max(slack,ceil(F(delta,den)))
                expected=prev[n]+ceil(f*step[n])-loss[n]
                if i:expected=min(expected,post[n-R])
                assert post[n]==expected
                checked+=1
        if l>97:total+=step[N*R+1]**2
        prev=post
    last=next(it)
    assert next(it,None) is None
    assert last==['total',k,total,max(prev[a] for a in range(R) if gcd(a,R)==1)]
    print('tested harmonic cells, integer slack, discounts, paid',checked,slack,ds,total,'PASS')
def report(path):
    it=rows(path);h=next(it)
    assert h[0]=='setup'
    _,R,u,Q,L,N,T=h
    assert u*38==N and T==A and Q>=10**6 and R in (15015,255255)
    assert F(866026,10**6)**2>=F(3,4) and F(707107,10**6)**2>=F(1,2)
    assert 31**2*(2+F(1,2**38))/2**38<F(84,10**6)**2
    assert F(1,2)+F(84,10**6)<base
    printed=next(it);assert printed[0]=='covered'
    print('R, u, Q, L, candidates, terms',R,u,Q,L,*printed[1:])
    cuts=[(251,17),(2500,13),(50000,11),(1300000,7),(7000000,5),(17000000,3)]
    stops=[(97,R)]
    for a,l in cuts:
        if R%l==0 and a<Q:stops.append((a,R));R//=l
    for a,r in stops:
        tag,p,n,cost,v,x=next(it)
        assert tag=='cut' and r==n and (p==a==97 or a<p and all(not fk.is_prime(y) for y in range(a+1,p)))
    tag,count,price,mx=next(it)
    assert tag=='total' and next(it,None) is None
    assert Q==30000000 and count==1857858
    main=F(price,A*A);rest=tail(F(mx,A)**2,Q,4,F(2),0)
    _,*data=rows(Path(__file__).parent/'receipts'/'nonzerovar_15015_251_12.csv')
    assert len(data)==1 and data[0][0]=='total'
    v=F(data[0][-1],S)+F(3610,10**12)
    print('main rest M B sum norm x1e18 up')
    print(*(up(x) for x in (main,rest,main+rest,v,main+rest+v,sq(main+rest+v))))
    return sq(main+rest+v)
if __name__=='__main__':(small if sys.argv[1]=='test' else report)(sys.argv[2])
