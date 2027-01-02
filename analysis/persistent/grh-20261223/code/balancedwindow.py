"""Here: python3 -I -B -S code/balancedwindow.py"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors
from zerocells import direction
from directiongap import square

def bounds():
    tests=0
    for A in range(20,201):
        for L in (4*A, 4*A+1, 5*A, 50*A, 512*A):
            j=1<<(L-1)
            K=256*A*2**A+40*A*L
            N=A*(2*A*A+56*2**A+16*L)
            T=2*N+14+18*L
            assert 800*L<=K and T<=K
            assert K*10**7*A<=j
            assert 5*j>=6*N*1000*K and K*1000>=3*T+24*L
            assert 1+258*L<=K
            assert (3+2*L)*20*A<=7*j
            if L==4*A:
                assert N<=60*A*2**A and K<=257*A*2**A
                assert j>=10**7*A*257*A*2**A
                assert 5*j>=6*60*257*A*A*2**(2*A)*1000
            tests+=1
    # Use K>=j^800 and H>=K^15000000.
    j=1<<80
    assert 4*(1<<300)<(j-1)**7
    assert 14*2+14*16+28+7+5 < j
    assert 2*114<21*11
    assert F(1,2)-3*F(2,7)/2==F(2,7)/4
    assert F(2,7)*F(7,2)==1
    print('endpoints',tests,'PASS')

def factors():
    c=Counter()
    for n in range(1,4096,2):
        for k in divisors(n):
            E=k*square(n//k)
            assert n%E==0
            for t in divisors(E):
                a=gcd(t,k)
                b=t//a
                assert n%(a*b*b)==0
                c['split']+=1
                c['overlap']+=gcd(a,b)>1
            for d in divisors(n):
                B=k//gcd(k,d)
                assert n%(d*B)==0
                T=B*square(n//(d*B))
                for k1 in divisors(k):
                    b=k1//gcd(k1,d)
                    assert T%(b*square(n//(d*b)))==0
                    c['monotonicity']+=1
    print('factors', sorted(c.items()))

def lifts():
    c=Counter()
    for p in fk.inert_primes(7,140000):
        h,g=fk.periods(p);D=lcm(h,g);C=(p-1)//(2*D)
        M=(p-1)//2
        if C==1:continue
        q=fk.top_prime(p);Q=q**fac(D)[q];r=D//Q;k=D//gcd(h,g)
        c['inert C>1']+=1
        for d in divisors(r):
            if d>81:break
            U=direction(p,d)
            B=gcd(k,r)//gcd(k,d)
            for t in divisors(B*square(r//(d*B))):
                z=gcd(B,t);b=t//z;e=d*z
                if e>81:continue
                W=direction(p,e)
                assert {(x%d,y%d) for x,y in W}==U
                i,w=min((x,y) for x,y in W if gcd(x,y,e)==1)
                for l,a in fac(z).items():
                    m=l**(a+fac(d).get(l,0))
                    assert not i%m or not w%m
                for s in divisors(C):
                    m0=Q*d*s*z*b*b
                    assert M%m0==0
                    m=s*e;E=2*M//m
                    assert pow(9,i*E,p)==pow(25,w*E,p)
                    assert pow(9,e*E,p)==1==pow(25,e*E,p)
                    c['split']+=1
                    c['s,dz overlap']+=gcd(s,e)>1
                    c['d,z overlap']+=gcd(d,z)>1
                    c['z,b overlap']+=gcd(z,b)>1
                    c['s,b overlap']+=gcd(s,b)>1
                    c['s>1 b>1 z>1']+=s>1 and b>1 and z>1
                    if m<=65:
                        G={((e*x+i*a)%m,(e*y-w*a)%m)
                           for x in range(s) for y in range(s) for a in range(e)}
                        assert len(G)==s*s*e
                        assert all(pow(9,x*E,p)*pow(25,y*E,p)%p==1 for x,y in G)
                        c['all elements']+=len(G)
                        c['groups']+=1
    assert all(c[x] for x in ('s,dz overlap','d,z overlap','z,b overlap','s,b overlap'))
    print('lifts', sorted(c.items()))

def peeling():
    # Scaled checks of deletion accounting, including changing d and the order.
    bywin=defaultdict(list)
    for p in fk.inert_primes(7,60000):
        h,g=fk.periods(p);D=lcm(h,g);q=fk.top_prime(p)
        Q=q**fac(D)[q];r=D//Q;C=(p-1)//(2*D)
        if r>63:continue
        c0=1<<(C.bit_length()-1)
        bywin[p.bit_length()-1].append((D,Q,c0,{d:direction(p,d) for d in divisors(r)}))
    cnt=Counter()
    for j,T in sorted(bywin.items()):
        for x,y in [(8,8),(2,4),(3,13),(11,3),(5,7)]:
            for reverse in (False,True):
                hist=defaultdict(int);marks={};orders=defaultdict(int)
                for i,(D,Q,C,dirs) in enumerate(T):
                    for d,U in dirs.items():
                        mark=(Q,C,d,U,(d+i)%3)
                        marks[i,d]=mark
                        hist[mark]+=1
                        orders[mark,D]+=1
                sizes=defaultdict(int);mult=defaultdict(int)
                active=list(range(len(T)))
                if reverse:active.reverse()
                for i in active:
                    D,Q,C,dirs=T[i]
                    a=[d*hist[marks[i,d]]*x*C<=2**j for d in dirs]
                    if not all(l or orders[marks[i,d],D]*y<=Q for d,l in zip(dirs,a)):
                        cnt['retained']+=1;continue
                    for d,l in zip(dirs,a):
                        u=marks[i,d];hist[u]-=1;orders[u,D]-=1
                        if l:
                            sizes[u]+=1
                            assert sizes[u]*d*x*C<=2**j
                            cnt['left']+=1
                        else:
                            mult[u,D]+=1
                            assert mult[u,D]*y<=Q
                            cnt['right']+=1
    assert cnt['retained']*cnt['left']*cnt['right']
    print('deletion',sorted(cnt.items()))
if __name__=='__main__':
    bounds();factors();lifts();peeling()
