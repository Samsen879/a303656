#!/usr/bin/env python3
"""Here: python3 -I -B -S code/table_match.py"""
from itertools import product,permutations
from collections import Counter,defaultdict
from fractions import Fraction as F
from pathlib import Path
from math import lcm,gcd,prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fac,fk,divisors
from rms_window import log

def square(q):return product(range(q),repeat=2)

def preview():
    C=Counter()
    # One previous block, two slots; give the slot maximising the FUTURE
    # two-slot statistic probability 2/3 instead of 1/2.
    for c,mode in product(fk.CLASSES,range(3)):
        sets=[]
        for p in (11,31):
            z=[0,3**c[0]+5**c[1],3][mode]%p
            sets.append(set(fk.fibre(p,c,z)))
        hits=[]
        for a,b in square(3):
            row=[]
            for i,j in square(5):
                x=(10*a+6*i)%15
                row.append(int((i,j) in sets[0] or (x,b) in sets[1]))
            hits.append(row)
        ref=F(sum(sum(row)**2 for row in hits),9*25**2)
        plain=tilted=bad=0
        for i,j in square(25):
            marks=[row[i]*row[j] for row in hits]
            for a,b in square(9):
                small,large=sorted((marks[a],marks[b]))
                plain+=small+large
                tilted+=small+2*large
                bad+=large
        D=9**2*25**2
        assert F(plain,2*D)==ref
        assert ref<=F(tilted,3*D)<=F(4,3)*ref
        C["tables"]+=D
        C["lookahead gain"]+=F(tilted,3*D)>ref
        C["without density bound"]+=F(bad,D)>F(4,3)*ref
    print(C)
    assert C["lookahead gain"] and C["without density bound"]

