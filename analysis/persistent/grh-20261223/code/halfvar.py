"""Here: python3 -I -B -S code/halfvar.py test
Here after halfvar.sh: python3 -I -B -S code/halfvar.py report
"""
from collections import Counter
from math import gcd,lcm
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from signvar import test,root,S,A,rows,tail,out,sq,mean_unit,fk

@lru_cache(None)
def env(f):
    return max(a*b for a in range(1,32) for b in range(1,32)
               if a*b<=31 and f%a==f%b==0)

def divisors(n):
    values=[1]
    for p,e in fk.factorize(n).items():
        values=[v*p**j for v in values for j in range(e+1)]
    return values

def local():
    counts=Counter()
    for f in range(1,2048,2):
        target=env(f)
        for a in range(1,32,2):
            for b in range(1,32//a+1,2):
                if a*b>31:continue
                assert gcd(a,101*f)*gcd(b,101*f)<=target
                assert target<=min(31,5*max(j for j in range(1,32) if not f%j))
                counts['small products']+=1
    for p in fk.inert_primes(7,2**20):
        h,g=fk.periods(p)
        M=p//2;D=lcm(h,g);C=M//D
        a=M//h;b=M//g;K=a*b
        if K>31:continue
        q=fk.top_prime(p)
        if q<=97:continue
        Q=q**fk.factorize(M)[q]
        R=M//Q
        assert max(fk.factorize(M))==q and gcd(R,q)==1 and M%Q==0
        assert h%Q==g%Q==0 and C in (1,3,5)
        counts[f'index {C}']+=1
        a0,b0=a,b
        while a0%3==0:a0//=3
        while b0%3==0:b0//=3
        e=max(i for i in range(1,32,2) if i%3 and M%i==0)
        if C!=5:assert F(1+e,2*e)<=(F(1,a0)+F(1,b0))/2
        else:assert a0==b0==5 and M%5==0
        for d in divisors(R):
            f=M//(d*q);u=gcd(d,h);w=gcd(d,g)
            m=gcd(a,q*f)*gcd(b,q*f)
            assert m<=env(f)
            assert K*u*w*q*f==m*d*M and m<=C*f
            counts['moduli']+=1
        if M>=85000 or counts[f'fibres {C}']>=16:continue
        counts[f'fibres {C}']+=1
        for c in ((0,0),(0,1),(1,0),(1,1)):
            for z in (1,p//2,p-1):
                Fp=fk.fibre(p,c,z);E=len(Fp);mean=F(K*E,M)
                counts['points']+=E
                for d in divisors(R):
                    u=gcd(d,h);w=gcd(d,g)
                    tabs=Counter((i%u,j%w) for i,j in Fp)
                    pairs=sum(t*(t-1) for t in tabs.values())
                    assert 2*pairs<=(h//u)*(g//w)
                    f=M//(q*d);m=gcd(a,f)*gcd(b,f)
                    variance=F(K*K*u*w*(pairs+E),M*M*d)-mean**2/d
                    assert 0<=variance<=min(F(p*K*m,M*q*f),mean*m/(q*f)+F(K,2*d))
                    counts['moments']+=1
    for c in (1,3,5):assert counts[f'fibres {c}']>=1
    print('real powers, rows and centred projections',sorted(counts.items()),'PASS')

def read(limit=10**6,show=True,cap=31):
    assert cap in (31,97)
    tag='widevar' if cap==97 else 'halfvar'
    small,big=list(rows(root/f'{tag}_15015_251_12_{limit}.csv'))
    assert small[:7]==['small',38,15015,251,12,A,S]
    assert big[0]=='total' and len(big)==33 and sum(big[1:-1])==big[-1]>0
    assert len(small)==38 and all(0<=t<=v for t,v in zip(small[7:],big[1:-1]))
    _,prev=list(rows(root/'nonzeroparts_var.csv'))
    V=[F(t,S) for t in big[1:-1]]
    assert len(V)==31 and not any(V[:3])
    if cap==31:assert all(v<=u for v,u in zip(big[1:-1],prev[1:-1]))
    V[30]+=F(3610,10**12)
    if show:
        for s in range(3,31):
            print('s, old vs half x1e18 upper',s,out(F(prev[s+1],S)),out(F(big[s+1],S)))
        print('new variance including three last payments x1e18',out(sum(V)))
        tag,n,total,mx=list(rows(root/'nonzeroparts_mean.csv'))[9]
        assert tag=='total' and n==1857858
        mean=F(total,mean_unit**2)+tail(F(mx,mean_unit)**2,30000000,4,F(2),0)
        print('with original mean x1e18',out(mean),out(mean+sum(V)),out(sq(mean+sum(V))))
    return V

if __name__=='__main__':
    if sys.argv[1]=='wide':
        b=F(5001,10**4)
        pk=F(2001,1000)*97
        assert (pk-b-176)**2<=4*176*b and 9**2*pk<=191**2*b
        test(1000,True,97)
    elif sys.argv[1]=='widecost':read(cap=97)
    elif sys.argv[1]=='test':
        test(1000,True)
        local()
    else:
        assert sys.argv[1]=='report'
        read()
