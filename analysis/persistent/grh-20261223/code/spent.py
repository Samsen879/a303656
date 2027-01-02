"""Here: python3 -I -B -S code/spent.py"""
from fractions import Fraction as F
from math import prod,gcd,lcm
from collections import Counter
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,divisors
primes=(3,5,7)

def constants():
    for A in range(4,257):
        B=1<<(A+1)
        assert 1+9*F(3,2)*(2*A+1)<8192
        # Natural-log to log_2 conversions.
        assert 16<24*F('.693') and 54<78*F('.693')
        assert F(2)*B+4*A*B<1<<((A+1)*3)
        assert 2*B*(2*A+1)*(2*A+2)<1<<((A+1)*4)
        assert 5*(A+1)+1<B*B
        assert 5+24*B+A+1+30+52*B*B<56*B*B
    assert F(3,1)/(1-F(3,5))<8
    assert F(44*10,27)<32
    assert 60*(1<<20)==62914560
    assert F('.404')+F('.798')/9<F('.493')
    assert F(60*(1<<20)+128,1<<28)<F('.24')
    print('Euler, tail, cut constants A=4..256 PASS')

def weights():
    # Check local sums for prime powers and the nonnegative expansion.
    checks=0
    for p in (3,5,11,13,41):
        for R in (F(1),F('1.04'),F('1.21'),F('1.5')):
            x=R/p
            for c in (1,2):
                left=F(1);old=F(1)
                for a in range(1,9):
                    val=c*R**a
                    assert val>=old
                    left+=(val-old)/(p**(a-1)*(p-1))
                    old=val
                left+=c*(R-1)*x**8/((p-1)*(1-x))
                assert left==1+c*x/(1-x)-F(1,p-1)
                checks+=1
    for n in range(1,10000,2):
        for ell in (3,7,43):
            val=F(1)
            for p,b in fk.factorize(n).items():
                val*=F('1.3')**b*(2 if p<ell else 1)
            s=F(0)
            for d in divisors(n):
                s+=prod(((2 if p<ell else 1)*F('1.3')**a-
                        (2 if p<ell and a>=2 else 1)*F('1.3')**(a-1)
                        for p,a in fk.factorize(d).items()),start=F(1))
            assert s==val
            checks+=1
    print('positive expansions',checks,'PASS')

def history(i,j,out):
    old=(7,11,31,43,71,211)
    laws={1:{(0,0):F(1)}};alph={};D=1
    for q in primes:
        n=D*q
        row=[p for p in old if fk.top_prime(p)==q]
        assert all(n%lcm(*fk.periods(p))==0 for p in row)
        # Keep fixed targets. Trigger both cases of the history kernel.
        targets={p:(pow(3,i,p)+pow(5,j,p))%p for p in row}
        bad=set();ct=Counter()
        for a,b in product(range(n),repeat=2):
            if any((pow(3,i+2*a,p)+pow(5,j+2*b,p))%p==targets[p] for p in row):
                bad.add((a,b));ct[a%D,b%D]+=1
        nextlaw={};alph[q]={};density=F(0)
        for y in laws[D]:
            h=F(ct[y],q*q);alph[q][y]=h
            density+=laws[D][y]*h*h
            out['large' if h>F(1,4) else 'small']+=1
            for s,t in product(range(q),repeat=2):
                x=(y[0]+s*D,y[1]+t*D)
                if h<=F(1,4):ratio=0 if x in bad else 1/(1-h)
                else:ratio=(4*h-1)/(3*h) if x in bad else F(4,3)
                assert ratio<=1+2*h
                nextlaw[x]=laws[D][y]*ratio/(q*q)
        assert sum(nextlaw.values())==1 and 0<=density<=1
        laws[n]=nextlaw;D=n
    return laws,alph

def projections():
    test=(331,463,547,571,691,911,967,1231,1291,1723,1831,2011,2131,2311,2371,2591,2671,2731,3571)
    stat=Counter()
    for i,j in fk.CLASSES:
        laws,alph=history(i,j,stat)
        def moments(d,f):
            return sum(f(a,b)*v for (a,b),v in laws[d].items())
        assert sum(moments(prod(t for t in primes if t<q),lambda a,b:alph[q][a,b]**2) for q in primes)<1
        # Marginals on arbitrary subsets of low primes.
        marg={}
        for d in divisors(105):
            w=Counter()
            for (a,b),v in laws[105].items():w[a%d,b%d]+=v
            marg[d]=w
        for p in test:
            h,g=fk.periods(p);q=fk.top_prime(p);r=lcm(h,g)
            while r%q==0:r//=q
            assert 105%r==0 and q>7
            xs={pow(3,i+2*a,p):a for a in range(h)}
            for z in {0,1,(3**i+5**j)%p}:
                pts=[]
                for b in range(g):
                    x=(z-pow(5,j+2*b,p))%p
                    if x in xs:pts.append((xs[x],b))
                if not pts:continue
                eta={};vals={};cost={}
                for d in divisors(r):
                    a,b=gcd(h,d),gcd(g,d)
                    cnt=Counter((x%a,y%b) for x,y in pts)
                    eta[d]={key:F(num*a*b,h*g) for key,num in cnt.items()}
                    vals[d]=sum(v*eta[d].get((l%a,k%b),0) for (l,k),v in marg[d].items())
                    cost[d]=sum(x*x for x in eta[d].values())/(a*b*d)
                for d in divisors(r):
                    if max(fk.factorize(d),default=1)<min(fk.factorize(r//d),default=200):
                        assert vals[r]<=2**len(fk.factorize(r//d))*vals[d]
                        stat['prefixes']+=1
                    y=vals[1];e=1
                    for l in primes:
                        if d%l:continue
                        a,b=gcd(h,e),gcd(g,e)
                        t=prod(u for u in primes if u<l)
                        y+=2*moments(t,lambda u,v:alph[l][u,v]*eta[e].get((u%a,v%b),0))
                        e*=l
                    assert e==d and vals[d]<=y
                    stat['upward']+=vals[d]>vals[1]
                    stat['marginals']+=1
                    stat['zero' if not z else 'nonzero']+=1
                # Compare differently supported projections under the actual law.
                for d,e in product(divisors(r),repeat=2):
                    a,b=gcd(h,d),gcd(g,d);u,v=gcd(h,e),gcd(g,e)
                    pair=sum(m*eta[d].get((s%a,t%b),0)*eta[e].get((s%u,t%v),0)
                           for (s,t),m in marg[lcm(d,e)].items())
                    g0=gcd(d,e)
                    assert pair<=F(4,3)**len(fk.factorize(lcm(d,e)))*g0*cost[g0]
                    stat['pairs']+=1
    assert min(stat.values())>0
    print('schedule',sorted(stat.items()),'PASS')
if __name__=='__main__':
    constants();weights();projections()
