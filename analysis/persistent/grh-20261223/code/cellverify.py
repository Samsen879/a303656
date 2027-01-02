"""Here: python3 -I -B -S code/cellverify.py | cmp - code/receipts/cellverify.txt"""
import sys
from pathlib import Path
from fractions import Fraction as F
from math import ceil,prod
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cellbudget import read,S,H,R,fk,step,up,full,cap

def local(p):
    return F(4,3) if p<=31 else F(2)
def verify_small():
    z,w=read(5,2)
    a=defaultdict(F,{0:F(1)})
    costs=defaultdict(F)
    n=2*H
    total=F(1)
    for q in fk.primes_upto(31)[1:]:
        for t,x in a.items():
            costs[q.bit_length()-1,t//2]+=F(4,3*q*q)*x
        b=(q*q).bit_length()
        i=local(q)
        v={0:F(1),b:i*(q-i)/q**2}
        h=2
        while h*b<n:
            v[h*b]=i*(q-1)/q**(h+1);h+=1
        v[n]=i/q**h
        assert sum(v.values())==1+i*(q-i+1)/q**2
        total*=sum(v.values())
        g=defaultdict(F)
        for t,x in a.items():
            for s,y in v.items():g[min(t+s,n)]+=x*y
        a=g
    assert sum(a.values())==total
    for j,r in z.items():
        for t,b in enumerate(r):
            assert 0<=b-costs[j,t]*S<=5000
    for k,h in enumerate(w):
        assert 0<=h-S*(a[2*k]+a[2*k+1])<=5000
    print('q<32 exact independent columns',sum(map(len,z.values()))+len(w),'PASS')
def check_tail():
    # Compare each small group with the exact first eight coefficients of the
    # larger geometric factor 1+2/(p/x-1), using all primes in the group.
    ps=fk.primes_upto((1<<20)-1);U=1<<96
    for j in range(16,20):
        h=1<<(j//4);s=up(2*S*(100*h+162),j*100*h);y=up(s+up(S,1<<j),2)
        a=[U]+[0]*8
        v=0;n=0
        for p in ps:
            if not 1<<j<p<2<<j:continue
            n+=1;v+=up(U,p*p)
            r=0
            for i in range(1,len(a)):
                r=up(2*a[i-1]+r,p)
                # Keep the old coefficient until the next index.
                if i>1:a[i-1]+=old
                old=r
            a[-1]+=r
        assert all(a[i]*S**i<=s*y**(i-1)*U for i in range(1,9))
        assert v*(1<<j)*1000*h*j<=(722*h+1530)*U
        before=[(k+1)**7 for k in range(H+1)]
        after=step(before,j+1,s,y)
        direct=list(map(F,before))
        for k,m in enumerate(before):
            r=F(m*s,S);t=k+j+1
            while t<H:
                direct[t]+=r;r*=F(y,S);t+=j+1
            direct[-1]+=r*S/(S-y)
        assert all(0<=a-b<1000 for a,b in zip(after,direct))
        print('group',j,n,'coefficients 1..8, square weight, saturation PASS')
def check_grid():
    z=(R/'cellgrid.txt').read_text().splitlines()
    assert len(z)==378
    for idx,r in enumerate(z):
        j,i,h,l=map(int,r.split())
        assert (j,i)==(idx//42+1,idx%42) and 0<=l<1<<64
        g=(h<<64)+l
        a=F(j+1,6)**8*min(F(1),F(2)**(3*j+i-64))
        b=min(F(1),F(73,72)**8*F(2)**(6*(j+i-38)))
        assert g**8<=max(a,b)*(1<<512)<(g+1)**8
    print('floor checks',len(z),'PASS')

def logic():
    # Direct representative occupation patterns, including d<2^40 and repeats.
    n=0
    for q in (5,7,31,37,89,241,997):
        for u in (1,3,9,3**14,3**24,3**31):
            for v in (1,3,9,3**5,3**8,3**19,3**27):
                m=q*u*v
                a=prod((local(p) for p in fk.factorize(v) if p!=q and u%p),start=F(1))
                assert a**4<=F(73,72)**4*v
                j=q.bit_length()-1;i=u.bit_length()-1
                if m>=1<<40:
                    assert (a/v)**8<=min(F(1),F(73,72)**8*F(2)**(6*(j+i-38)))
                for c in (1,3,17):
                    if c*m>=1<<40:
                        assert (a/v)**8<=c**6*min(F(1),F(73,72)**8*F(2)**(6*(j+i-38)))
                n+=1
    print('single-row estimates',n,'PASS')
if __name__=='__main__':
    verify_small();check_tail();check_grid();logic()
