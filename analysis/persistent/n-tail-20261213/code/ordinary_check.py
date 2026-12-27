#!/usr/bin/env python3
"""Here: python3 -I -B code/ordinary_check.py .work/ordinary .work/old .work/whole10.txt code/receipts/ex400.txt .work/ordinary15.txt"""
from collections import defaultdict
from fractions import Fraction as F
from math import factorial, gcd, isqrt, lcm
from pathlib import Path
import json
import subprocess
import sys

G=2**44
Q=10**7
def band(q):return 0 if q==3 else 1 if q<=31 else 2 if q<=97 else 3 if q<=997 else 4 if q<=9973 else 5
def kappa(q):return F(4,3) if q<=31 else F(25,16)
def up(x):return -(-x.numerator//x.denominator)
def sq(x,k=10**17):
    m=isqrt(x.numerator*k*k//x.denominator)
    return F(m+(m*m*x.denominator < x.numerator*k*k),k)
def show(x,k=15):
    v=up(x*10**k)
    return f"{v//10**k}.{v%10**k:0{k}}"

def primes():
    ok=bytearray(b'\1')*(Q+1)
    for p in range(2,isqrt(Q)+1):
        if ok[p]:ok[p*p::p]=bytes((Q-p*p)//p+1)
    for p in range(3,Q+1,2):
        if ok[p]:yield p

def exact(program,W,f,low,stop):
    # Independent check. Count pairs by summing rectangular boxes 0..n,0..n
    # with weight (1-1/q)/q^n. After saturation counts are affine in the cycle.
    c={1:1,3:2,5:4,15:4}[W]
    N=(low**f).bit_length()
    mass={(0,1%W,0,1%W):1}
    den=1
    result=subprocess.check_output([program,str(W),str(f),str(stop),str(low)],text=True)
    observed={int(q):F(int(t),G) for l in result.splitlines() if l.startswith('q ') for _,q,t in [l.split()]}
    maxdiff=F(0)
    for q in primes():
        if q>stop:break
        z=4 if q<=31 else 5
        step=(q**f).bit_length()
        first=(N+step-1)//step
        def pair(a):
            return min(N,a*step),pow(q,a,W)
        # First expand (sum_{a>=1} q^-a X^a) for the top filter.
        key={a: F(1,q**a) for a in range(1,first)}
        for a in range(first,first+c):
            key[a]=F(q**c,q**a*(q**c-1))
        def test(i,r):
            return sum(t for a,t in key.items() if i+step*a>=N and gcd(2*r*q**a+1,W)==1)
        T={(i,j):test(i,j) for i in range(N+1) for j in range(W)}
        top=sum(v*T[i,r]*T[j,s] for (i,r,j,s),v in mass.items())*kappa(q)/den
        assert isinstance(top,F)
        diff=observed[q]-top
        assert 0<=diff<F(1,10**8),(q,diff)
        maxdiff=max(maxdiff,diff)
        if q==stop:break
        K=defaultdict(F)
        for n in range(first+c):
            bins=defaultdict(int)
            for a in range(n+1):bins[pair(a)]+=1
            extra=defaultdict(int)
            if n>=first:
                for a in range(n+1,n+c+1):extra[pair(a)]+=1
                x=F(1,q**c)
            else:x=F(0)
            v0,v1,v2=1/(1-x),x/(1-x)**2,x*(1+x)/(1-x)**3
            for a in bins.keys()|extra.keys():
                for b in bins.keys()|extra.keys():
                    c0=bins[a]*bins[b]
                    c1=extra[a]*bins[b]+extra[b]*bins[a]
                    c2=extra[a]*extra[b]
                    K[a+b]+=F(q-1,q**(n+1))*(c0*v0+c1*v1+c2*v2)
        K={k:(1+(t-1)*F(z,z-1) if k==(0,1%W,0,1%W) else t*F(z,z-1)) for k,t in K.items()}
        assert sum(K.values())==1+F(z*(3*q-1),(z-1)*(q-1)**2)
        factor=lcm(*(t.denominator for t in K.values()))
        den*=factor
        after=defaultdict(int)
        for (a,b,d,e),t in K.items():
            v=up(t*factor)
            for (i,r,j,s),m in mass.items():
                after[min(N,i+a),r*b%W,min(N,j+d),s*e%W]+=m*v
        mass=after
    print("exact",W,f,low,stop,"states",len(mass),"max excess",show(maxdiff))

def rough(last):
    # Exact independent recurrence. No upward differences from the C++ implementation expected.
    bins=[0]*6
    cnt=[0]*6
    g=G
    small=set()
    for q in primes():
        z=4 if q<=31 else 5
        if q<=997:small.add(q)
        cnt[band(q)]+=1
        if q>last:
            t=-(-g//(q-1)**2)
            bins[band(q)]+=-(-t*z*z//(4*(z-1)))
        g+=-(-g*(3*q-1)*z//((q-1)**2*(z-1)))
        assert g<2**59
    assert len(small)==167 and sum(cnt)==664578
    return small,cnt,bins,g

def read_dp(path):
    lines=Path(path).read_text().splitlines()
    assert lines[0]==f'input 15 4 6 40000 200000000 {Q} {G}'
    small,cnt,bins,g=rough(40000)
    _,m,full=lines[-1].split()
    assert int(full)==g and 0<int(m)<2**59
    v={}
    dp=[None]*6
    for line in lines[1:-1]:
        name,*r=line.split()
        if name=='q':
            q,t=map(int,r)
            assert q in small and q not in v and t>0
            v[q]=F(t,G)
        else:
            assert name=='band'
            k,n,b,a=map(int,r)
            assert dp[k] is None and cnt[k]==n and bins[k]==a and b>0
            dp[k]=F(a+b,G)
    assert len(v)==len(small)
    for k in range(4):assert dp[k]==sum(t for q,t in v.items() if band(q)==k)
    # Analytic continuation beyond Q. Elementary rational checks.
    def exp_hi(x):
        t=y=F(1)
        for n in range(1,33):
            t*=x/n
            y+=t
        assert x<33
        return y+t*x/(33-x)
    assert exp_hi(F(16))<Q
    assert sum(F(7,10)**n/factorial(n) for n in range(7))>2
    assert F(1,2)+F(1,4)+F(7,10)<F(3,2)
    assert exp_hi(4*F(311,100)/16)<F(9,4)
    assert F(5,4)*(3*Q-1)*Q/(Q-1)**2<4
    assert F(Q+1,Q)**2<F(1001,1000)
    a=F(1,16)
    extra=F(g,G)*F(9,4)*F(25,16)*F(1001,1000)*F(16,5)*(1+3*a+6*a*a+6*a**3)*a/Q
    print("Euler full",show(F(g,G)),"DP mass",show(F(int(m),G)),"unbounded",show(extra),"DP incl rough",show(sum(dp)))
    dp[-1]+=extra
    print("bands",*(show(x) for x in dp))
    return v,dp

def actual(file,lo,hi,n,pairs):
    lines=Path(file).read_text().splitlines()
    assert lines[0]==f'input {lo} {hi} {n} {pairs} {10**19} {10**15} direct'
    a=[F(0)]*6
    hist=[0,0]
    for row in lines:
        if row.startswith('bin '):
            k,i,j,off,count,total,*_=map(int,row.split()[1:])
            hist[off]+=count
            a[k]+=F((1+off)*(total+count),10**19)*F(4,3)**i*F(5,4)**j*(F(4,3) if k<=1 else F(25,16))
    assert hist==[n,pairs]
    return a

def main(program,old,whole,window,dp):
    for args in [(1,3,41,37),(3,2,53,31),(5,1,63,31),(15,1,15,37)]:
        exact(program,*args)
    v,E=read_dp(dp)
    o=actual(whole,3,10**7,332397,26696714)
    new=actual(window,10**7,4*10**8,10336320,5499549927)
    old_data=json.loads((Path(old)/'refined_cap.json').read_bytes())["round_data"]
    print("full old",*(show(x) for x in o))
    print("prefix",*(show(x) for x in new))
    for c in range(4):
        joint=[F(0)]*6
        b=[F(0)]*6
        for q,t in v.items():
            psi=old_data[str(q)]['psi']
            u=kappa(q)*min(F(psi[i][c]) for i in ['split','quarter'])
            assert u>=0
            b[band(q)]+=u
            joint[band(q)]+=(sq(u)+sq(t))**2
        for k in [4,5]:
            b[k]=o[k]
            joint[k]=(sq(o[k])+sq(E[k]))**2
        parts=[(sq(j)+sq(a))**2 for j,a in zip(joint,new)]
        print("old",c,*(show(x) for x in b))
        print("all",c,*(show(x) for x in parts),show(sum(parts)),"spare norm",show(1-sq(sum(parts))))
        assert sum(parts)<F(931578920450065,10**15) and sq(sum(parts))+sq(F(1212,10**6))<1
if __name__=='__main__':main(*sys.argv[1:])
