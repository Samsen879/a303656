"""Here: python3 -I -B -S code/outershape.py"""
from fractions import Fraction as F
from collections import Counter
from math import lcm,gcd
from itertools import combinations_with_replacement
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,divisors
from allowance import rational_mask

def arithmetic():
    L=262;j=1<<L
    s,e=rational_mask(L)
    a=F('.201');D=F(8192*(L+1),j)
    assert (a+e+F(2,j))/(1-s)<F('.202')
    assert F('.5')+F('1.5')*(F('.2')-2*D)-F(1,2*j)>F('.799999')
    tiny=(F('2.5')*a+4*D-F('.5')+F(1,2*j))/3
    assert tiny<F('.00084')
    assert F('.5')-F('1.5')*a-3*D-tiny-F(1,2*j)>F('.1976')
    assert F('.5')-2*a-F(7,2)*D-tiny-F(1,2*j)>F('.097')
    assert (F('5.5')*a-F('.5')+7*D+tiny+F(1,2*j))/6<F('.1011')
    assert 2*F('.1051')+F('.00084')<F('.251279')
    assert F('.20101')+F('.00084')<F('.251279')
    assert F('.799999')/4>F('.1999')
    assert F('.799999')-F('.00084')>8*F('.099')
    assert F('.8015')-F('2.5')*F('.298')<F('.06')
    assert 2**20*262<j
    eta=F(24,j)+3*(F('.20085')/240+F(8,2**23))
    assert eta<F('.00253')
    assert 3*(F(1,240)+F(8,2**23))<F('.013')
    for c,q,t,l,r in [('.00042','.11','.099','0','.19646'),('.101','.395','.099','0','.10475'),
                      ('.101','.1976','.197','.048','.15525')]:
        c,q,t,l,r=map(F,(c,q,t,l,r))
        val=(a+c-q,2*a-q-t,F('1.25')*a+c/2-q/2-l)
        assert max(val)<=r
        print('H x1e8',*[int(x*10**8) for x in val])
    assert F('.19646')+F('.00253')<F('.199')
    assert F('.15525')+F('.013')<F('.199')
    print('arithmetic',L,'PASS')
def rows():
    c=Counter()
    for j in range(9,20):
        tab=Counter()
        for p in fk.inert_primes(1<<j,2<<j):
            h,g=fk.periods(p);D=lcm(h,g);q=fk.top_prime(p);M=p//2
            C=M//D;n=gcd(h,g);k=D//n
            r=D
            while r%q==0:r//=q
            Q=D//r;de=int(k%q!=0)
            if k>1:
                u=max(fk.factorize(k))
                assert bool(de)==(u<q)
                for d in divisors(r):
                    m=Q*lcm(d,u) if de else Q*d
                    assert M%m==0 and (M//h%u==0 or M//g%u==0)
                    assert n%(gcd(n,d)*q**de)==0
                    tab[q,Q,de,d]+=1;c[de,Q>q]+=1
            if de and C>1:
                u=max(fk.factorize(C))
                if u==q:continue
                for d in divisors(r):
                    m=Q*lcm(d,u)
                    assert M%m==M//h%u==M//g%u==0 and n%(gcd(n,d)*Q)==0
                    c['joint',d%u==0]+=1
        for (q,Q,de,d),t in tab.items():assert t*d*Q<=1<<j
    assert len(c)==6 and min(c.values())>0
    print('actual keys',sorted(c.items(),key=str))
def groups():
    # Independently enumerate the large factors (q, alpha, etc. are not sampled).
    step=2000
    count=Counter()
    for t in range(4,9):
        for large in range(5):
            small=t-large
            if small<0 or small%2 or small//2+large!=4:continue
            for u in combinations_with_replacement(range(193,211),small):
                if len(u)>1 and sum(u[-2:])>402:continue
                for v in combinations_with_replacement(range(396,403),large):
                    if min((x+y for x in u for y in v),default=597)<=596:continue
                    total=sum(u)+sum(v)
                    if total<1599 or total>1603:continue
                    for z in (0,1):
                        if not 1600<=total+z<=1603:continue
                        x3=2*(total+z)-step  # Z^3=P^2/M, log-grid takes log_X M=1
                        if (v and 3*(max(v)+z)>x3) or (u and 3*(sum(u[-2:])+z)>x3):continue
                        if large==0:
                            assert 194<min(u) and max(u)*10<2022
                            count['eight']+=1
                        else:
                            count['removed if common small']+=1
                            if small!=2 or u[0]!=u[1]:continue
                            assert min(v)>395 and 2*u[0]>395
                            count['common and three']+=1
    assert len(count)==3 and min(count.values())>0
    print('index grid',step,sorted(count.items()))
if __name__=='__main__':arithmetic();rows();groups()
