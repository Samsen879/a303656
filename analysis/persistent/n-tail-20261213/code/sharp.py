#!/usr/bin/env python3
"""Replay: python3 -I -B -S code/sharp.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt,lcm
from pathlib import Path
from resource import RLIMIT_AS,setrlimit
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import divisors
from polywindow import directions,crt
from sweep import det

def charts(a,b):
    for r,l in product((0,1),repeat=2):
        D=3**a*5**b
        n=D//(3**r*5**l)
        def point(t,r=r,l=l):
            x,y=(1,t) if r==0 else (3*t,1)
            z,w=(1,t) if l==0 else (5*t,1)
            return crt(x%3**a,3**a,z%5**b,5**b),crt(y%3**a,3**a,w%5**b,5**b)
        yield n,point

def projection(z,t):
    out=[]
    for q in (3,5):
        m=1
        while t%q==0:t//=q;m*=q
        if m==1:continue
        x,y=z
        if x%q:out.extend((1,y*pow(x,-1,m)%m))
        else:out.extend((x*pow(y,-1,m)%m,1))
    assert t==1
    return tuple(out)

def nets():
    tests=caps=0
    for a,b in ((1,1),(2,1),(1,2),(2,2),(3,2),(3,3)):
        D=3**a*5**b
        dirs=set(directions(a,b))
        ls=list(charts(a,b))
        assert dirs=={f(i) for n,f in ls for i in range(n)}
        for mu in (F(1,3),F(1,5),F(1,19),F(3,7),F(7,59)):
            for shift in (0,1,7,11,65,81):
                chosen=[f((shift+i)%n) for n,f in ls for i in range(int(n*mu))]
                assert mu*len(dirs)-4<=len(chosen)<=mu*len(dirs)
                for d in divisors(D):
                    allcnt=Counter(projection(z,d) for z in dirs)
                    hit=Counter(projection(z,d) for z in chosen)
                    assert max(hit.values(),default=0)<=4*(1+mu*(D//d))
                    tests+=1
                    if d%15==0:
                        for z,n in allcnt.items():
                            assert abs(hit[z]-mu*n)<=1
                            caps+=1
                for p in (3,5):
                    for k in range(1,(a if p==3 else b)+1):
                        assert len({projection(z,p**k) for z in dirs})==p**k+p**(k-1)
    print("CRT intervals",tests,caps)

def random_check():
    # Exact average over all possible shifts, independently in each chart.
    D=225
    universe=set(directions(2,2))
    prior={z for z in universe if (2*z[0]+z[1])%3}
    tot=0
    for mu in (F(1,5),F(2,7),F(3,8),F(1,2)):
        now=set(prior)
        for n,f in charts(2,2):
            sub=now & {f(i) for i in range(n)}
            m=int(mu*n)
            drops=[sub & {f((i+t)%n) for i in range(m)} for t in range(n)]
            assert sum(map(len,drops))==m*len(sub)
            best=max(drops,key=len)
            now-=best
            tot+=n
        assert len(now)<=(1-mu/2)*len(prior)
    print("all shifts",tot)

def pack(a,counts,start=1):
    # Classes mod a^i, with the initial projective first digit having
    # a+1 choices if start=0. Encode the extra chart separately.
    used=[]
    for i,c in sorted(counts.items()):
        classes=[(0,j) for j in range(a**i)]
        if start==0:classes.extend((1,j) for j in range(a**(i-1)))
        for chart,j in classes:
            if not c:break
            if any(chart==x and (j-y)%a**(t-x)==0 for x,y,t in used):continue
            used.append((chart,j,i));c-=1
    last=max(counts)
    for chart in range(1+int(start==0)):
        for j in range(a**(last-chart)):
            assert sum(x==chart and (j-y)%a**(t-x)==0 for x,y,t in used)==1
    return used

def repair():
    trials=0
    for q in (3,5):
        for counts in ({1:q-1,2:q+1,3:q*q},{1:1,2:q*q+q},{1:0,2:q,3:q**3+q*q}):
            for start in (0,1):
                used=pack(q,counts,start)
                for c,j,i in used:
                    trials+=1
                    assert 0<=j<q**(i-c)
    # Two-axis payments: a 5^t class costs 3^s labels with s depending on t.
    cases=0
    for n in (1,2,3):
        by={1:1,2:5,3:75}
        used=pack(5,by,1)
        chosen=[]
        for _,y,t in used:
            s=1+(n+t)%2
            for x in range(3**s):
                if x%3 and y%5:chosen.append((x,y,s,t))
        for x,y in product(range(9),range(125)):
            hits=sum((x-u)%3**s==0 and (y-v)%5**t==0 for u,v,s,t in chosen)
            assert hits==int(x%3!=0 and y%5!=0)
            cases+=1
    # Check q^t powers for exact agreement at zero depth too.
    exact=0
    for a,b in ((1,1),(2,2),(3,2)):
        D=3**a*5**b
        for z in directions(a,b):
            for R in ((1,0),(0,1),(1,1),(3,5),(5,-3),(15,7)):
                t=gcd(D,det(z,R))
                assert projection(z,t)==projection(R,t)
                for w in divisors(D):
                    assert (projection(z,w)==projection(R,w))==(t%w==0)
                exact+=1
    print("one- and two-axis payments, exact orders",trials,cases,exact)

def nonmatch():
    tests=0
    for a,b in ((2,2),(3,2),(2,3)):
        D=3**a*5**b
        omega=list(directions(a,b))
        for R,T in product(((1,0),(0,1),(3,-5),(1,3),(5,3),(1,15)),repeat=2):
            if not det(R,T):continue
            for d0 in divisors(D):
                selected=[z for z in omega if det(z,R)%d0==0]
                bins=Counter(gcd(D,det(z,T)) for z in selected)
                for d,n in bins.items():
                    assert det(R,T)%gcd(d0,d)==0
                    assert n<=2*D//lcm(d0,d)
                    assert n*d0<=4*(D//d)*max(map(abs,R))*max(map(abs,T))
                    tests+=1
    print("nonmatching rational bounds",tests)

def numerical():
    weights=0
    for s in range(4):
        A=B=F(0)
        last=0
        second=F(0)
        for j in range(9,401):
            K=1<<j
            if s==0:G=K*K
            if s==1:G=K*K//j
            if s==2:G=1<<(2*(1<<(j.bit_length()-1)))
            if s==3:G=K*K//(j*j)
            a=min(F(1),F(G-last,K*K))
            A+=a
            b=a/(1+A)
            if b*b*K<1:b=0
            second+=b*b
            B+=b*K*K
            assert B<=G and second<=1
            last=G;weights+=1
    for j in (512,1024,2048,4096):
        K=1<<j
        assert K**(1)>2**48*j**9
        assert 15**(64*j+2)<=K**260
        assert 3**(64*j)>K**100
        assert 3*K//4>64*j+2
        assert 3*(30+j//2)<=2*j
        assert (j//4)*8192>=2000*j
        assert 18*K**10*K**3*4<K**100
        assert 2**17*j**2*j<=1<<(j//3)
        assert (K//32)**2//4==K*K//4096
    for R in (1024,2**100,2**400):
        h=64*R**12
        assert 3*R**2*(2*isqrt(h)+5)<h//8
        assert (2**32*R**8*h**7).bit_length()<=h//8
        assert R//32>=2 and R//8>=2
        assert R**2>=64
        for r in (0,1,isqrt(h),2*h):
            m=isqrt(h-1)+r+2
            T=max(h,r*r+4)
            assert 3*R*R*(m+1)<max(h,r*r)//8
            assert (16*R*(r+T)).bit_length()<R**2*m
    assert 1026**72<=3**1024 and 20**12<3*19**12
    for n in range(2,300):
        assert 50*n*n<20*(n+2)**3
        assert (n+2)**2+n+2<(n+3)**2
    for n in (4000,4200,6000,11000):
        assert 2**27*1024**8*n**7 < 2**(n//8)
    print("profiles",weights,"and integer endpoints")

if __name__=="__main__":
    assert __debug__
    setrlimit(RLIMIT_AS,(128<<20,128<<20))
    numerical()
    nets()
    random_check()
    repair()
    nonmatch()