def budget():
    eps=F(1,10**6);c=10*eps
    out=0
    for d in (F(1,4),F(1,2)):
        assert F(78,100)*d*(1+eps)+F(219,1000)*d+c<d
        a=F(219,1000)*d
        for m in (10**9,10**60):
            # Ratio x² / (x(mx-1)/(m-1)) decreases on this domain.
            j=a*m//1+1
            assert j*(m-1)<=(1+eps)*m*(j-1)
            for n in {0,1,j-1,j,j+1,m//3,m//2,m-1,m}:
                x=F(n,m);U=F(n*(n-1),m*(m-1))
                assert max(0,x-a)*4*a<=(1+eps)*U
                for i in range(51):
                    z=F(i,50)
                    assert max(0,(1+eps)*z+x+c-d)<=(
                        (1+eps)*max(0,z-F(78,100)*d)+max(0,x-a))
                    out+=1
    assert F(10**7*(10**14)**2*10**12,10**60)==F(1,10**13)
    s=(1+eps)*(F(798137,10**6)+F(44,219))+F(1,10**13)+F(1,2**80)
    assert s<F(99924,10**5)
    print('budget',out,'upper 1e-14',s*10**14//1+1)

def match():
    C=Counter()
    tags=(7,11,31,43,71,127,211,331,631,883)
    ords={p:fk.periods(p) for p in tags}
    S={p:tuple(sorted(fac(lcm(h,g)))) for p,(h,g) in ords.items()}
    L=lcm(*(lcm(h,g) for h,g in ords.values()))
    R={q:q**a for q,a in fac(L).items()}
    rows=range(4)
    for c,mode,pick,seed in product(fk.CLASSES,(0,1),range(6),range(6)):
        slots={q:[((seed*7+i*i+q*i+seed*i)%v,
                   (seed*3+5*i+seed**2*i+2*i*i)%v) for i in rows]
               for q,v in R.items()}
        coeff={q:(L//v)*pow(L//v,-1,v) for q,v in R.items()}
        edges=[]
        for p in tags:
            h,g=ords[p]
            z=(3**c[0]+5**c[1])%p if mode else 0
            sol=set(fk.fibre(p,c,z))
            supp=S[p]
            A={q for j,q in enumerate(supp) if (5*j+p+pick)%3}
            if not A:A={supp[(p+pick)%len(supp)]}
            for idx in product(rows,repeat=len(supp)):
                full=list(zip(supp,idx))
                a,b=[sum(slots[q][i][j]*coeff[q] for q,i in full) for j in (0,1)]
                if (a%h,b%g) in sol:
                    edge=frozenset(t for t in full if t[0] in A)
                    edges.append((edge,p,full))
        used=set();taken=[]
        for edge,p,full in edges[::(1 if seed%2 else -1)]:
            if not edge.intersection(used):
                taken.append((edge,p,full));used.update(edge)
        assert all(e.intersection(used) for e,_,_ in edges)
        C["all hits"]+=len(edges)
        C["taken"]+=len(taken)
        for q in R:
            group=[row for row in taken if any(t==q for t,i in row[0])]
            m=len(group)
            if m<2:continue
            for ordered in permutations(group):
                past=defaultdict(lambda:(1,1))
                U=V=decaying=F(1);count=0
                for edge,p,full in ordered:
                    h,g=ords[p];D=lcm(h,g)
                    if not mode:h=g=D
                    a=b=h0=g0=1
                    for j,i in full:
                        hj,gj=gcd(h,R[j]),gcd(g,R[j])
                        H,G=past[j,i]
                        a*=gcd(hj,H);b*=gcd(gj,G)
                        past[j,i]=lcm(hj,H),lcm(gj,G)
                        if (j,i) not in edge:h0*=hj;g0*=gj
                        elif H>1 or G>1:C['active after passive']+=1
                    d=lcm(a,b)
                    assert d%q!=0 and D%d==0
                    U*=F(h0*g0,a*b);V*=F(lcm(h0,g0),d)
                    decaying*=V
                    count+=1
                    assert U>=1 and V>=1
                    C['pointwise failure']+=(U>0 and (a*b>h0*g0 or d>lcm(h0,g0)))
                assert count==m and decaying>=1
                C["tuples"]+=1
    print(C)
    assert C['pointwise failure'] and C['active after passive']

def prices():
    C=Counter()
    for d in range(1,400,2):
        for a in divisors(d):
            for b in divisors(d):
                if lcm(a,b)!=d:continue
                for p in fac(d):
                    t=p**fac(d)[p];u=gcd(t,a);v=gcd(t,b)
                    for k in (1,2,F(5,2),3,4):
                        # s=k/6, t=(5-k)/6. Raise to the 12th power.
                        assert (u*v)**8<=t**6*u**int(2*k)*v**int(10-2*k)
                        C['asymmetric']+=1
                assert (a*b)**(4*3)<=d**6*(a*b)**9
                assert (a*b)**2<=d**2*a*b
                for s in (3,5,7,9):
                    for cap in (a*b,3*a*b):
                        z=a*b
                        # w=z^(s/12) against d^(1/2)
                        assert z**6<=d**6*z**s
                        assert z**12<=d**6*z**s*cap**(9-s)
                        C['clipped weight']+=1
                C['ab']+=1
    for p in fk.primes_upto(280):
        if p<=5 or p%4!=3:continue
        h,g=fk.periods(p);D=lcm(h,g)
        for a in divisors(h):
            for b in divisors(g):
                d=lcm(a,b)
                if not any(d%q for q in fac(D)):continue
                N=h*g//(a*b)
                for par in fk.CLASSES:
                    for target in {1,p-1,(3**par[0]+5**par[1])%p}-{0}:
                        f=fk.fibre(p,par,target)
                        t=Counter((u%a,v%b) for u,v in f)
                        assert sum(t.values())==len(f)
                        if (h*g)**2<p**3:assert max(t.values(),default=0)**3<=125*N
                        for c in (F(1,2),1,2):
                            heavy=sum(x for x in t.values() if x>2+F(8*N,p)+c)
                            assert heavy*c*c<=512*N
                            C['fibre']+=1
    p=2243;sol=fk.fibre(p,(0,0),287)
    for a,b in product((1,59),repeat=2):
        N=1121**2//(a*b)
        t=Counter((u%a,v%b) for u,v in sol)
        for c in (F(1,2),1,2):
            heavy=sum(x for x in t.values() if x>2+F(8*N,p)+c)
            assert heavy*c*c<=512*N
            C['fibre']+=1;C['real heavy']+=heavy>0
    assert C['real heavy']
    print(C)

def bounds():
    assert 60*log(10)<139
    assert 60*log(2)+8*log(131)<100
    for b in (40,41,80,128,200,512,1000,10**6,10**14):
        B=b-3*log(b)
        l=log(b)
        u=log(l)
        assert B>b//2
        assert log(2*10**9)+log(1+log(B))<u+25
        assert 60*log(2)+8*log(2+log(B))<8*u+46
        assert 60*log(2)+8*log(2+b)<8*l+46
        assert (8*l+46+2*b)/(b*b)<F(13,100)
        assert F(33*b,2**25*b-1)<F(1,1000)
        assert 33*b/(B*b)<2
        assert 10**12+2*10**9+2*b+2000<F(8,3)**min(b,256)/(10*b)
        assert 3*log(2)+2*F(b+2,b*b)<F(11,5)
        assert (l-1)*B < (l-u)*(b-3)*l
    assert 9*log(10)<25
    assert F(2*10**9*2*4,50)+14*10**8 < 10**10
    assert 50**4<10**7
    assert 2*10**9*4*4//50+14*10**8 < 10**10
    assert F(1,2**300)<F(1,2**80)
    print('bound groups',9)
if __name__=='__main__':
    preview()
    budget()
    match()
    prices()
    bounds()
