"""Here: python3 -I -B -S code/rootshare.py | cmp - code/receipts/rootshare.txt
First-block activation and tests on the certified panels of slots and rowlarge.
"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import gcd,lcm,prod,ceil
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rowlarge import fk,single,bound,prime,order
from slotcheck import trial,split
from switch3 import root,up,val,make

def prices():
    ctx=make()
    for tag in ('combined_47_12_50','tangent0_48_12_50','bonus_49_12_50'):
        z=(root/('price'+tag+'.txt')).read_text().splitlines()
        y,=filter(lambda t:t.startswith('pay '),z)
        j,k,c,*v=map(int,y.split()[1:])
        assert c==2
        W=F(v[0],10**15)
        t,H,Y=val(ctx,tag,c,j,W,[k]+v[:5],F(0),False)
        # Compare to the published bounds. Delta applies only to cases 1, 2.
        assert min(H)>F(3,4) and max(H)<1 and W>0
        slack=[(F(1,25)-y)/W for y in Y]
        x=min(10000,ceil(min(H[i]+slack[i] for i in (0,1))*10000)-1)
        r=F(x,10000)
        new=[y+W*max(0,r-h) if i<2 else y for i,(y,h) in enumerate(zip(Y,H))]
        assert max(new)<F(1,25)
        assert x==10000 or any(Y[i]+W*(r+F(1,10000)-H[i])>=F(1,25) for i in (0,1))
        print('initial, R, rate x1e4, h and costs x1e15',j,t,x,*(up(h) for h in H),*(up(a) for a in new))
        if j==47:q=r
    return q

def large():
    ps=fk.primes_upto(2**20);n=len(ps);rng=Random(233165);seen=set()
    for j in range(50000):
        i=rng.randrange(n//4,n);q=ps[i]
        L=[3,q,ps[rng.randrange(1,16)]]
        while prod(L)<2**58:L.append(ps[rng.randrange(1,i+1)])
        M=prod(L);fac=Counter(L);p=2*M+1
        if p in seen or not prime(M,fac):continue
        seen.add(p);h,g=(order(p,x,fac) for x in (9,25))
        D=lcm(h,g);k=D//gcd(h,g)
        assert pow(3,D,p)==p-1 and D%q==0 and M%D==0 and p%12==7
        yield p,(D,q,M//D,h,g,k)
    assert len(seen)==3168

def verify(src,seq,rho):
    cases=defaultdict(Counter)
    num=total=0;example=[];emax=F(0)
    for p,(D,q,C,h,g,k) in seq:
        assert 97<q<=2**24 and p==2*C*D+1 and C*D%3==0 and C*D>=2**47
        x,t=split(D,3);_,b=split(C,3)
        h0=h//gcd(h,t);g0=g//gcd(g,t)
        assert lcm(h0,g0)==x
        # eta_max normalised by D. The 3-root is not fixed here.
        e=F(D*single(p,h,g),h*g)
        emax=max(e,emax)
        low,N=bound(p,h0,g0,q)
        total+=N;num+=1
        f1=F(x,g0*b);f2=F(x,h0*b);f3=low/b
        z=cases[C>1,k>31]
        z['n']+=1;z['no3']+=t==1
        z['single']+=e<=rho
        z['prior01']+=int(10**6*F(18,100)*g/(C*D))
        z['zero']+=10**6//C
        for i,u in enumerate((f1,f2,f3)):
            m=max(u,e/rho)
            z['unit'+str(i)]+=m<=1
            z['paid'+str(i)]+=int(10**6*min(1,1/(m*C)))
        if e<=rho and f3<=1<min(f1,f2) and len(example)<2:
            example.append((p,q,C,k,t,up(f3,9),up(e,9)))
    print(src,'num terms, max mean x1e9',num,total,up(emax,9))
    for k,r in sorted(cases.items()):
        print(src,k,*sorted(r.items()))
    print(src,'p q C k t reduced mean x1e9',*example)
if __name__=='__main__':
    rho=prices()
    verify('large',large(),rho)
    verify('smooth',trial().items(),rho)
