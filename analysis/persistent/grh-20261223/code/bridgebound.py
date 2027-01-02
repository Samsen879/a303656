"""Here: python3 -I -B -S code/bridgebound.py | cmp - code/receipts/bridgebound.txt"""
from math import ceil
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mainterm import small,prices,sqhi,loglo,ehi,check_small,fk
from bridgevar import S,pairs,Q
root=Path('code/receipts')
coef=F('1.846')/(41*loglo(2))
err=F('2.73')
def mean():
    assert 10321**3<=2**40
    check_small(root/'bridgecenter-small.csv',True,41)
    y,z=prices(root/'bridgecenter.csv',True)
    print('small bands mean norm ceil x1e12')
    a=F()
    for d,v,w in zip(small,y,z):
        g=coef*(sqhi(v)+41*sqhi(w)/(16*10321))
        a+=g*g
        print(d,ceil(g*10**12))
    b=sqhi(a+F('.012953644')**2)
    print('small, all mean norm ceil x1e12',ceil(sqhi(a)*10**12),ceil(b*10**12))
    return b
def tail(u,start=18):
    assert start in (18,26)
    # Upper bounds on q^h L_low and q^(h+1) L_top, split by t.
    assert Q==64**3
    ds=[F('1.001'),F('.032'),F('1.001'),F('.0005')]
    p=F(1,Q);r=F(1,64)
    s=1+1/(Q-1-p)
    for a,(h,t)in enumerate(pairs):
        for k in (0,h):
            x=p**(h+k)*r**(t//2)
            y=p**(h+k+1)*r**(-t//2)
            # Multiply x/(1-x)*(1+B/(1-y)) by q^(1+k).
            assert y<1
            z=p**(h-1)*r**(t//2)
            if t:z+=2*p**h*r**(-t//2)/(1-y)
            z*=s/(1-x)
            if k:assert z<ds[a]
            else:assert 2**h*z<F('2.01')
    assert F('2.01')*(1+F('1.62')/16)<F('2.3') and F('.722')+F('1.53')/16<1
    growth=ehi(F('2.3')/18)
    growth0=ehi(sum(F('2.3')/k for k in range(18,start+1)))
    assert growth/2<F('.57')
    total=[];peak=[]
    for a,(h,t)in enumerate(pairs):
        r=u[a]*growth0*ds[a]
        total.append(r/(start*2**(start*h)*(1-F('.57'))))
        peak.append(r/2**(start*(h+1)))
    return total,peak
def combine(v):
    return (coef*(v[0]+err**2*v[1]),coef*(v[2]+err**4*v[3]))
def moments(power=0,start=0):
    assert (power,start) in ((0,0),(12,0),(0,26))
    assert (16*err-41)**3>16
    text=(root/('bridgevar12.txt' if power else 'bridgevar.txt')).read_text().splitlines()
    assert text[0]=='independent local brackets 32 x 19 PASS'
    ps=fk.primes_upto(Q)[1:]
    blocks=[];a=3
    for d,row in zip(small,text[2:],strict=True):
        u,c,*r=map(int,row.split())
        assert u==d and c==sum(a<=p<d for p in ps)
        a=d
        v,w,t=([F(x,S) for x in r[i:i+4]]for i in (0,4,8))
        assert len(r)==12 and all(0<x<=y<=x*c for x,y in zip(w,v))
        blocks.append((v,w))
    blocks.append(tail(t,start or 18))
    peaks=[];sums=[]
    T=H=D=F(0)
    print('Q tau eta sum(tau^2) max(tau) ceil x1e18')
    for limit,(v,w)in zip([*small,0],blocks,strict=True):
        s,h=combine(v)
        y,_=combine(w)
        s/=2**power;h/=2**power;y/=2**power
        if start and limit:s=h=y=F()
        peaks.append(y);sums.append(s)
        T+=s;H+=h;D+=s*y
        print(limit,*(ceil(x*10**18)for x in (s,h,s*y,y)))
    V=2*(H+D)
    print('totals tau eta sum(tau^2) variance ceil x1e18',*(ceil(x*10**18)for x in (T,H,D,V)))
    return T,V,peaks,sums
def risk(mu,T,V):
    assert F('2.592')/loglo(2)<F('3.75')
    high=F('7.5')*F('.0000000345')
    print('sufficient a=finite centered radius b=high. units x1e9. fail total, low, high ceil x1e12')
    def eval_pair(a,b):
        assert a>0 and a*a>T and b>0
        x=V/(V+(a*a-T)**2)
        y=high/b
        print(*(int(t*10**9)for t in (a,b)),*(ceil(t*10**12)for t in (x+y,x,y)))
        return x+y
    z=F('.094195')-F(ceil(mu*10**9),10**9)
    for r in (1,2,3,5,10,20,30,40):
        b=F(r,10000)
        if z-b>sqhi(T):eval_pair(z-b,b)
    assert z>sqhi(T)
    best=min(((V/(V+((z-F(i,10**6))**2-T)**2)+high/F(i,10**6)),i)
            for i in range(1,int((z-sqhi(T))*10**6)))
    print('grid step 1e-6')
    b=F(best[1],10**6)
    assert eval_pair(z-b,b)==best[0]
if __name__=='__main__':
    t,v,_,_=moments()
    if sys.argv[1:]==['moments']:risk(F('.078012252'),t,v)
    else:risk(mean(),t,v)
