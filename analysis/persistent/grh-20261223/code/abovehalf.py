"""Here: python3 -I -B -S code/abovehalf.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primeindex import fk,fac,divisors,logbounds,phi

def constants():
    a,b=logbounds(2)
    assert a>F('.6931') and 2000*a-1>1385
    assert logbounds(15)[1]<F('2.71')
    assert F(64,225)-F(2560,2**24)>F('.2841')
    assert F('2.024')*(1-a-F(1,6)-F(1,20)+F(1,10**9))<F('.183')
    assert F(128,2**24)<F('.0001')
    assert F('1.012')*8+16*F(1,10**6)<9
    assert 2*F('.59')<F('1.3') and F('6.4')*2+1<100
    assert 200*F(1,10**10)/F('.00019')<F('.00011')
    assert F('16.1')*F('1.13')*(F(1,10**6)+F('.00051')/2)/F('.4994')**2<F('.019')
    assert F('.284')-F('.183')-4*F('.0001')-F('.00011')-F('.019')>F('.08')
    assert (F('.001')-F('.000001'))/4/10**10>F(1,10**14)
    assert F('.99')*10**20/(12*10**14)>10**4
    assert F('3.141')-F('3.1406987637')>F(1,10**6)
    assert F('2.221')-F('2.2208093935')>F(1,10**6)
    assert F('.4995')+F('.0002')<F('.4999')
    assert F('.4995')+2*F('.0002')==F('.5')-F('.0001')
    # (t+1/4)(t+9/4)^2-(1+t)^2
    cf=[F(1,4)*F(9,4)**2-1,F(9,4)**2+F(9,8)-2,F(19,4)-1,F(1)]
    assert min(cf)>0
    print('cost and exponent checks; polynomial',*cf,'PASS')

def truecases(j):
    X=1<<j;L=1<<(j//2-2)
    counts=[0]*7
    seen=set()
    for ell in fk.primes_upto(2*L):
        if ell<=max(5,L):continue
        for v in range(1,X//(15*ell)+1,2):
            D=15*v;M=D*ell;p=2*M+1
            if p<=X or p>2*X or not fk.is_inert(p):continue
            counts[0]+=1
            half=[M//fk.order(u,p) for u in (9,25)]
            assert all(pow(u,M//g,p)==1 for u,g in zip((9,25),half))
            passed=all(gcd(g,15)==1 for g in half)
            direct=prod(1-int(pow(u,M//r,p)==1) for r,u in product((3,5),(9,25)))
            assert int(passed)==direct
            if not passed:continue
            counts[1]+=1
            if ell in fac(D):continue
            counts[2]+=1
            q=max(fac(D));Q=q**fac(D)[q]
            if Q>=ell:continue
            assert p not in seen
            seen.add(p);counts[3]+=1
            if q<=5:continue
            counts[4]+=1
            if max(half)>1:continue
            counts[5]+=1
            counts[6]+=int(D*D>p)
    assert counts[6]>0 and counts[3]==len(seen)
    if j<=20:
        pairs=sum(sum(L<s<=2*L for s in fac(p//2)) for p in fk.inert_primes(X+1,2*X) if (p//2)%15==0)
        assert counts[0]==pairs
    print('true scaled',j,L,*counts)

def select(D,W,n,seen):
    lists=defaultdict(list)
    for ell in fk.primes_upto(200000):
        if ell<=max(fac(D)) or ell in seen:continue
        M=D*ell;p=2*M+1
        if not fk.is_inert(p) or not all(fk.order(u,p)==M for u in (9,25)):continue
        t,=[t for t in range(1,W) if pow(9,t*(M//W),p)==pow(25,M//W,p)]
        assert gcd(t,W)==1
        lists[t].append((p,ell))
        if len(lists[t])>=n:
            seen.update(l for _,l in lists[t])
            return t,lists[t]
    raise ValueError((D,W,n))

def crt(t,a,v,b):
    return t+a*((v-t)*pow(a,-1,b)%b)

def evaluate(p,ell,D,W,t):
    M=ell*D
    # Exact projection in the finite field; preserve the signs separately.
    z=crt(1,2*D,0,ell)
    A=pow(3,z,p);B=pow(A,t,p)
    if pow(B,M,p)!=pow(5,M,p):B=p-B
    for old,new in zip((3,5),(A,B)):
        assert pow(old,M,p)==pow(new,M,p)
        assert pow(old,2*M//W,p)==pow(new,2*M//W,p)
        assert fk.order(old**2%p,p)==M and fk.order(new**2%p,p)==D
    assert pow(A,2*t,p)==pow(B,2,p)
    hits=0
    for i in range(D):
        k=((2*i+1)*pow(2*t,-1,D))%D
        assert (pow(A,2*i+1,p)+pow(B,2*k,p))%p==0
        assert (pow(A,2*i+1,p)+pow(B,2*(k+1),p))%p!=0
        hits+=1
    mixed=0
    for u,v in product(range(-7,8),repeat=2):
        if gcd(u,v)!=1:continue
        e=D//gcd(D,u+v*t)
        assert fk.order((pow(A,2*u,p)*pow(B,2*v,p))%p,p)==e
        for s in divisors(W):
            assert pow(9,u*M//s,p)*pow(25,v*M//s,p)%p==pow(A,2*u*M//s,p)*pow(B,2*v*M//s,p)%p
        mixed+=1
    return hits,mixed

def local(p,ell,D):
    M=ell*D;cases=first=high=hidden=0
    for m in (ell,3*ell,15*ell,ell**2,ell*3*5*7,ell*D,3*D):
        if m%p==0:continue
        for u,v in ((1,1),(gcd(ell,m),1),(1,gcd(ell,m)),(gcd(ell,m),gcd(ell,m)),(m,m)):
            def f(k,d):
                return int(k%2==1 and all(pow(p,k,n)==1 for n in (m,u*d,v*d)))
            for k in (1,2,3,5,7,9,15,ell):
                v0=f(k,M);v1=f(k,D)
                assert v1>=v0
                # p^k-1=(p-1)*sum; ell||p-1. Compare against integer
                # arithmetic for the smaller k, which include odd powers.
                if k<=15:
                    for d in (M,D):
                        assert f(k,d)==int(p**k%4==3 and (p**k-1)%lcm(m,u*d,v*d)==0)
                if v1>v0:
                    if k==1:first+=1
                    else:high+=1
                    hidden+=int(p<=m)
                    assert m%ell==0 and m.bit_length()<=k*p.bit_length()
                cases+=1
    return cases,first,high,hidden

def panel():
    seen=set();tot=Counter()
    for q in (7,11):
        tab=[]
        for r,Q in ((15,q),(45 if q==7 else 105,q),(15,q*q)):
            D=r*Q;W=gcd(r,3**5*5**5)
            n=min(7,Q//2)
            t0,slots=select(D,W,n,seen)
            # W contains the entire 3- and 5-primary parts of r.
            low=next(t for t in range(t0,r+1,W) if gcd(t,r)==1)
            top=[i for i in range(1,Q) if i%q][:n]
            for (p,ell),s in zip(slots,top):
                t=crt(low,r,s,Q)
                hits,mixed=evaluate(p,ell,D,W,t)
                tot.update(labels=1,hits=hits,mixed=mixed)
                tot.update(dict(zip(('local','first','high','hidden'),local(p,ell,D))))
            tab.append((Q,r,low,top))
        R=lcm(*(r for Q,r,t,v in tab))
        cells=Counter(tuple(i for i,(Q,r,t,v) in enumerate(tab) if (x-y*t)%r==0)
                      for x,y in product(range(R),repeat=2))
        assert sum(cells.values())==R*R
        T=q*q
        # Test actual unions for all deletion counts on all three D,
        # storing the top union as a bit mask.
        masks=[]
        for Q,r,t,slopes in tab:
            powers=[0]
            for s in slopes:
                powers.append(powers[-1] | sum(1<<(x*T+y) for x,y in product(range(T),repeat=2) if (x-y*s)%Q==0))
            masks.append(powers)
        for idx in product(*(range(len(mm)) for mm in masks)):
            value=F(0);bound=F(0)
            for sub,num in cells.items():
                mask=0
                for i in sub:mask|=masks[i][idx[i]]
                value+=F(num,R**2)*F(mask.bit_count(),T**2)**2
                tot['unions']+=1
            for i,(Q,r,t,slopes) in enumerate(tab):
                n=len(slopes);loss=F(2*(n-idx[i]),n)
                loss+=sum(F(gcd(r,r2),r2) for j,(_,r2,_,_) in enumerate(tab) if i!=j and idx[j])
                if idx[i]:bound+=F(n*n,4*Q**2*r)*(1-loss)
            assert value>=bound
            tot['bounds']+=1;tot['positive']+=int(bound>0)
    assert tot['first'] and tot['high'] and tot['hidden'] and tot['positive']
    print('panels',*sorted(tot.items()),'PASS')

if __name__=='__main__':
    constants()
    for j in (18,20,22,24,26):truecases(j)
    panel()
