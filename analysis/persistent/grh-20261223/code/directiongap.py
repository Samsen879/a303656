"""Here: python3 -I -B -S code/directiongap.py"""
from collections import Counter
from itertools import product
from fractions import Fraction as F
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors
from zerocells import direction

def constants():
    S=F('.252670');U=F('.247330')
    assert S-U==F('.005340') and (S-U)*2==F('.010680')
    assert 2*S-U==2*F('.129005')
    assert F('.75')-2*S-F(1,2**190)>F('.244659')
    t=F('.751053')/240+F(10,8192*263)+F(1,2**20)
    assert t<F('.003135') and U-t>F('.244195')
    assert F('.75')-S-t-F(1,2**190)>F('.494194')
    assert F(263*300+100,2**262)<F(1,2**101)
    print('support log upper scaled 1e12',int(10**12*t)+1)
    # In thousandths test all f,z and largest exponents for q^1 and q^2.
    count=Counter()
    for z in range(248):
        for f in range(1,253-z):
            a=252670-1000*(f+z)
            b=247330-1000*z
            if f>=11:
                assert a+500*f<=b
                count['power']+=1
            if f>=130:
                assert 2*a<=b
                count['gap']+=1
                if f*1000>b:
                    assert f*1000-b<5340 and a<5340
                    count['near top']+=1
    print('endpoint checks',sorted(count.items()))
def square(t):return prod(l**(v//2) for l,v in fac(t).items())
def arith():
    count=Counter()
    for r in range(1,4500,2):
        for d in divisors(r):
            d0=r//d
            for B in divisors(d0):
                V=square(d0//B)
                T=B*V
                assert not T%square(d0)
                assert prod(fac(d0))*B*V**2>=d0
                assert all(T%(t*square(d0//t))==0 for t in divisors(B))
                for t in divisors(T):
                    u=gcd(t,B)
                    v=t//u
                    assert d0%(u*v**2)==0
                    count['splits']+=1
                    count['u,v overlap']+=gcd(u,v)>1
                    count['d,u overlap']+=gcd(d,u)>1
        count['sum costs']+=sum(2**len(fac(u)) for u in divisors(r))
        assert sum(2**len(fac(u)) for u in divisors(r))<=sum(len(divisors(u)) for u in divisors(r))
    print('arithmetic',sorted(count.items()))
def lifts():
    count=Counter()
    vec=[(1,0),(0,1),(1,1),(1,-1),(3,1),(1,5)]
    for p in fk.inert_primes(7,100000):
        h,g=fk.periods(p)
        D=lcm(h,g)
        q=fk.top_prime(p);Q=q**fac(D)[q]
        r=D//Q;M=(p-1)//2
        if r>3000 or r==1:continue
        kv=[]
        for i,k in vec:
            x=pow(9,i,p)*pow(25,k,p)%p
            t=next(e for e in divisors(D) if pow(x,e,p)==1)
            kv.append(gcd(D//t,r))
        assert lcm(*kv[:2])==gcd(D//gcd(h,g),r)
        count['inert']+=1
        for d in divisors(r):
            if d>25:break
            K=lcm(*kv)
            B=K//gcd(K,d)
            for u in divisors(B):
                if d*u>90:break
                W=direction(p,d*u)
                assert {(i%d,k%d) for i,k in W}==direction(p,d)
                for l,a in fac(u).items():
                    b=l**(a+fac(d).get(l,0))
                    i,k=next(z for z,t in zip(vec,kv) if t%b==0)
                    assert {(x%b,y%b) for x,y in W}=={(i*t%b,-k*t%b) for t in range(b)}
                    count['fixed coordinates']+=1
                i,k=min((i,k) for i,k in W if gcd(i,k,d*u)==1)
                for v in divisors(square(r//(d*u))):
                    assert M%(Q*d*u*v*v)==0
                    assert pow(9,i*(p-1)//(d*u),p)==pow(25,k*(p-1)//(d*u),p)
                    count['split']+=1
                    count['d,u not coprime']+=gcd(d,u)>1
                    count['v>1']+=v>1
                count['lifts']+=1
    print('directional',sorted(count.items()))
    assert count['d,u not coprime'] and count['v>1']
if __name__=='__main__':
    constants()
    arith()
    lifts()
