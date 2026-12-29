"""Here: python3 -I -B -S code/cmpbound.py coarse | cmp - code/receipts/cmpboundcoarse.txt"""
from pathlib import Path
from math import ceil,gcd,prod,factorial
from collections import Counter
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cmpwave import S,W,local,data,phase,logint,logbounds,fk,root_up
from moments import divisors,fac
root=Path(__file__).resolve().parent/'receipts'
def counts():
    pairs=groups=terms=0
    for d in range(3,202,2):
        c=Counter(gcd(i,d) for i in range(d) for j in range(d) if gcd(i,j,d)==1)
        pairs+=sum(c.values());groups+=1
        e=fac(d)
        assert set(divisors(d))==c.keys()
        for a,z in c.items():
            t=fac(a)
            b=prod(F(p-int(0<t.get(p,0)<k),p+1) for p,k in e.items())
            assert b==F(a*z,sum(c.values()))==F((d//a)*c[d//a],sum(c.values()))
            terms+=1
        assert sum(a*z for a,z in c.items())==sum(c.values())*prod(1+k*F(p-1,p+1) for p,k in e.items())
    print('groups pairs marginals',groups,pairs,terms)
def trig(x):
    # Independent Taylor sum, no range reduction, 280 fractional bits.
    n=280
    a=r=1<<n;b=h=0
    for k in range(1,281):
        a,b=(-b*x)//(S*k),(a*x)//(S*k)
        r+=a;h+=b
    return r>>(n-W),h>>(n-W)
def verify():
    assert 32**281*2**230<factorial(281)
    assert (32*F(1,2)**61)/factorial(61)<F(1,2**240)
    assert 8*92**4*20<13*2**31 and 20*93**4<21*92**4
    assert F(4,3)*(F(17**2,2**54)+F(34*2**(39+13),2**98))+F(2**57*99**2,S)<F(1,2**36)
    assert (1<<39)*2*6541*(F(1,2**108)+F(2,S))<F(1,2**54)
    n=m=u=0
    for p in (3,7,31,251,997,65521):
        low,high=logbounds(p,96);lg=logint(p)
        assert high-low<F(1,2**200)
        assert max(abs(z*S-lg) for z in (low,high))<2**14
        for j in (-32,-4,0,5,32):
            x=j*S if abs(j)==32 else j*lg//3
            assert max(abs(a-b) for a,b in zip(phase(x),trig(x)))<2**30
            n+=1
        idx=next(i for i,(l,h,*_) in enumerate(data) if l<p<=h)
        a,t=data[idx][2:4];k,rows,top=local(p,10,a,t)
        for b,j in [(-4,0),(-1,7),(0,10),(3,9),(4,5)]:
            i=(4+b)*11+j
            for v in range(1,min(8,k)+1):
                # Evaluate each summand without using symmetry or a phase recurrence.
                q=1<<260
                z=F(root_up(q**100//p**(a*v),100),q)
                c=d=0
                for h in range(v+1):
                    w=F(p-int(0<h<v),p+1)*(1+F(p,p*p-p-1))
                    f=F(b*t*v,1000)+F(j*(2*h-v),6)
                    count=1
                    while abs(f)*lg>30*S:
                        f/=2;count*=2
                    r,s=trig(int(f*lg))
                    while count>1:
                        r,s=(r*r-s*s)//S,(2*r*s)//S
                        count//=2
                    c+=r*w*z;d+=s*w*z
                x,y=rows[i]
                assert max(abs(c-x[v]+x[v-1]),abs(d-y[v]+y[v-1]))<1<<(W-134)
                m+=1
        for i,j in ((0,54),(8,93),(12,42),(9,9)):
            x,y=rows[i];z,w=rows[j]
            # Use the identity with the finite endpoint correction.
            l=min(k,12);s1=s2=0
            for a0 in range(l+1):
                for b0 in range(l+1):
                    s1+=((x[a0]-(x[a0-1] if a0 else 0))*(z[b0]-(z[b0-1] if b0 else 0))-
                         (y[a0]-(y[a0-1] if a0 else 0))*(w[b0]-(w[b0-1] if b0 else 0)))*p**(l-max(a0,b0))
            for t0 in range(l+1):
                s2+=(x[t0]*z[t0]-y[t0]*w[t0])*(p**(l-t0)-(p**(l-t0-1) if t0<l else 0))
            assert s1==s2
            u+=1
    print('angles terms products',n,m,u)
def total(coarse=False):
    tail=(root/('cmptailcoarse.txt' if coarse else 'cmptail.txt')).read_text().splitlines()
    v=[];d=[]
    for i in range(5 if coarse else 6):
        line=(root/f'cmpwave{i}.txt').read_text().splitlines()
        assert line[-1]=='PASS'
        _,x,a,y,z,num,g,h=line[-2].split()
        assert _=='sum' and int(x)==i and int(a)==10 and int(z)==99
        l,r,alpha,theta,_=data[i]
        assert int(y)==len([p for p in fk.primes_upto(r) if p>l])
        q=80*(F(1,6)-F(alpha,100))
        au=F(root_up(1<<(96*q.denominator-q.numerator),q.denominator),2**96)
        val=(F('1.846')/(16*logbounds(2)[0]))**2*au*(F(int(num),S)+F(1,1<<36))
        assert ceil(val*10**15)==int(g) and root_up(ceil(val*10**30),2)==int(h)
        v.append(int(g));d.append(int(tail[-8+i].split()[-1]))
    a,b=map(int,tail[-9].split()[-2:])
    if coarse:
        v.append(0);d.append(int(tail[-3].split()[-1]))
    v.append(a);d.append(b)
    assert tail[-1]=='PASS' and sum(d[:-1])==int(tail[-2].split()[-1])
    for i,(a,b) in enumerate(zip(v,d)):print('terms',i,a,b)
    delta=F(root_up(sum(v)*10**15,2),10**15)
    mean=F('.066852305')+delta;diag=F('.000083090377')+F(sum(d),10**15)
    upper=mean*mean+diag
    print('total',sum(v),sum(d),int(delta*10**15),int(mean*10**15),int(diag*10**15),ceil(upper*10**15))
    print('Markov',ceil(10**12*upper/F('.026233379')))
if __name__=='__main__':
    counts();verify()
    if sys.argv[1:]!=['check']:total(sys.argv[1:]==['coarse'])
    print('PASS')
